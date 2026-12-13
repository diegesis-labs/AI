"""Music contract v1 export. Internal provenance stays outside backend files."""

from __future__ import annotations

import io
import json
import math
import os
import re
import shutil
import tempfile
import zipfile
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from diegesis_ai.music.metadata import load_track_metadata
from diegesis_ai.music.pipeline import RunContext, current_git_commit, file_sha256
from diegesis_ai.music.segmentation import audio_duration_seconds
from diegesis_ai.music.tracks import TrackRecord

MODEL_NAME = "muq-mulan"
VECTOR_FILE = "segment_embeddings.muq-mulan.parquet"
VECTOR_SCHEMA = pa.schema(
    [
        pa.field("id", pa.string(), nullable=False),
        pa.field("embedding", pa.list_(pa.float32(), 512), nullable=False),
    ]
)
MAX_ZIP_BYTES = 30_000_000
MAX_UNPACKED_BYTES = 100_000_000


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode()


def jsonl_bytes(rows: Sequence[dict]) -> bytes:
    return b"".join(
        (json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n").encode() for row in rows
    )


def _unique(rows: Sequence[dict], key: str) -> dict[str, dict]:
    result = {str(row[key]): row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate {key} in pipeline output")
    return result


def export_music_bundle(
    tracks: Sequence[TrackRecord],
    segments: list[dict],
    embeddings: list[dict],
    context: RunContext,
    destination: Path,
    *,
    metadata_path: Path | str,
    max_zip_bytes: int = MAX_ZIP_BYTES,
    max_unpacked_bytes: int = MAX_UNPACKED_BYTES,
) -> dict:
    """Validate joins and vectors, exclude short intervals, then publish a release directory.

    Required descriptive metadata must resolve from a validated metadata table.
    Audio upload is a separate operation and never performed here.
    """
    if destination.exists():
        raise FileExistsError(f"Release already exists: {destination}")
    if not tracks:
        raise ValueError("A music release requires at least one track")
    track_ids = {t.track_id for t in tracks}
    if len(track_ids) != len(tracks):
        raise ValueError("Duplicate track IDs")
    metadata_path = Path(metadata_path)
    metadata = load_track_metadata(metadata_path)
    missing = track_ids - metadata.keys()
    if missing:
        raise ValueError(f"Missing track metadata: {sorted(missing)}")
    by_segment = _unique(segments, "segment_id")
    by_embedding = _unique(embeddings, "segment_id")
    if set(by_segment) != set(by_embedding):
        raise ValueError("Segment/embedding IDs must match exactly")
    if {row["track_id"] for row in segments} != track_ids:
        raise ValueError("Manifest track selection does not match release selection")

    track_rows, upload_rows = [], []
    durations = {}
    for track in tracks:
        if not re.fullmatch(r"[a-z0-9_-]{1,64}", track.track_id):
            raise ValueError(f"Invalid contract track ID: {track.track_id}")
        duration = int(audio_duration_seconds(track.audio_path) * 1000)
        if not 1 <= duration <= 2_147_483_647:
            raise ValueError(f"Invalid duration: {track.track_id}")
        durations[track.track_id] = duration
        track_rows.append(
            {
                "id": track.track_id,
                "title": metadata[track.track_id]["title"],
                "artist": metadata[track.track_id]["artist"],
                "duration_ms": duration,
                "audio_file": f"{track.track_id}.mp3",
                "license": metadata[track.track_id]["license"],
                "attribution": metadata[track.track_id]["attribution"],
            }
        )
        upload_rows.append(
            {
                "track_id": track.track_id,
                "source_path": str(track.audio_path),
                "audio_file": f"{track.track_id}.mp3",
                "object_key": f"audio/{track.track_id}.mp3",
                "sha256": file_sha256(track.audio_path),
            }
        )
    hashes = {row["track_id"]: row["sha256"] for row in upload_rows}
    contract_segments, vectors, exclusions = [], [], []
    for segment in segments:
        sid = segment["segment_id"]
        embedding = by_embedding[sid]
        tid = segment["track_id"]
        if segment["validation_status"] != "valid":
            raise ValueError(f"Invalid segment {sid}: {segment['validation_message']}")
        if embedding["track_id"] != tid:
            raise ValueError(f"Embedding track mismatch: {sid}")
        if (embedding["segment_start_sec"], embedding["segment_end_sec"]) != (
            segment["start_sec"],
            segment["end_sec"],
        ):
            raise ValueError(f"Embedding boundary mismatch: {sid}")
        if embedding["config_hash"] != context.config_hash:
            raise ValueError(f"Embedding config mismatch: {sid}")
        if embedding["source_audio_sha256"] != hashes[tid]:
            raise ValueError(f"Audio changed since inference: {tid}")
        status = embedding["inference_status"]
        if status == "skipped_too_short":
            exclusions.append({"id": sid, "track_id": tid, "reason": status})
            continue
        if status != "success":
            raise ValueError(f"Embedding failed {sid}: {embedding['error_message']}")
        values = embedding["embedding"]
        if values is None or len(values) != 512 or not all(math.isfinite(v) for v in values):
            raise ValueError(f"Invalid embedding: {sid}")
        norm = math.sqrt(sum(v * v for v in values))
        if abs(norm - 1) > 0.001:
            raise ValueError(f"Embedding is not L2 normalized: {sid}")
        start, end = int(segment["start_sec"] * 1000), int(segment["end_sec"] * 1000)
        if not 0 <= start < end <= durations[tid]:
            raise ValueError(f"Invalid millisecond interval: {sid}")
        if len(sid.encode("utf-8")) > 200:
            raise ValueError(f"Segment ID exceeds contract limit: {sid}")
        contract_segments.append({"id": sid, "track_id": tid, "start_ms": start, "end_ms": end})
        vectors.append({"id": sid, "embedding": values})

    manifest = {
        "bundle_type": "music",
        "schema_version_no": 1,
        "created_at": context.created_at.isoformat(),
        "embedding_models": [{"name": MODEL_NAME, "dim": 512}],
        "files": {
            "tracks": "tracks.jsonl",
            "segments": "segments.jsonl",
            "embeddings": {MODEL_NAME: VECTOR_FILE},
        },
    }

    def build_files(group: list[dict]) -> dict[str, bytes]:
        ids = {row["id"] for row in group}
        srows = [row for row in contract_segments if row["track_id"] in ids]
        sids = {row["id"] for row in srows}
        vrows = [row for row in vectors if row["id"] in sids]
        buffer = io.BytesIO()
        pq.write_table(pa.Table.from_pylist(vrows, schema=VECTOR_SCHEMA), buffer)
        return {
            "manifest.json": json_bytes(manifest),
            "tracks.jsonl": jsonl_bytes(group),
            "segments.jsonl": jsonl_bytes(srows),
            VECTOR_FILE: buffer.getvalue(),
        }

    def pack(group: list[dict]) -> list[tuple[dict[str, bytes], bytes]]:
        files = build_files(group)
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, content in files.items():
                archive.writestr(name, content)
        zipped = buffer.getvalue()
        if len(zipped) <= max_zip_bytes and sum(map(len, files.values())) <= max_unpacked_bytes:
            return [(files, zipped)]
        if len(group) == 1:
            raise ValueError(f"One track exceeds bundle size limits: {group[0]['id']}")
        middle = len(group) // 2
        return pack(group[:middle]) + pack(group[middle:])

    bundles = pack(track_rows)
    report = {
        "run_id": context.run_id,
        "config_hash": context.config_hash,
        "git_commit": context.git_commit,
        "track_count": len(tracks),
        "internal_segment_count": len(segments),
        "exported_segment_count": len(vectors),
        "embedding_statuses": dict(Counter(row["inference_status"] for row in embeddings)),
        "excluded_segments": exclusions,
        "backend_ready": False,
        "bundle_schema_valid": True,
        "track_metadata_complete": True,
        "metadata_sha256": file_sha256(metadata_path),
        "export_git_commit": current_git_commit(),
        "blockers": [
            {
                "code": "audio_upload_not_verified",
                "detail": "Upload audio/ files before importing bundles",
            },
        ],
        "bundles": [
            {
                "file": f"music_bundle_{i:03d}.zip",
                "zip_bytes": len(zipped),
                "unpacked_bytes": sum(map(len, files.values())),
            }
            for i, (files, zipped) in enumerate(bundles, 1)
        ],
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".release-") as temporary:
        stage = Path(temporary) / "release"
        stage.mkdir()
        for i, (files, zipped) in enumerate(bundles, 1):
            folder = stage / f"bundle_{i:03d}"
            folder.mkdir()
            for name, content in files.items():
                (folder / name).write_bytes(content)
            (stage / f"music_bundle_{i:03d}.zip").write_bytes(zipped)
        (stage / "audio").mkdir()
        for track, row in zip(tracks, upload_rows, strict=True):
            target = stage / "audio" / row["audio_file"]
            shutil.copyfile(track.audio_path, target)
            if file_sha256(target) != row["sha256"]:
                raise ValueError(f"Audio changed while staging: {track.track_id}")
        (stage / "audio_upload.jsonl").write_bytes(jsonl_bytes(upload_rows))
        shutil.copyfile(metadata_path, stage / "track_metadata.parquet")
        provenance = metadata_path.with_suffix(".provenance.json")
        if provenance.is_file():
            source_report = json.loads(provenance.read_text(encoding="utf-8"))
            if source_report["metadata_sha256"] != file_sha256(metadata_path):
                raise ValueError("Track metadata provenance checksum mismatch")
            shutil.copyfile(provenance, stage / "track_metadata.provenance.json")
        (stage / "validation_report.json").write_bytes(json_bytes(report))
        os.replace(stage, destination)
    return report

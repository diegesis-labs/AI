"""All-In-One structure analysis, validation, and restart-safe JSON caching."""

from __future__ import annotations

import json
import math
import os
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Self

import soundfile as sf

from diegesis_ai.music.schemas import SCHEMA_VERSION, segment_id
from diegesis_ai.music.tracks import TrackRecord

CACHE_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class StructureSegment:
    start: float
    end: float
    label: str


@dataclass(frozen=True)
class StructureAnalysis:
    path: Path
    bpm: float | None
    beats: tuple[float, ...]
    downbeats: tuple[float, ...]
    beat_positions: tuple[int, ...]
    segments: tuple[StructureSegment, ...]


@dataclass(frozen=True)
class AnalysisCacheIdentity:
    track_id: str
    audio_path: str
    audio_size_bytes: int
    audio_mtime_ns: int
    model: str
    implementation: str
    implementation_revision: str
    device: str
    cache_schema_version: int = CACHE_SCHEMA_VERSION

    @classmethod
    def from_track(
        cls,
        track: TrackRecord,
        *,
        model: str,
        implementation: str,
        implementation_revision: str,
        device: str,
    ) -> AnalysisCacheIdentity:
        file_stat = track.audio_path.stat()
        return cls(
            track_id=track.track_id,
            audio_path=str(track.audio_path),
            audio_size_bytes=file_stat.st_size,
            audio_mtime_ns=file_stat.st_mtime_ns,
            model=model,
            implementation=implementation,
            implementation_revision=implementation_revision,
            device=device,
        )


class StaleAnalysisCacheError(ValueError):
    """Raised when a cache exists but was produced from different inputs."""


class AllInOneAnalyzer:
    """Keep the structure model and Demucs separator resident across tracks."""

    def __init__(self, *, model: str, device: str, work_dir: Path | str) -> None:
        self.model = model
        self.device = device
        self.work_dir = Path(work_dir)
        self._session: Any = None

    def load(self) -> AllInOneAnalyzer:
        from allin1_infer import AllInOneSession

        self.work_dir.mkdir(parents=True, exist_ok=True)
        self._session = AllInOneSession(model=self.model, device=self.device).load()
        return self

    def analyze(self, audio_path: Path | str) -> StructureAnalysis:
        if self._session is None:
            raise RuntimeError("AllInOneAnalyzer.load() must be called before analyze()")

        result = self._session.infer(
            str(audio_path),
            demix_dir=self.work_dir / "demix",
            spec_dir=self.work_dir / "spec",
            keep_byproducts=False,
            multiprocess=False,
            include_activations=False,
            include_embeddings=False,
        )
        return structure_analysis_from_result(result)

    def close(self) -> None:
        if self._session is not None:
            self._session.close()
            self._session = None

    def __enter__(self) -> Self:
        return self.load()

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> bool:
        self.close()
        return False


def structure_analysis_from_result(result: Any) -> StructureAnalysis:
    """Convert the public allin1_infer result into a stable project type."""

    return StructureAnalysis(
        path=Path(result.path),
        bpm=float(result.bpm) if result.bpm is not None else None,
        beats=tuple(float(value) for value in result.beats),
        downbeats=tuple(float(value) for value in result.downbeats),
        beat_positions=tuple(int(value) for value in result.beat_positions),
        segments=tuple(
            StructureSegment(
                start=float(segment.start),
                end=float(segment.end),
                label=str(segment.label),
            )
            for segment in result.segments
        ),
    )


def audio_duration_seconds(audio_path: Path | str) -> float:
    """Read the source audio duration without decoding it in full."""

    info = sf.info(str(audio_path))
    return float(info.frames / info.samplerate)


def write_analysis_cache(
    analysis: StructureAnalysis,
    identity: AnalysisCacheIdentity,
    destination: Path | str,
) -> None:
    """Write an All-In-One-compatible JSON result plus pipeline provenance."""

    output_path = Path(destination)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = output_path.with_suffix(output_path.suffix + ".tmp")
    payload = {
        "path": str(analysis.path),
        "bpm": analysis.bpm,
        "beats": list(analysis.beats),
        "downbeats": list(analysis.downbeats),
        "beat_positions": list(analysis.beat_positions),
        "segments": [asdict(segment) for segment in analysis.segments],
        "activation_fps": None,
        "_pipeline": asdict(identity),
    }
    temporary_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary_path, output_path)


def load_analysis_cache(
    cache_path: Path | str,
    expected_identity: AnalysisCacheIdentity | None = None,
) -> StructureAnalysis:
    """Load a cached result and reject it if its provenance no longer matches."""

    path = Path(cache_path)
    with path.open(encoding="utf-8") as cache_file:
        payload = json.load(cache_file)

    if expected_identity is not None and payload.get("_pipeline") != asdict(expected_identity):
        raise StaleAnalysisCacheError(f"Stale All-In-One cache: {path}")

    return StructureAnalysis(
        path=Path(payload["path"]),
        bpm=float(payload["bpm"]) if payload["bpm"] is not None else None,
        beats=tuple(float(value) for value in payload["beats"]),
        downbeats=tuple(float(value) for value in payload["downbeats"]),
        beat_positions=tuple(int(value) for value in payload["beat_positions"]),
        segments=tuple(StructureSegment(**segment) for segment in payload["segments"]),
    )


def build_segment_rows(
    *,
    track: TrackRecord,
    analysis: StructureAnalysis,
    audio_duration_sec: float,
    run_id: str,
    source_path_prefix: str,
    source_is_excerpt: bool,
    allowed_labels: tuple[str, ...],
    boundary_policy: str,
    boundary_tolerance_sec: float,
    model: str,
    implementation: str,
    implementation_revision: str,
    device: str,
    created_at: datetime,
    merge_consecutive_labels: bool = True,
) -> list[dict[str, object]]:
    """Create manifest rows while preserving model-native boundaries unchanged."""

    if boundary_policy not in {"validate_only", "clamp_last_end_to_audio"}:
        raise ValueError(f"Unsupported boundary policy: {boundary_policy}")
    if boundary_tolerance_sec < 0:
        raise ValueError("boundary_tolerance_sec must be non-negative")

    rows: list[dict[str, object]] = []
    for index, segment in enumerate(analysis.segments):
        messages: list[str] = []
        end_sec = segment.end
        boundary_adjustment: str | None = None
        is_last_segment = index == len(analysis.segments) - 1
        end_overrun_sec = segment.end - audio_duration_sec
        if (
            boundary_policy == "clamp_last_end_to_audio"
            and is_last_segment
            and 0 < end_overrun_sec <= boundary_tolerance_sec
        ):
            end_sec = audio_duration_sec
            boundary_adjustment = "clamp_end_to_audio_duration"

        if not math.isfinite(segment.start) or not math.isfinite(segment.end):
            messages.append("boundary_not_finite")
        else:
            if segment.start < 0:
                messages.append("start_before_audio")
            if end_sec <= segment.start:
                messages.append("non_positive_duration")
            if segment.end > audio_duration_sec and boundary_adjustment is None:
                messages.append("end_after_audio")
            if index > 0:
                previous = analysis.segments[index - 1]
                if segment.start < previous.start:
                    messages.append("out_of_order")
                if segment.start < previous.end:
                    messages.append("overlap_with_previous")
                elif segment.start > previous.end:
                    messages.append("gap_after_previous")
        if segment.label not in allowed_labels:
            messages.append("unsupported_label")

        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "run_id": run_id,
                "track_id": track.track_id,
                "artist_id": track.artist_id,
                "album_id": track.album_id,
                "segment_id": segment_id(track.track_id, index),
                "segment_index": index,
                "source_segment_indices": [index],
                "audio_relative_path": track.relative_audio_path.as_posix(),
                "audio_path": str(track.audio_path),
                "catalog_duration_sec": track.catalog_duration_sec,
                "audio_duration_sec": audio_duration_sec,
                "tags": list(track.tags),
                "source_path_prefix": source_path_prefix,
                "source_is_excerpt": source_is_excerpt,
                "raw_start_sec": segment.start,
                "raw_end_sec": segment.end,
                "raw_label": segment.label,
                "start_sec": segment.start,
                "end_sec": end_sec,
                "duration_sec": end_sec - segment.start,
                "label": segment.label,
                "boundary_adjustment": boundary_adjustment,
                "validation_status": "valid" if not messages else "invalid",
                "validation_message": ",".join(messages) if messages else None,
                "bpm": analysis.bpm,
                "beats_sec": list(analysis.beats),
                "downbeats_sec": list(analysis.downbeats),
                "beat_positions": list(analysis.beat_positions),
                "allin1_model": model,
                "allin1_implementation": implementation,
                "allin1_revision": implementation_revision,
                "device": device,
                "created_at": created_at,
            }
        )

    if not merge_consecutive_labels:
        return rows
    merged: list[dict[str, object]] = []
    for row in rows:
        if (
            merged
            and merged[-1]["label"] == row["label"]
            and merged[-1]["validation_status"] == row["validation_status"] == "valid"
            and merged[-1]["end_sec"] == row["start_sec"]
        ):
            previous = merged[-1]
            previous["end_sec"] = row["end_sec"]
            previous["raw_end_sec"] = row["raw_end_sec"]
            previous["duration_sec"] = float(row["end_sec"]) - float(previous["start_sec"])
            previous["source_segment_indices"].extend(row["source_segment_indices"])
            if row["boundary_adjustment"]:
                previous["boundary_adjustment"] = row["boundary_adjustment"]
        else:
            merged.append(row)
    return merged

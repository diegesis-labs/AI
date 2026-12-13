"""Command-line entry point for the music segment embedding pipeline."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from dataclasses import asdict, replace
from datetime import datetime
from pathlib import Path

import pyarrow.parquet as pq

from diegesis_ai.music.bundle import export_music_bundle, json_bytes
from diegesis_ai.music.config import load_config
from diegesis_ai.music.metadata import load_track_metadata
from diegesis_ai.music.pipeline import (
    RunContext,
    create_run_context,
    file_sha256,
    load_segment_manifest,
    run_embeddings,
    run_segmentation,
)
from diegesis_ai.music.tracks import TrackRecord, load_mtg_tracks, select_instrumental_tracks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs/segment_embedding.yaml"),
        help="Pipeline YAML path",
    )
    parser.add_argument(
        "--stage",
        choices=("segment", "embed", "export", "all"),
        default="all",
        help="Pipeline stage to run",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Process only the first N instrumental tracks",
    )
    parser.add_argument(
        "--track-id",
        help="Process one exact MTG track ID",
    )
    parser.add_argument(
        "--run-dir", type=Path, help="Existing run for embed/export; new run for all/segment"
    )
    return parser


def select_tracks(
    tracks: Sequence[TrackRecord],
    *,
    track_id: str | None,
    limit: int | None,
) -> list[TrackRecord]:
    selected = list(tracks)
    if track_id is not None:
        selected = [track for track in selected if track.track_id == track_id]
        if not selected:
            raise ValueError(f"Track ID is outside the configured selection: {track_id}")
    if limit is not None:
        if limit <= 0:
            raise ValueError("--limit must be positive")
        selected = selected[:limit]
    return selected


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = load_config(args.config)
    tracks = load_mtg_tracks(
        config.data.metadata_path,
        config.data.audio_root,
        config.data.path_prefix,
    )
    if config.data.filter_instrumental:
        if config.data.selection_manifest is None:
            raise ValueError("Instrumental filtering requires data.selection_manifest")
        tracks = select_instrumental_tracks(tracks, config.data.selection_manifest)
    tracks = select_tracks(tracks, track_id=args.track_id, limit=args.limit)
    if not tracks:
        raise ValueError("No tracks selected")
    if args.stage in {"all", "export"}:
        if config.output.track_metadata_path is None:
            raise ValueError("output.track_metadata_path is required for export")
        descriptions = load_track_metadata(config.output.track_metadata_path)
        if any(t.track_id not in descriptions for t in tracks):
            raise ValueError("Missing selected track metadata; run the metadata preparation step")
    context = create_run_context(config)
    run_dir = args.run_dir or Path("data/runs") / context.run_id
    track_ids = [track.track_id for track in tracks]
    if args.stage in {"embed", "export"}:
        if args.run_dir is None:
            raise ValueError("embed/export requires --run-dir from the segment stage")
        saved = json.loads((run_dir / "run.json").read_text())
        if (
            saved["context"]["config_hash"] != context.config_hash
            or saved["track_ids"] != track_ids
        ):
            raise ValueError("Run configuration or selected tracks changed; start a new run")
        for track in tracks:
            if saved["audio_sha256"][track.track_id] != file_sha256(track.audio_path):
                raise ValueError(f"Audio changed since segment stage: {track.track_id}")
        original = saved["context"]
        context = RunContext(
            **{**original, "created_at": datetime.fromisoformat(original["created_at"])}
        )
    else:
        run_dir.mkdir(parents=True, exist_ok=False)
        payload = {
            "context": {**asdict(context), "created_at": context.created_at.isoformat()},
            "track_ids": track_ids,
            "audio_sha256": {track.track_id: file_sha256(track.audio_path) for track in tracks},
            "config": asdict(config),
            "config_file_sha256": file_sha256(args.config),
            "contract_sha256": file_sha256("docs/AI_CONTRACT.md"),
            "selection_manifest_sha256": file_sha256(config.data.selection_manifest)
            if config.data.selection_manifest
            else None,
            "selected_tracks": [asdict(track) for track in tracks],
        }
        (run_dir / "run.json").write_text(json.dumps(payload, default=str, indent=2) + "\n")
    config = replace(
        config,
        output=replace(
            config.output,
            segments_path=run_dir / "segments.internal.parquet",
            embeddings_path=run_dir / "embeddings.internal.parquet",
        ),
    )
    print(f"run_id={context.run_id} stage={args.stage} tracks={len(tracks)}")
    print(f"run_dir={run_dir}", flush=True)

    if args.stage in {"segment", "all"}:
        segment_rows = run_segmentation(config, tracks, context)
        invalid = sum(row["validation_status"] != "valid" for row in segment_rows)
        print(
            f"segments={len(segment_rows)} invalid={invalid} output={config.output.segments_path}"
        )
        if invalid:
            raise ValueError("Invalid segments found; inspect internal manifest before embedding")

    if args.stage in {"embed", "all"}:
        embedding_rows = run_embeddings(config, tracks, context)
        errors = sum(row["inference_status"] != "success" for row in embedding_rows)
        print(
            f"embeddings={len(embedding_rows)} non_success={errors} "
            f"output={config.output.embeddings_path}"
        )

    if args.stage in {"export", "all"}:
        segment_rows = load_segment_manifest(config.output.segments_path)
        embedding_rows = pq.read_table(config.output.embeddings_path).to_pylist()
        report = export_music_bundle(
            tracks,
            segment_rows,
            embedding_rows,
            context,
            run_dir / "release",
            metadata_path=config.output.track_metadata_path,
        )
        print(
            f"exported_segments={report['exported_segment_count']} backend_ready={report['backend_ready']}"
        )
        print(f"release={run_dir / 'release'}")

    (run_dir / f"{args.stage}.completed.json").write_bytes(json_bytes({"run_id": context.run_id}))

    return 0

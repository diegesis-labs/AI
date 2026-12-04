"""Command-line entry point for the music segment embedding pipeline."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from diegesis_ai.music.config import load_config
from diegesis_ai.music.pipeline import (
    create_run_context,
    run_embeddings,
    run_segmentation,
)
from diegesis_ai.music.tracks import TrackRecord, load_mtg_tracks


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
        choices=("segment", "embed", "all"),
        default="all",
        help="Pipeline stage to run",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Process only the first N selected tracks (for smoke tests)",
    )
    parser.add_argument(
        "--track-id",
        help="Process one exact MTG track ID",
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
    if config.data.filter_instrumental:
        raise NotImplementedError("Instrumental filtering is not enabled for this development run")

    tracks = load_mtg_tracks(
        config.data.metadata_path,
        config.data.audio_root,
        config.data.path_prefix,
    )
    tracks = select_tracks(tracks, track_id=args.track_id, limit=args.limit)
    context = create_run_context(config)
    print(f"run_id={context.run_id} stage={args.stage} tracks={len(tracks)}")

    if args.stage in {"segment", "all"}:
        segment_rows = run_segmentation(config, tracks, context)
        invalid = sum(row["validation_status"] != "valid" for row in segment_rows)
        print(
            f"segments={len(segment_rows)} invalid={invalid} output={config.output.segments_path}"
        )

    if args.stage in {"embed", "all"}:
        embedding_rows = run_embeddings(config, tracks, context)
        errors = sum(row["inference_status"] != "success" for row in embedding_rows)
        print(
            f"embeddings={len(embedding_rows)} non_success={errors} "
            f"output={config.output.embeddings_path}"
        )

    return 0

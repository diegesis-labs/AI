"""Restartable orchestration for structure analysis and segment embeddings."""

from __future__ import annotations

import hashlib
import json
import math
import subprocess
from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

import pyarrow.parquet as pq
import soundfile as sf

from diegesis_ai.music.config import (
    EmbeddingConfig,
    PipelineConfig,
    SegmentationConfig,
)
from diegesis_ai.music.embedding import (
    MuQMuLanEmbedder,
    build_embedding_error_row,
    build_embedding_row,
    load_audio_interval,
)
from diegesis_ai.music.schemas import (
    SCHEMA_VERSION,
    SEGMENT_EMBEDDINGS_SCHEMA,
    SEGMENTS_SCHEMA,
    write_parquet_atomic,
)
from diegesis_ai.music.segmentation import (
    AllInOneAnalyzer,
    AnalysisCacheIdentity,
    StaleAnalysisCacheError,
    audio_duration_seconds,
    build_segment_rows,
    load_analysis_cache,
    write_analysis_cache,
)
from diegesis_ai.music.tracks import TrackRecord


@dataclass(frozen=True)
class RunContext:
    run_id: str
    config_hash: str
    git_commit: str
    created_at: datetime


AnalyzerFactory = Callable[[SegmentationConfig], Any]
EmbedderFactory = Callable[[EmbeddingConfig], Any]


def semantic_config_hash(config: PipelineConfig) -> str:
    """Hash model behavior while excluding operational cache/output locations."""

    payload = asdict(config)
    payload["pipeline_schema_version"] = SCHEMA_VERSION
    payload.pop("output")
    payload["data"].pop("metadata_path")
    payload["data"].pop("audio_root")
    selection = payload["data"].pop("selection_manifest")
    if selection is not None:
        payload["data"]["selection_sha256"] = file_sha256(selection)
    payload["segmentation"].pop("work_dir")
    payload["embedding"].pop("model_cache_dir")
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, default=str)
    return hashlib.sha256(canonical.encode()).hexdigest()


def file_sha256(path: Path | str) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def current_git_commit(project_root: Path | str = ".") -> str:
    """Return the checked-out commit, marking uncommitted source changes."""

    root = Path(project_root)
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return f"{commit}+dirty" if dirty else commit


def create_run_context(config: PipelineConfig, project_root: Path | str = ".") -> RunContext:
    created_at = datetime.now(UTC)
    config_hash = semantic_config_hash(config)
    timestamp = created_at.strftime("%Y%m%dT%H%M%SZ")
    return RunContext(
        run_id=f"{timestamp}-{uuid4().hex[:8]}",
        config_hash=config_hash,
        git_commit=current_git_commit(project_root),
        created_at=created_at,
    )


def ensure_audio_files_exist(tracks: Sequence[TrackRecord]) -> None:
    missing = [track.audio_path for track in tracks if not track.audio_path.is_file()]
    if missing:
        preview = ", ".join(str(path) for path in missing[:3])
        raise FileNotFoundError(f"Missing {len(missing)} audio files; first paths: {preview}")


def _default_analyzer_factory(config: SegmentationConfig) -> AllInOneAnalyzer:
    return AllInOneAnalyzer(
        model=config.model,
        device=config.device,
        work_dir=config.work_dir,
    ).load()


def _default_embedder_factory(config: EmbeddingConfig) -> MuQMuLanEmbedder:
    return MuQMuLanEmbedder.from_pretrained(
        model_id=config.model_id,
        model_revision=config.model_revision,
        model_cache_dir=config.model_cache_dir,
        device=config.device,
        sample_rate=config.sample_rate,
        internal_window_sec=config.internal_window_sec,
    )


def run_segmentation(
    config: PipelineConfig,
    tracks: Sequence[TrackRecord],
    context: RunContext,
    *,
    analyzer_factory: AnalyzerFactory = _default_analyzer_factory,
) -> list[dict[str, object]]:
    """Analyze uncached tracks and assemble the complete segment manifest."""

    if config.segmentation.boundary_policy not in {
        "validate_only",
        "clamp_last_end_to_audio",
    }:
        raise ValueError(f"Unsupported boundary policy: {config.segmentation.boundary_policy}")
    ensure_audio_files_exist(tracks)

    rows: list[dict[str, object]] = []
    analyzer: Any = None
    try:
        for position, track in enumerate(tracks, 1):
            print(f"[segment {position}/{len(tracks)}] {track.track_id}", flush=True)
            identity = AnalysisCacheIdentity.from_track(
                track,
                model=config.segmentation.model,
                implementation=config.segmentation.implementation,
                implementation_revision=config.segmentation.implementation_revision,
                device=config.segmentation.device,
            )
            cache_path = config.output.allinone_cache_dir / f"{track.track_id}.json"
            if cache_path.exists() and not config.output.overwrite:
                try:
                    analysis = load_analysis_cache(cache_path, identity)
                except StaleAnalysisCacheError as exc:
                    raise StaleAnalysisCacheError(
                        f"{exc}. Set output.overwrite=true to recompute it."
                    ) from exc
            else:
                if analyzer is None:
                    analyzer = analyzer_factory(config.segmentation)
                analysis = analyzer.analyze(track.audio_path)
                write_analysis_cache(analysis, identity, cache_path)

            duration_sec = audio_duration_seconds(track.audio_path)
            rows.extend(
                build_segment_rows(
                    track=track,
                    analysis=analysis,
                    audio_duration_sec=duration_sec,
                    run_id=context.run_id,
                    source_path_prefix=config.data.path_prefix,
                    source_is_excerpt=config.data.source_is_excerpt,
                    allowed_labels=config.segmentation.include_labels,
                    boundary_policy=config.segmentation.boundary_policy,
                    boundary_tolerance_sec=config.segmentation.boundary_tolerance_sec,
                    model=config.segmentation.model,
                    implementation=config.segmentation.implementation,
                    implementation_revision=config.segmentation.implementation_revision,
                    device=config.segmentation.device,
                    created_at=context.created_at,
                    merge_consecutive_labels=config.segmentation.merge_consecutive_labels,
                )
            )
    finally:
        if analyzer is not None:
            analyzer.close()

    write_parquet_atomic(rows, SEGMENTS_SCHEMA, config.output.segments_path)
    return rows


def load_segment_manifest(path: Path | str) -> list[dict[str, object]]:
    table = pq.read_table(path)
    if table.schema != SEGMENTS_SCHEMA:
        raise ValueError(f"Unexpected segment manifest schema: {path}")
    return table.to_pylist()


def _cached_embeddings(
    cache_path: Path,
    expected_segments: Sequence[dict[str, object]],
    config: PipelineConfig,
    context: RunContext,
    source_audio_sha256: str,
) -> list[dict[str, object]]:
    table = pq.read_table(cache_path)
    if table.schema != SEGMENT_EMBEDDINGS_SCHEMA:
        raise ValueError(f"Stale embedding cache schema: {cache_path}")
    rows = table.to_pylist()
    if len(rows) != len(expected_segments):
        raise ValueError(f"Stale embedding cache segment count: {cache_path}")

    cached_by_id = {str(row["segment_id"]): row for row in rows}
    for segment in expected_segments:
        cached = cached_by_id.get(str(segment["segment_id"]))
        if cached is None:
            raise ValueError(f"Stale embedding cache segment IDs: {cache_path}")
        expected_values = {
            "segment_start_sec": segment["start_sec"],
            "segment_end_sec": segment["end_sec"],
            "model_id": config.embedding.model_id,
            "model_revision": config.embedding.model_revision,
            "model_dtype": config.embedding.dtype,
            "sample_rate": config.embedding.sample_rate,
            "internal_window_sec": config.embedding.internal_window_sec,
            "internal_window_policy": config.embedding.windowing,
            "short_segment_policy": config.embedding.short_segment_policy,
            "minimum_segment_duration_sec": config.embedding.minimum_segment_duration_sec,
            "device": config.embedding.device,
            "config_hash": context.config_hash,
            "source_audio_sha256": source_audio_sha256,
        }
        metadata_matches = all(
            math.isclose(float(cached[key]), value, rel_tol=1e-6, abs_tol=1e-9)
            if isinstance(value, float)
            else cached[key] == value
            for key, value in expected_values.items()
        )
        if not metadata_matches:
            raise ValueError(f"Stale embedding cache metadata: {cache_path}")

    for row in rows:
        row["run_id"] = context.run_id
    return rows


def _error_row(
    *,
    segment: dict[str, object],
    config: PipelineConfig,
    context: RunContext,
    source_sample_rate: int | None,
    status: str,
    message: str,
) -> dict[str, object]:
    return build_embedding_error_row(
        run_id=context.run_id,
        track_id=str(segment["track_id"]),
        segment_id=str(segment["segment_id"]),
        segment_start_sec=float(segment["start_sec"]),
        segment_end_sec=float(segment["end_sec"]),
        segment_duration_sec=float(segment["duration_sec"]),
        source_sample_rate=source_sample_rate,
        model_id=config.embedding.model_id,
        model_revision=config.embedding.model_revision,
        model_dtype=config.embedding.dtype,
        sample_rate=config.embedding.sample_rate,
        internal_window_sec=config.embedding.internal_window_sec,
        internal_window_policy=config.embedding.windowing,
        short_segment_policy=config.embedding.short_segment_policy,
        minimum_segment_duration_sec=config.embedding.minimum_segment_duration_sec,
        device=config.embedding.device,
        inference_status=status,
        error_message=message,
        config_hash=context.config_hash,
        git_commit=context.git_commit,
        created_at=context.created_at,
    )


def run_embeddings(
    config: PipelineConfig,
    tracks: Sequence[TrackRecord],
    context: RunContext,
    *,
    embedder_factory: EmbedderFactory = _default_embedder_factory,
) -> list[dict[str, object]]:
    """Embed manifest segments with per-track restart caches."""

    if config.embedding.windowing != "model_native":
        raise ValueError("Only the agreed model_native windowing policy is implemented")
    if config.embedding.short_segment_policy not in {
        "model_native",
        "skip_below_minimum",
    }:
        raise ValueError(
            f"Unsupported short-segment policy: {config.embedding.short_segment_policy}"
        )
    if config.embedding.minimum_segment_duration_sec < 0:
        raise ValueError("minimum_segment_duration_sec must be non-negative")
    if config.embedding.output_normalization != "l2" or config.embedding.dtype != "float32":
        raise ValueError("Only float32 output with final L2 normalization is implemented")
    ensure_audio_files_exist(tracks)

    manifest_rows = load_segment_manifest(config.output.segments_path)
    segments_by_track: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in manifest_rows:
        segments_by_track[str(row["track_id"])].append(row)

    output_rows: list[dict[str, object]] = []
    embedder: Any = None
    try:
        for position, track in enumerate(tracks, 1):
            print(f"[embed {position}/{len(tracks)}] {track.track_id}", flush=True)
            segments = segments_by_track.get(track.track_id, [])
            if not segments:
                raise ValueError(f"No manifest segments for selected track: {track.track_id}")
            source_hash = file_sha256(track.audio_path)
            cache_path = config.output.embedding_cache_dir / f"{track.track_id}.parquet"
            if cache_path.exists() and not config.output.overwrite:
                try:
                    cached = _cached_embeddings(cache_path, segments, config, context, source_hash)
                    if all(
                        row["inference_status"] in {"success", "skipped_too_short"}
                        for row in cached
                    ):
                        output_rows.extend(cached)
                        continue
                    print(
                        f"Retrying track with previous inference errors: {track.track_id}",
                        flush=True,
                    )
                except ValueError as exc:
                    raise ValueError(f"{exc}. Set output.overwrite=true to recompute it.") from exc

            source_sample_rate = int(sf.info(str(track.audio_path)).samplerate)
            track_rows: list[dict[str, object]] = []
            for segment in segments:
                segment_duration_sec = float(segment["duration_sec"])
                if segment["validation_status"] != "valid":
                    track_rows.append(
                        _error_row(
                            segment=segment,
                            config=config,
                            context=context,
                            source_sample_rate=source_sample_rate,
                            status="skipped_invalid_segment",
                            message=str(segment["validation_message"]),
                        )
                    )
                    continue
                if (
                    config.embedding.short_segment_policy == "skip_below_minimum"
                    and segment_duration_sec < config.embedding.minimum_segment_duration_sec
                ):
                    track_rows.append(
                        _error_row(
                            segment=segment,
                            config=config,
                            context=context,
                            source_sample_rate=source_sample_rate,
                            status="skipped_too_short",
                            message=(
                                f"segment duration {segment_duration_sec:.6f}s is below "
                                f"minimum {config.embedding.minimum_segment_duration_sec:.6f}s"
                            ),
                        )
                    )
                    continue

                if embedder is None:
                    embedder = embedder_factory(config.embedding)
                try:
                    interval = load_audio_interval(
                        track.audio_path,
                        start_sec=float(segment["start_sec"]),
                        end_sec=float(segment["end_sec"]),
                        target_sample_rate=config.embedding.sample_rate,
                    )
                    result = embedder.embed(interval.waveform)
                    track_rows.append(
                        build_embedding_row(
                            run_id=context.run_id,
                            track_id=track.track_id,
                            segment_id=str(segment["segment_id"]),
                            segment_start_sec=float(segment["start_sec"]),
                            segment_end_sec=float(segment["end_sec"]),
                            segment_duration_sec=segment_duration_sec,
                            result=result,
                            source_sample_rate=interval.source_sample_rate,
                            model_id=config.embedding.model_id,
                            model_revision=config.embedding.model_revision,
                            model_dtype=config.embedding.dtype,
                            sample_rate=config.embedding.sample_rate,
                            internal_window_sec=embedder.internal_window_sec,
                            internal_window_policy=config.embedding.windowing,
                            short_segment_policy=config.embedding.short_segment_policy,
                            minimum_segment_duration_sec=(
                                config.embedding.minimum_segment_duration_sec
                            ),
                            device=config.embedding.device,
                            config_hash=context.config_hash,
                            git_commit=context.git_commit,
                            created_at=context.created_at,
                        )
                    )
                # Per-segment failures are data; model-loading failures occur before this block.
                except Exception as exc:  # noqa: BLE001
                    track_rows.append(
                        _error_row(
                            segment=segment,
                            config=config,
                            context=context,
                            source_sample_rate=source_sample_rate,
                            status="error",
                            message=f"{type(exc).__name__}: {exc}",
                        )
                    )

            for row in track_rows:
                row["source_audio_sha256"] = source_hash
            write_parquet_atomic(track_rows, SEGMENT_EMBEDDINGS_SCHEMA, cache_path)
            output_rows.extend(track_rows)
    finally:
        if embedder is not None:
            embedder.close()

    write_parquet_atomic(
        output_rows,
        SEGMENT_EMBEDDINGS_SCHEMA,
        config.output.embeddings_path,
    )
    return output_rows

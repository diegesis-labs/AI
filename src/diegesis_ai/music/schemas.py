"""Arrow schemas shared by pipeline stages and downstream consumers."""

from __future__ import annotations

import os
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

SCHEMA_VERSION = "2.0"
EMBEDDING_DIM = 512
UTC_TIMESTAMP = pa.timestamp("us", tz="UTC")


SEGMENTS_SCHEMA = pa.schema(
    [
        pa.field("schema_version", pa.string(), nullable=False),
        pa.field("run_id", pa.string(), nullable=False),
        pa.field("track_id", pa.string(), nullable=False),
        pa.field("artist_id", pa.string(), nullable=False),
        pa.field("album_id", pa.string(), nullable=False),
        pa.field("segment_id", pa.string(), nullable=False),
        pa.field("segment_index", pa.int32(), nullable=False),
        pa.field("source_segment_indices", pa.list_(pa.int32()), nullable=False),
        pa.field("audio_relative_path", pa.string(), nullable=False),
        pa.field("audio_path", pa.string(), nullable=False),
        pa.field("catalog_duration_sec", pa.float64(), nullable=False),
        pa.field("audio_duration_sec", pa.float64(), nullable=False),
        pa.field("tags", pa.list_(pa.string()), nullable=False),
        pa.field("source_path_prefix", pa.string(), nullable=False),
        pa.field("source_is_excerpt", pa.bool_(), nullable=False),
        pa.field("raw_start_sec", pa.float64(), nullable=False),
        pa.field("raw_end_sec", pa.float64(), nullable=False),
        pa.field("raw_label", pa.string(), nullable=False),
        pa.field("start_sec", pa.float64(), nullable=False),
        pa.field("end_sec", pa.float64(), nullable=False),
        pa.field("duration_sec", pa.float64(), nullable=False),
        pa.field("label", pa.string(), nullable=False),
        pa.field("boundary_adjustment", pa.string()),
        pa.field("validation_status", pa.string(), nullable=False),
        pa.field("validation_message", pa.string()),
        pa.field("bpm", pa.float32()),
        pa.field("beats_sec", pa.list_(pa.float64()), nullable=False),
        pa.field("downbeats_sec", pa.list_(pa.float64()), nullable=False),
        pa.field("beat_positions", pa.list_(pa.int16()), nullable=False),
        pa.field("allin1_model", pa.string(), nullable=False),
        pa.field("allin1_implementation", pa.string(), nullable=False),
        pa.field("allin1_revision", pa.string(), nullable=False),
        pa.field("device", pa.string(), nullable=False),
        pa.field("created_at", UTC_TIMESTAMP, nullable=False),
    ]
)


SEGMENT_EMBEDDINGS_SCHEMA = pa.schema(
    [
        pa.field("schema_version", pa.string(), nullable=False),
        pa.field("run_id", pa.string(), nullable=False),
        pa.field("track_id", pa.string(), nullable=False),
        pa.field("segment_id", pa.string(), nullable=False),
        pa.field("segment_start_sec", pa.float64(), nullable=False),
        pa.field("segment_end_sec", pa.float64(), nullable=False),
        pa.field("embedding", pa.list_(pa.float32(), EMBEDDING_DIM)),
        pa.field("embedding_dim", pa.int16(), nullable=False),
        pa.field("embedding_dtype", pa.string(), nullable=False),
        pa.field("embedding_normalization", pa.string(), nullable=False),
        pa.field("embedding_norm_before_l2", pa.float32()),
        pa.field("model_id", pa.string(), nullable=False),
        pa.field("model_revision", pa.string(), nullable=False),
        pa.field("muq_version", pa.string(), nullable=False),
        pa.field("model_dtype", pa.string(), nullable=False),
        pa.field("audio_decode_backend", pa.string(), nullable=False),
        pa.field("source_sample_rate", pa.int32()),
        pa.field("sample_rate", pa.int32(), nullable=False),
        pa.field("input_num_samples", pa.int64(), nullable=False),
        pa.field("internal_window_sec", pa.float32(), nullable=False),
        pa.field("internal_window_policy", pa.string(), nullable=False),
        pa.field("short_segment_policy", pa.string(), nullable=False),
        pa.field("minimum_segment_duration_sec", pa.float32(), nullable=False),
        pa.field("n_internal_windows", pa.int32()),
        pa.field("segment_duration_sec", pa.float64(), nullable=False),
        pa.field("device", pa.string(), nullable=False),
        pa.field("inference_status", pa.string(), nullable=False),
        pa.field("error_message", pa.string()),
        pa.field("config_hash", pa.string(), nullable=False),
        pa.field("git_commit", pa.string(), nullable=False),
        pa.field("source_audio_sha256", pa.string()),
        pa.field("created_at", UTC_TIMESTAMP, nullable=False),
    ]
)


def segment_id(track_id: str, segment_index: int) -> str:
    """Return a deterministic segment identifier scoped to an MTG track."""

    if segment_index < 0:
        raise ValueError("segment_index must be non-negative")
    return f"{track_id}:segment:{segment_index:04d}"


def write_parquet_atomic(
    rows: Iterable[Mapping[str, object]],
    schema: pa.Schema,
    destination: Path | str,
) -> None:
    """Write rows with an explicit schema, replacing the destination only on success."""

    output_path = Path(destination)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = output_path.with_suffix(output_path.suffix + ".tmp")
    table = pa.Table.from_pylist(list(rows), schema=schema)
    pq.write_table(table, temporary_path)
    os.replace(temporary_path, output_path)


def embedding_value(values: Sequence[float]) -> list[float]:
    """Validate an embedding before passing it to the fixed-size Arrow field."""

    if len(values) != EMBEDDING_DIM:
        raise ValueError(f"Expected {EMBEDDING_DIM} embedding values, received {len(values)}")
    return [float(value) for value in values]

from datetime import UTC, datetime
from pathlib import Path

import pyarrow.parquet as pq
import pytest

from diegesis_ai.music.schemas import (
    EMBEDDING_DIM,
    SEGMENT_EMBEDDINGS_SCHEMA,
    SEGMENTS_SCHEMA,
    embedding_value,
    segment_id,
    write_parquet_atomic,
)


def test_segment_id_is_deterministic() -> None:
    assert segment_id("track_000001", 3) == "track_000001:segment:0003"


def test_embedding_value_requires_512_values() -> None:
    assert len(embedding_value([0.0] * EMBEDDING_DIM)) == EMBEDDING_DIM
    with pytest.raises(ValueError, match="Expected 512"):
        embedding_value([0.0])


def test_write_segments_parquet_with_explicit_schema(tmp_path: Path) -> None:
    output = tmp_path / "segments.parquet"
    row = {
        "schema_version": "1.0",
        "run_id": "run-1",
        "track_id": "track_1",
        "artist_id": "artist_1",
        "album_id": "album_1",
        "segment_id": "track_1:segment:0000",
        "segment_index": 0,
        "source_segment_indices": [0],
        "audio_relative_path": "00/1.mp3",
        "audio_path": "data/raw/audio/00/1.mp3",
        "catalog_duration_sec": 309.0,
        "audio_duration_sec": 30.0,
        "tags": ["genre---rock"],
        "source_path_prefix": "00/",
        "source_is_excerpt": True,
        "raw_start_sec": 0.0,
        "raw_end_sec": 10.0,
        "raw_label": "start",
        "start_sec": 0.0,
        "end_sec": 10.0,
        "duration_sec": 10.0,
        "label": "start",
        "boundary_adjustment": None,
        "validation_status": "valid",
        "validation_message": None,
        "bpm": 120.0,
        "beats_sec": [0.5, 1.0],
        "downbeats_sec": [0.5],
        "beat_positions": [1, 2],
        "allin1_model": "harmonix-all",
        "allin1_implementation": "allin1_infer",
        "allin1_revision": "revision",
        "device": "cpu",
        "created_at": datetime.now(UTC),
    }

    write_parquet_atomic([row], SEGMENTS_SCHEMA, output)

    table = pq.read_table(output)
    assert table.schema == SEGMENTS_SCHEMA
    assert table.to_pylist()[0]["segment_id"] == "track_1:segment:0000"


def test_embedding_schema_uses_fixed_512_value_list() -> None:
    assert SEGMENT_EMBEDDINGS_SCHEMA.field("embedding").type.list_size == EMBEDDING_DIM

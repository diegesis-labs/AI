from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import pyarrow as pa
import pytest
import soundfile as sf
import torch

from diegesis_ai.music.embedding import (
    MuQMuLanEmbedder,
    build_embedding_error_row,
    build_embedding_row,
    load_audio_interval,
)
from diegesis_ai.music.schemas import EMBEDDING_DIM, SEGMENT_EMBEDDINGS_SCHEMA


class FakeMuQMuLan:
    def __call__(self, *, wavs: torch.Tensor, parallel_processing: bool) -> torch.Tensor:
        assert wavs.ndim == 2
        assert parallel_processing is False
        return torch.ones((1, EMBEDDING_DIM), device=wavs.device)


def _embedder() -> MuQMuLanEmbedder:
    return MuQMuLanEmbedder(
        FakeMuQMuLan(),
        model_id="model",
        model_revision="revision",
        device="cpu",
        sample_rate=24_000,
        internal_window_sec=10.0,
    )


def test_model_native_embedding_is_finally_l2_normalized() -> None:
    result = _embedder().embed(torch.zeros(25 * 24_000))

    assert result.n_internal_windows == 3
    assert result.norm_before_l2 == pytest.approx(EMBEDDING_DIM**0.5)
    assert np.linalg.norm(result.values) == pytest.approx(1.0)


def test_short_segment_is_passed_to_model_as_one_native_window() -> None:
    result = _embedder().embed(torch.zeros(24_000))

    assert result.input_num_samples == 24_000
    assert result.n_internal_windows == 1


def test_load_audio_interval_reads_boundary_and_resamples(tmp_path: Path) -> None:
    audio_path = tmp_path / "stereo.wav"
    source_sample_rate = 48_000
    sf.write(
        audio_path,
        np.zeros((source_sample_rate, 2), dtype=np.float32),
        source_sample_rate,
    )

    interval = load_audio_interval(
        audio_path,
        start_sec=0.25,
        end_sec=0.75,
        target_sample_rate=24_000,
    )

    assert interval.source_sample_rate == source_sample_rate
    assert interval.waveform.shape == (12_000,)


def test_build_embedding_row_records_model_native_metadata() -> None:
    result = _embedder().embed(torch.zeros(24_000))
    row = build_embedding_row(
        run_id="run-1",
        track_id="track-1",
        segment_id="track-1:segment:0000",
        segment_start_sec=0.0,
        segment_end_sec=1.0,
        segment_duration_sec=1.0,
        result=result,
        source_sample_rate=48_000,
        model_id="model",
        model_revision="revision",
        model_dtype="float32",
        sample_rate=24_000,
        internal_window_sec=10.0,
        internal_window_policy="model_native",
        short_segment_policy="skip_below_minimum",
        minimum_segment_duration_sec=0.05,
        device="cpu",
        config_hash="hash",
        git_commit="commit",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )

    assert len(row["embedding"]) == EMBEDDING_DIM
    assert row["embedding_normalization"] == "l2"
    assert row["n_internal_windows"] == 1
    assert row["inference_status"] == "success"
    assert pa.Table.from_pylist([row], schema=SEGMENT_EMBEDDINGS_SCHEMA).num_rows == 1


def test_embedding_error_row_conforms_to_schema() -> None:
    row = build_embedding_error_row(
        run_id="run-1",
        track_id="track-1",
        segment_id="track-1:segment:0000",
        segment_start_sec=0.0,
        segment_end_sec=0.0,
        segment_duration_sec=0.0,
        source_sample_rate=None,
        model_id="model",
        model_revision="revision",
        model_dtype="float32",
        sample_rate=24_000,
        internal_window_sec=10.0,
        internal_window_policy="model_native",
        short_segment_policy="skip_below_minimum",
        minimum_segment_duration_sec=0.05,
        device="cpu",
        inference_status="skipped_invalid_segment",
        error_message="non_positive_duration",
        config_hash="hash",
        git_commit="commit",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )

    assert row["embedding"] is None
    assert pa.Table.from_pylist([row], schema=SEGMENT_EMBEDDINGS_SCHEMA).num_rows == 1

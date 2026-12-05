from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

import pytest

from diegesis_ai.music.segmentation import (
    AnalysisCacheIdentity,
    StaleAnalysisCacheError,
    StructureAnalysis,
    StructureSegment,
    build_segment_rows,
    load_analysis_cache,
    write_analysis_cache,
)
from diegesis_ai.music.tracks import TrackRecord


def _analysis() -> StructureAnalysis:
    return StructureAnalysis(
        path=Path("data/raw/audio/00/1100.mp3"),
        bpm=120.0,
        beats=(0.5, 1.0),
        downbeats=(0.5,),
        beat_positions=(1, 2),
        segments=(
            StructureSegment(start=0.0, end=9.5, label="start"),
            StructureSegment(start=9.5, end=30.0, label="end"),
        ),
    )


def _identity() -> AnalysisCacheIdentity:
    return AnalysisCacheIdentity(
        track_id="track_0001100",
        audio_path="data/raw/audio/00/1100.mp3",
        audio_size_bytes=1234,
        audio_mtime_ns=5678,
        model="harmonix-all",
        implementation="allin1_infer",
        implementation_revision="revision",
        device="cpu",
    )


def _track() -> TrackRecord:
    return TrackRecord(
        track_id="track_0001100",
        artist_id="artist_000005",
        album_id="album_000174",
        relative_audio_path=PurePosixPath("00/1100.mp3"),
        audio_path=Path("data/raw/audio/00/1100.mp3"),
        catalog_duration_sec=309.0,
        tags=("genre---rock",),
    )


def test_analysis_cache_round_trip_and_identity_check(tmp_path: Path) -> None:
    cache_path = tmp_path / "track_0001100.json"
    identity = _identity()

    write_analysis_cache(_analysis(), identity, cache_path)

    assert load_analysis_cache(cache_path, identity) == _analysis()
    stale_identity = AnalysisCacheIdentity(**{**identity.__dict__, "device": "cuda"})
    with pytest.raises(StaleAnalysisCacheError):
        load_analysis_cache(cache_path, stale_identity)


def test_build_segment_rows_preserves_model_boundaries() -> None:
    rows = build_segment_rows(
        track=_track(),
        analysis=_analysis(),
        audio_duration_sec=30.0,
        run_id="run-1",
        source_path_prefix="00/",
        source_is_excerpt=True,
        allowed_labels=("start", "end"),
        boundary_policy="validate_only",
        boundary_tolerance_sec=0.01,
        model="harmonix-all",
        implementation="allin1_infer",
        implementation_revision="revision",
        device="cpu",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )

    assert [row["label"] for row in rows] == ["start", "end"]
    assert rows[0]["start_sec"] == rows[0]["raw_start_sec"] == 0.0
    assert rows[1]["end_sec"] == rows[1]["raw_end_sec"] == 30.0
    assert all(row["validation_status"] == "valid" for row in rows)
    assert rows[0]["catalog_duration_sec"] == 309.0
    assert rows[0]["audio_duration_sec"] == 30.0


def test_build_segment_rows_marks_invalid_boundaries_without_clamping() -> None:
    analysis = StructureAnalysis(
        path=_analysis().path,
        bpm=None,
        beats=(),
        downbeats=(),
        beat_positions=(),
        segments=(StructureSegment(start=29.0, end=31.0, label="other"),),
    )

    row = build_segment_rows(
        track=_track(),
        analysis=analysis,
        audio_duration_sec=30.0,
        run_id="run-1",
        source_path_prefix="00/",
        source_is_excerpt=True,
        allowed_labels=("start", "end"),
        boundary_policy="validate_only",
        boundary_tolerance_sec=0.01,
        model="harmonix-all",
        implementation="allin1_infer",
        implementation_revision="revision",
        device="cpu",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )[0]

    assert row["end_sec"] == 31.0
    assert row["boundary_adjustment"] is None
    assert row["validation_status"] == "invalid"
    assert row["validation_message"] == "end_after_audio,unsupported_label"


def test_build_segment_rows_marks_gaps_without_moving_boundaries() -> None:
    analysis = StructureAnalysis(
        path=_analysis().path,
        bpm=None,
        beats=(),
        downbeats=(),
        beat_positions=(),
        segments=(
            StructureSegment(start=0.0, end=5.0, label="start"),
            StructureSegment(start=6.0, end=10.0, label="end"),
        ),
    )

    rows = build_segment_rows(
        track=_track(),
        analysis=analysis,
        audio_duration_sec=30.0,
        run_id="run-1",
        source_path_prefix="00/",
        source_is_excerpt=True,
        allowed_labels=("start", "end"),
        boundary_policy="validate_only",
        boundary_tolerance_sec=0.01,
        model="harmonix-all",
        implementation="allin1_infer",
        implementation_revision="revision",
        device="cpu",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )

    assert rows[1]["start_sec"] == 6.0
    assert rows[1]["validation_message"] == "gap_after_previous"


def test_build_segment_rows_clamps_only_small_last_end_overrun() -> None:
    analysis = StructureAnalysis(
        path=_analysis().path,
        bpm=None,
        beats=(),
        downbeats=(),
        beat_positions=(),
        segments=(
            StructureSegment(start=0.0, end=20.0, label="start"),
            StructureSegment(start=20.0, end=30.006, label="end"),
        ),
    )

    row = build_segment_rows(
        track=_track(),
        analysis=analysis,
        audio_duration_sec=30.0,
        run_id="run-1",
        source_path_prefix="00/",
        source_is_excerpt=False,
        allowed_labels=("start", "end"),
        boundary_policy="clamp_last_end_to_audio",
        boundary_tolerance_sec=0.01,
        model="harmonix-all",
        implementation="allin1_infer",
        implementation_revision="revision",
        device="cpu",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )[1]

    assert row["raw_end_sec"] == 30.006
    assert row["end_sec"] == 30.0
    assert row["duration_sec"] == 10.0
    assert row["boundary_adjustment"] == "clamp_end_to_audio_duration"
    assert row["validation_status"] == "valid"
    assert row["validation_message"] is None

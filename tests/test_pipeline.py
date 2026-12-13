from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

import numpy as np
import soundfile as sf

from diegesis_ai.music.config import load_config
from diegesis_ai.music.embedding import SegmentEmbedding
from diegesis_ai.music.pipeline import (
    RunContext,
    run_embeddings,
    run_segmentation,
    semantic_config_hash,
)
from diegesis_ai.music.segmentation import StructureAnalysis, StructureSegment
from diegesis_ai.music.tracks import TrackRecord


class FakeAnalyzer:
    def __init__(self) -> None:
        self.closed = False

    def analyze(self, audio_path: Path) -> StructureAnalysis:
        return StructureAnalysis(
            path=audio_path,
            bpm=120.0,
            beats=(0.25, 0.75),
            downbeats=(0.25,),
            beat_positions=(1, 2),
            segments=(
                StructureSegment(0.0, 0.5, "start"),
                StructureSegment(0.5, 1.0, "end"),
            ),
        )

    def close(self) -> None:
        self.closed = True


class FakeEmbedder:
    internal_window_sec = 10.0

    def __init__(self) -> None:
        self.closed = False

    def embed(self, waveform) -> SegmentEmbedding:
        values = tuple([1.0 / (512**0.5)] * 512)
        return SegmentEmbedding(
            values=values,
            norm_before_l2=0.9,
            input_num_samples=waveform.numel(),
            n_internal_windows=1,
        )

    def close(self) -> None:
        self.closed = True


def _fixture(tmp_path: Path):
    audio_root = tmp_path / "audio"
    audio_path = audio_root / "00/1100.wav"
    audio_path.parent.mkdir(parents=True)
    sf.write(audio_path, np.zeros(24_000, dtype=np.float32), 24_000)

    base = load_config("configs/segment_embedding.yaml")
    config = replace(
        base,
        data=replace(base.data, audio_root=audio_root, selection_manifest=None),
        segmentation=replace(base.segmentation, work_dir=tmp_path / "work"),
        embedding=replace(
            base.embedding,
            device="cpu",
            model_cache_dir=tmp_path / "models",
        ),
        output=replace(
            base.output,
            allinone_cache_dir=tmp_path / "cache/allinone",
            embedding_cache_dir=tmp_path / "cache/embeddings",
            segments_path=tmp_path / "manifests/segments.parquet",
            embeddings_path=tmp_path / "embeddings/segment_embeddings.parquet",
        ),
    )
    track = TrackRecord(
        track_id="track_0001100",
        artist_id="artist_000005",
        album_id="album_000174",
        relative_audio_path=PurePosixPath("00/1100.wav"),
        audio_path=audio_path,
        catalog_duration_sec=309.0,
        tags=("genre---rock",),
    )
    context = RunContext(
        run_id="run-1",
        config_hash=semantic_config_hash(config),
        git_commit="commit",
        created_at=datetime(2026, 12, 5, tzinfo=UTC),
    )
    return config, track, context


def test_pipeline_writes_and_reuses_track_caches(tmp_path: Path) -> None:
    config, track, context = _fixture(tmp_path)
    analyzer = FakeAnalyzer()

    segment_rows = run_segmentation(
        config,
        [track],
        context,
        analyzer_factory=lambda _: analyzer,
    )

    assert len(segment_rows) == 2
    assert analyzer.closed is True
    assert config.output.segments_path.is_file()
    assert (config.output.allinone_cache_dir / f"{track.track_id}.json").is_file()

    cached_rows = run_segmentation(
        config,
        [track],
        context,
        analyzer_factory=lambda _: (_ for _ in ()).throw(
            AssertionError("analyzer should not load")
        ),
    )
    assert cached_rows == segment_rows

    embedder = FakeEmbedder()
    embedding_rows = run_embeddings(
        config,
        [track],
        context,
        embedder_factory=lambda _: embedder,
    )
    assert len(embedding_rows) == 2
    assert all(row["inference_status"] == "success" for row in embedding_rows)
    assert embedder.closed is True
    assert config.output.embeddings_path.is_file()

    reused_context = replace(context, run_id="run-2")
    cached_embeddings = run_embeddings(
        config,
        [track],
        reused_context,
        embedder_factory=lambda _: (_ for _ in ()).throw(
            AssertionError("embedder should not load")
        ),
    )
    assert len(cached_embeddings) == 2
    assert all(row["run_id"] == "run-2" for row in cached_embeddings)


def test_pipeline_skips_segments_below_configured_minimum(tmp_path: Path) -> None:
    config, track, context = _fixture(tmp_path)
    run_segmentation(
        config,
        [track],
        context,
        analyzer_factory=lambda _: FakeAnalyzer(),
    )
    config = replace(
        config,
        embedding=replace(config.embedding, minimum_segment_duration_sec=0.6),
    )
    context = replace(context, config_hash=semantic_config_hash(config))

    rows = run_embeddings(
        config,
        [track],
        context,
        embedder_factory=lambda _: (_ for _ in ()).throw(
            AssertionError("embedder should not load for too-short segments")
        ),
    )

    assert len(rows) == 2
    assert all(row["embedding"] is None for row in rows)
    assert all(row["inference_status"] == "skipped_too_short" for row in rows)
    assert all("below minimum 0.600000s" in row["error_message"] for row in rows)

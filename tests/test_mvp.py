import json
import zipfile
from dataclasses import replace
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from test_pipeline import FakeAnalyzer, FakeEmbedder, _fixture

from diegesis_ai.music.bundle import export_music_bundle
from diegesis_ai.music.pipeline import run_embeddings, run_segmentation
from diegesis_ai.music.segmentation import StructureSegment
from diegesis_ai.music.tracks import load_mtg_tracks, select_instrumental_tracks


class ConsecutiveAnalyzer(FakeAnalyzer):
    def analyze(self, path):
        return replace(
            super().analyze(path),
            segments=(
                StructureSegment(0, 0.01, "start"),
                StructureSegment(0.01, 0.02, "intro"),
                StructureSegment(0.02, 0.6, "intro"),
                StructureSegment(0.6, 0.99, "verse"),
                StructureSegment(0.99, 1, "end"),
            ),
        )


def test_merge_before_short_filter_and_contract_export(tmp_path: Path):
    config, track, context = _fixture(tmp_path)
    segments = run_segmentation(
        config, [track], context, analyzer_factory=lambda _: ConsecutiveAnalyzer()
    )
    assert len(segments) == 4
    assert segments[1]["start_sec"] == 0.01
    assert segments[1]["end_sec"] == 0.6
    assert segments[1]["source_segment_indices"] == [1, 2]
    embeddings = run_embeddings(config, [track], context, embedder_factory=lambda _: FakeEmbedder())
    release = tmp_path / "release"
    report = export_music_bundle([track], segments, embeddings, context, release)
    assert report["exported_segment_count"] == 2
    assert len(report["excluded_segments"]) == 2
    assert report["backend_ready"] is False
    with zipfile.ZipFile(release / "music_bundle_001.zip") as archive:
        assert set(archive.namelist()) == {
            "manifest.json",
            "tracks.jsonl",
            "segments.jsonl",
            "segment_embeddings.muq-mulan.parquet",
        }
        tracks = json.loads(archive.read("tracks.jsonl"))
        assert tracks["artist"] == tracks["license"] == ""
        assert tracks["duration_ms"] == 1000
        srows = [json.loads(line) for line in archive.read("segments.jsonl").splitlines()]
        assert srows[0]["start_ms"] == 10
        assert srows[0]["end_ms"] == 600
        assert all(i.compress_type == zipfile.ZIP_DEFLATED for i in archive.infolist())
    table = pq.read_table(release / "bundle_001/segment_embeddings.muq-mulan.parquet")
    assert table.column_names == ["id", "embedding"]
    assert table.num_rows == 2
    assert (
        release / "audio" / f"{track.track_id}.mp3"
    ).read_bytes() == track.audio_path.read_bytes()
    damaged = [dict(row) for row in embeddings]
    damaged[1]["embedding"] = [float("nan")] * 512
    with pytest.raises(ValueError, match="Invalid embedding"):
        export_music_bundle([track], segments, damaged, context, tmp_path / "invalid")
    assert not (tmp_path / "invalid").exists()
    with pytest.raises(ValueError, match="IDs must match"):
        export_music_bundle([track], segments, embeddings[1:], context, tmp_path / "missing")
    with pytest.raises(ValueError, match="size limits"):
        export_music_bundle(
            [track], segments, embeddings, context, tmp_path / "big", max_zip_bytes=1
        )


def test_export_splits_only_between_tracks(tmp_path: Path):
    config, track, context = _fixture(tmp_path)
    segments = run_segmentation(config, [track], context, analyzer_factory=lambda _: FakeAnalyzer())
    embeddings = run_embeddings(config, [track], context, embedder_factory=lambda _: FakeEmbedder())
    report = export_music_bundle([track], segments, embeddings, context, tmp_path / "one")
    second = replace(track, track_id="track_0002200")

    def duplicate(rows):
        return [
            {
                **row,
                "track_id": second.track_id,
                "segment_id": row["segment_id"].replace(track.track_id, second.track_id),
            }
            for row in rows
        ]

    split = export_music_bundle(
        [track, second],
        segments + duplicate(segments),
        embeddings + duplicate(embeddings),
        context,
        tmp_path / "split",
        max_unpacked_bytes=report["bundles"][0]["unpacked_bytes"],
    )
    assert len(split["bundles"]) == 2
    for i in [1, 2]:
        folder = tmp_path / f"split/bundle_{i:03d}"
        assert len((folder / "tracks.jsonl").read_text().splitlines()) == 1
        assert pq.read_table(folder / "segment_embeddings.muq-mulan.parquet").num_rows == 2


def test_vocal_selection_uses_exact_true_and_low_audio(tmp_path: Path):
    metadata = tmp_path / "mood.tsv"
    metadata.write_text(
        "TRACK_ID\tARTIST_ID\tALBUM_ID\tPATH\tDURATION\tTAGS\n"
        "track_1\ta\tb\t00/1.mp3\t2\tmood/theme---calm\n"
        "track_2\ta\tb\t00/2.mp3\t3\tmood/theme---sad\n"
    )
    tracks = load_mtg_tracks(metadata, tmp_path / "audio", "00/")
    rows = [
        {
            "track_id": "track_1",
            "audio_path": "data/raw/audio/00/1.low.mp3",
            "is_instrumental": True,
        },
        {
            "track_id": "track_2",
            "audio_path": "data/raw/audio/00/2.low.mp3",
            "is_instrumental": False,
        },
    ]
    path = tmp_path / "selection.parquet"
    pq.write_table(pa.Table.from_pylist(rows), path)
    selected = select_instrumental_tracks(tracks, path)
    assert len(selected) == 1
    assert selected[0].audio_path == tmp_path / "audio/00/1.low.mp3"
    rows.append(rows[0])
    pq.write_table(pa.Table.from_pylist(rows), path)
    with pytest.raises(ValueError, match="Duplicate"):
        select_instrumental_tracks(tracks, path)


def test_bad_gap_is_not_hidden_by_same_label_merge(tmp_path: Path):
    config, track, context = _fixture(tmp_path)

    class GapAnalyzer(FakeAnalyzer):
        def analyze(self, path):
            return replace(
                super().analyze(path),
                segments=(
                    StructureSegment(0, 0.4, "intro"),
                    StructureSegment(0.5, 1, "intro"),
                ),
            )

    rows = run_segmentation(config, [track], context, analyzer_factory=lambda _: GapAnalyzer())
    assert len(rows) == 2
    assert rows[1]["validation_status"] == "invalid"


def test_changed_audio_invalidates_embedding_cache(tmp_path: Path):
    config, track, context = _fixture(tmp_path)
    run_segmentation(config, [track], context, analyzer_factory=lambda _: FakeAnalyzer())
    run_embeddings(config, [track], context, embedder_factory=lambda _: FakeEmbedder())
    track.audio_path.write_bytes(track.audio_path.read_bytes() + b"changed")
    with pytest.raises(ValueError, match="Stale embedding cache metadata"):
        run_embeddings(config, [track], context, embedder_factory=lambda _: FakeEmbedder())

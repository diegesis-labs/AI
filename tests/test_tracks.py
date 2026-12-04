from pathlib import Path, PurePosixPath

import pytest

from diegesis_ai.music.tracks import load_mtg_tracks


def test_load_tracks_filters_prefix_and_preserves_all_tags(tmp_path: Path) -> None:
    metadata = tmp_path / "raw_30s.tsv"
    metadata.write_text(
        "TRACK_ID\tARTIST_ID\tALBUM_ID\tPATH\tDURATION\tTAGS\n"
        "track_1\tartist_1\talbum_1\t00/1.mp3\t30.5\tgenre---rock\tinstrument---guitar\n"
        "track_2\tartist_2\talbum_2\t01/2.mp3\t31.0\tgenre---jazz\n",
        encoding="utf-8",
    )

    tracks = load_mtg_tracks(metadata, tmp_path / "audio", path_prefix="00/")

    assert len(tracks) == 1
    track = tracks[0]
    assert track.track_id == "track_1"
    assert track.relative_audio_path == PurePosixPath("00/1.mp3")
    assert track.audio_path == tmp_path / "audio/00/1.mp3"
    assert track.catalog_duration_sec == 30.5
    assert track.tags == ("genre---rock", "instrument---guitar")


def test_load_tracks_rejects_unexpected_header(tmp_path: Path) -> None:
    metadata = tmp_path / "invalid.tsv"
    metadata.write_text("track\tpath\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Unexpected MTG metadata header"):
        load_mtg_tracks(metadata, tmp_path)

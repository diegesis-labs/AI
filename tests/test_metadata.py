from dataclasses import replace
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from test_pipeline import _fixture

from diegesis_ai.music.config import load_config
from diegesis_ai.music.metadata import build_track_metadata, license_to_spdx, load_track_metadata
from diegesis_ai.music.pipeline import semantic_config_hash


@pytest.mark.parametrize(
    "url, expected",
    [
        ("http://creativecommons.org/licenses/by-nc-sa/2.0/fr/", ("CC-BY-NC-SA-2.0", "fr")),
        ("https://creativecommons.org/licenses/by-sa/2.5/si/", ("CC-BY-SA-2.5", "si")),
        ("https://creativecommons.org/licenses/by-nc-nd/3.0/", ("CC-BY-NC-ND-3.0", None)),
        ("https://creativecommons.org/publicdomain/zero/1.0/", ("CC0-1.0", None)),
        ("https://creativecommons.org/publicdomain/mark/1.0/", ("CC-PDM-1.0", None)),
    ],
)
def test_cc_url_to_contract_spdx(url, expected):
    assert license_to_spdx(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/licenses/by/3.0/",
        "https://creativecommons.org/licenses/by/9.0/",
        "https://creativecommons.org/licenses/unknown/3.0/",
    ],
)
def test_unknown_license_is_not_guessed(url):
    with pytest.raises(ValueError):
        license_to_spdx(url)


def official_fixture(tmp_path):
    _, track, _ = _fixture(tmp_path)
    meta = tmp_path / "raw.meta.tsv"
    meta.write_text(
        "TRACK_ID\tARTIST_ID\tALBUM_ID\tTRACK_NAME\tARTIST_NAME\tURL\n"
        f"{track.track_id}\t{track.artist_id}\t{track.album_id}\tMusic\tArtist\t"
        "http://www.jamendo.com/track/1100\n"
    )
    license_file = tmp_path / "audio_licenses.txt"
    license_file.write_text(
        "00/1100.wav\nMusic by Artist from Jamendo: "
        "http://www.jamendo.com/track/1100\nAvailable under CC: "
        "http://creativecommons.org/licenses/by-nc-sa/2.0/fr/\n\n"
    )
    # Official source identifies mp3 files even though the synthetic inference fixture is WAV.
    track = replace(track, relative_audio_path=Path("00/1100.low.mp3"))
    license_file.write_text(license_file.read_text().replace("00/1100.wav", "00/1100.mp3"))
    return track, meta, license_file


def test_official_join_preserves_credit_and_country(tmp_path):
    track, meta, license_file = official_fixture(tmp_path)
    path = tmp_path / "metadata.parquet"
    report = build_track_metadata([track], meta, license_file, path)
    row = load_track_metadata(path)[track.track_id]
    assert report["unresolved_count"] == 0
    assert row["title"] == "Music"
    assert row["license"] == "CC-BY-NC-SA-2.0"
    assert "License jurisdiction: fr" in row["attribution"]
    assert "http://creativecommons.org/licenses/by-nc-sa/2.0/fr/" in row["attribution"]
    assert path.with_suffix(".provenance.json").exists()


def test_identity_conflict_fails_before_writing(tmp_path):
    track, meta, license_file = official_fixture(tmp_path)
    path = tmp_path / "metadata.parquet"
    with pytest.raises(ValueError, match="identity mismatch"):
        build_track_metadata([replace(track, artist_id="wrong")], meta, license_file, path)
    assert not path.exists()
    license_file.write_text(license_file.read_text().replace("Music by Artist", "Other by Artist"))
    with pytest.raises(ValueError, match="attribution mismatch"):
        build_track_metadata([track], meta, license_file, path)
    assert not path.exists()


@pytest.mark.parametrize("value", ["", "   ", "bad\x00text", "bad\ud800text"])
def test_invalid_required_text_fails(value, tmp_path):
    path = tmp_path / "metadata.parquet"
    # Surrogate strings cannot be serialized by Arrow itself; exercise the same text guard directly.
    from diegesis_ai.music.metadata import require_text

    with pytest.raises(ValueError):
        require_text(value, "artist")
    if "\ud800" not in value:
        pq.write_table(
            pa.Table.from_pylist(
                [
                    {
                        "track_id": "track_1",
                        "title": "Title",
                        "artist": value,
                        "license": "CC-BY-3.0",
                        "attribution": "Credit",
                    }
                ]
            ),
            path,
        )
        with pytest.raises(ValueError):
            load_track_metadata(path)


def test_descriptive_metadata_does_not_invalidate_inference_caches():
    config = load_config("configs/segment_embedding.yaml")
    config = replace(config, data=replace(config.data, selection_manifest=None))
    changed = replace(
        config, output=replace(config.output, track_metadata_path=Path("elsewhere.parquet"))
    )
    assert semantic_config_hash(config) == semantic_config_hash(changed)

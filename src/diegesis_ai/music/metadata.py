"""Resolve music contract fields from pinned official MTG metadata and audio credits."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlsplit

import pyarrow as pa
import pyarrow.parquet as pq

from diegesis_ai.music.pipeline import file_sha256
from diegesis_ai.music.tracks import TrackRecord

MTG_REVISION = "cafd8e20c265ed84f1e61f1c875327971f43a62f"
SOURCES = {
    "raw.meta.tsv": (
        "data/raw.meta.tsv",
        "bb1efa2876536cbe1a8b67db5dda15249ca144f0cff69e481b638803cbdc9aca",
    ),
    "audio_licenses.txt": (
        "audio_licenses.txt",
        "c207c476d1714dfc9061f5ae9f2047c0490bfaa5d861dc090acc786508948933",
    ),
}
ALLOWED_LICENSES = {
    f"CC-{kind}-{version}"
    for kind in ["BY", "BY-SA", "BY-NC", "BY-NC-SA", "BY-ND", "BY-NC-ND"]
    for version in ["1.0", "2.0", "2.5", "3.0", "4.0"]
} | {"CC0-1.0", "CC-PDM-1.0"}
TEXT_FIELDS = ("title", "artist", "license", "attribution")


def require_text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing metadata field: {field}")
    if any(ord(c) == 0 or 0xD800 <= ord(c) <= 0xDFFF for c in value):
        raise ValueError(f"Invalid metadata Unicode: {field}")
    return value.strip()


def license_to_spdx(url: str) -> tuple[str, str | None]:
    """Map CC URLs to contract identifiers; retain jurisdiction separately."""
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or parsed.netloc not in {
        "creativecommons.org",
        "www.creativecommons.org",
    }:
        raise ValueError(f"Unsupported license URL: {url}")
    path = parsed.path.strip("/").split("/")
    jurisdiction = None
    if len(path) in {3, 4} and path[0] == "licenses":
        identifier = f"CC-{path[1].upper()}-{path[2]}"
        if len(path) == 4:
            jurisdiction = path[3]
            if not re.fullmatch(r"[a-z]{2}", jurisdiction):
                raise ValueError(f"Unsupported license jurisdiction: {url}")
    elif path == ["publicdomain", "zero", "1.0"]:
        identifier = "CC0-1.0"
    elif path == ["publicdomain", "mark", "1.0"]:
        identifier = "CC-PDM-1.0"
    else:
        raise ValueError(f"Unsupported license URL: {url}")
    if identifier not in ALLOWED_LICENSES:
        raise ValueError(f"License is not allowed by music contract: {identifier}")
    return identifier, jurisdiction


def load_track_metadata(path: Path | str) -> dict[str, dict]:
    rows = pq.read_table(path).to_pylist()
    result = {}
    for row in rows:
        tid = require_text(row.get("track_id"), "track_id")
        if tid in result:
            raise ValueError(f"Duplicate metadata track ID: {tid}")
        for field in TEXT_FIELDS:
            row[field] = require_text(row.get(field), f"{tid}.{field}")
        if row["license"] not in ALLOWED_LICENSES:
            raise ValueError(f"Unsupported metadata license: {tid}")
        result[tid] = row
    return result


def build_track_metadata(
    tracks: list[TrackRecord], raw_meta: Path, audio_licenses: Path, destination: Path
) -> dict:
    """Join exact IDs and validate credit/source identity; never invent missing values."""
    with raw_meta.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        required = {"TRACK_ID", "ARTIST_ID", "ALBUM_ID", "TRACK_NAME", "ARTIST_NAME", "URL"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Unexpected raw.meta.tsv header")
        descriptions = {}
        for row in reader:
            tid = row["TRACK_ID"]
            if tid in descriptions:
                raise ValueError(f"Duplicate official metadata ID: {tid}")
            descriptions[tid] = row
    credits = {}
    for block in audio_licenses.read_text(encoding="utf-8").strip().split("\n\n"):
        lines = block.splitlines()
        if len(lines) != 3 or not re.fullmatch(r"\d{2}/\d+\.mp3", lines[0]):
            raise ValueError("Malformed audio_licenses.txt record")
        tid = "track_" + Path(lines[0]).stem.zfill(7)
        if tid in credits:
            raise ValueError(f"Duplicate audio license ID: {tid}")
        credits[tid] = lines

    rows = []
    for track in tracks:
        tid = track.track_id
        if tid not in descriptions or tid not in credits:
            raise ValueError(f"Missing official metadata or license: {tid}")
        source = descriptions[tid]
        lines = credits[tid]
        if (source["ARTIST_ID"], source["ALBUM_ID"]) != (track.artist_id, track.album_id):
            raise ValueError(f"Official artist/album identity mismatch: {tid}")
        if lines[0] != track.relative_audio_path.as_posix().replace(".low.mp3", ".mp3"):
            raise ValueError(f"Official license audio path mismatch: {tid}")
        title, artist = source["TRACK_NAME"], source["ARTIST_NAME"]
        expected_credit = f"{title} by {artist} from Jamendo: {source['URL']}"
        if lines[1] != expected_credit:
            raise ValueError(f"Official attribution mismatch: {tid}")
        track_url = urlsplit(source["URL"])
        if track_url.hostname not in {"jamendo.com", "www.jamendo.com"} or (
            track_url.path.rstrip("/") != f"/track/{int(tid.removeprefix('track_'))}"
        ):
            raise ValueError(f"Jamendo track URL mismatch: {tid}")
        license_url = lines[2].split()[-1]
        spdx, jurisdiction = license_to_spdx(license_url)
        attribution = " | ".join(lines[1:]) + f" | SPDX: {spdx}"
        if jurisdiction:
            attribution += f" | License jurisdiction: {jurisdiction}"
        rows.append(
            {
                "track_id": tid,
                "title": title,
                "artist": artist,
                "license": spdx,
                "attribution": attribution,
                "license_url": license_url,
                "license_jurisdiction": jurisdiction,
                "track_url": source["URL"],
                "artist_id": track.artist_id,
                "album_id": track.album_id,
                "metadata_source": "MTG raw.meta.tsv",
                "license_source": "MTG audio_licenses.txt",
            }
        )
    if len({row["track_id"] for row in rows}) != len(tracks):
        raise ValueError("Duplicate selection IDs")
    # Validate before publishing so a failed enrichment leaves no partial table.
    for row in rows:
        for field in TEXT_FIELDS:
            row[field] = require_text(row[field], f"{row['track_id']}.{field}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(".tmp.parquet")
    pq.write_table(pa.Table.from_pylist(rows), temporary)
    temporary.replace(destination)
    source_files = {"raw.meta.tsv": raw_meta, "audio_licenses.txt": audio_licenses}
    source_hashes = {name: file_sha256(path) for name, path in source_files.items()}
    pinned_sources = all(source_hashes[name] == SOURCES[name][1] for name in source_files)
    report = {
        "created_at": datetime.now(UTC).isoformat(),
        "track_count": len(rows),
        "unresolved_count": 0,
        "license_counts": dict(Counter(row["license"] for row in rows)),
        "jurisdiction_counts": dict(
            Counter(row["license_jurisdiction"] for row in rows if row["license_jurisdiction"])
        ),
        "metadata_sha256": file_sha256(destination),
        "source_revision": MTG_REVISION if pinned_sources else None,
        "sources": {
            name: {
                "sha256": source_hashes[name],
                "url": f"https://raw.githubusercontent.com/MTG/mtg-jamendo-dataset/{MTG_REVISION}/{SOURCES[name][0]}"
                if source_hashes[name] == SOURCES[name][1]
                else None,
                "local_path": str(path),
            }
            for name, path in source_files.items()
        },
    }
    destination.with_suffix(".provenance.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report


def prepare_metadata(config_path: Path | str = "configs/segment_embedding.yaml") -> dict:
    from diegesis_ai.music.config import load_config
    from diegesis_ai.music.prepare import download
    from diegesis_ai.music.tracks import load_mtg_tracks, select_instrumental_tracks

    config = load_config(config_path)
    for name, (relative, digest) in SOURCES.items():
        path = Path("data/meta") / name
        url = f"https://raw.githubusercontent.com/MTG/mtg-jamendo-dataset/{MTG_REVISION}/{relative}"
        download(url, path)
        if file_sha256(path) != digest:
            raise ValueError(f"Pinned MTG source checksum mismatch: {name}")
    tracks = load_mtg_tracks(
        config.data.metadata_path, config.data.audio_root, config.data.path_prefix
    )
    if config.data.filter_instrumental:
        if config.data.selection_manifest is None:
            raise ValueError("Selection manifest required")
        tracks = select_instrumental_tracks(tracks, config.data.selection_manifest)
    if config.output.track_metadata_path is None:
        raise ValueError("output.track_metadata_path is required")
    return build_track_metadata(
        tracks,
        Path("data/meta/raw.meta.tsv"),
        Path("data/meta/audio_licenses.txt"),
        config.output.track_metadata_path,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/segment_embedding.yaml"))
    args = parser.parse_args()
    print(json.dumps(prepare_metadata(args.config), ensure_ascii=False, indent=2))

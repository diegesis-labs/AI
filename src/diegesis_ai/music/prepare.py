"""Download and verify the official moodtheme audio-low 00 source, without raw_30s fallback."""

from __future__ import annotations

import hashlib
import json
import os
import tarfile
import urllib.request
from pathlib import Path, PurePosixPath

from diegesis_ai.music.config import load_config
from diegesis_ai.music.tracks import load_mtg_tracks, select_instrumental_tracks

ARCHIVE = "autotagging_moodtheme_audio-low-00.tar"
ARCHIVE_SHA256 = "848b0e7e65604f9d6060adf671a2e9373762a909a0c32bc60eb2d1634126a993"
BASE_URL = "https://cdn.freesound.org/mtg-jamendo/autotagging_moodtheme/audio-low/"
METADATA_URL = "https://raw.githubusercontent.com/MTG/mtg-jamendo-dataset/master/data/"


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download(url: str, destination: Path) -> None:
    if destination.exists():
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as source, temporary.open("wb") as target:
        while block := source.read(1024 * 1024):
            target.write(block)
    os.replace(temporary, destination)


def prepare() -> None:
    config = load_config("configs/segment_embedding.yaml")
    archive_path = Path("data/downloads") / ARCHIVE
    download(BASE_URL + ARCHIVE, archive_path)
    if sha256(archive_path) != ARCHIVE_SHA256:
        raise ValueError("Official archive SHA-256 mismatch; do not use this download")
    for filename in [
        "autotagging_moodtheme.tsv",
        "autotagging_moodtheme_audio-low_sha256_tracks.txt",
    ]:
        relative = filename if filename.endswith(".tsv") else "download/" + filename
        download(METADATA_URL + relative, Path("data/meta") / filename)
    tracks = load_mtg_tracks(
        config.data.metadata_path, config.data.audio_root, config.data.path_prefix
    )
    if config.data.selection_manifest is None:
        raise ValueError("Selection manifest is required")
    selected = select_instrumental_tracks(tracks, config.data.selection_manifest)
    expected = {t.relative_audio_path.with_suffix(".low.mp3").as_posix() for t in tracks}
    root = config.data.audio_root
    root.mkdir(parents=True, exist_ok=True)
    found = set()
    with tarfile.open(archive_path) as archive:
        for member in archive:
            path = PurePosixPath(member.name)
            if path.is_absolute() or ".." in path.parts or member.issym() or member.islnk():
                raise ValueError(f"Unsafe archive member: {member.name}")
            if member.isdir():
                continue
            name = path.as_posix()
            if name not in expected or not member.isfile() or name in found:
                raise ValueError(f"Unexpected archive member: {member.name}")
            found.add(name)
            destination = root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            source = archive.extractfile(member)
            if source is None:
                raise ValueError(f"Unreadable archive member: {member.name}")
            if not destination.exists():
                temporary = destination.with_suffix(".part")
                with source, temporary.open("wb") as target:
                    while block := source.read(1024 * 1024):
                        target.write(block)
                os.replace(temporary, destination)
            else:
                source.close()
    if found != expected:
        raise ValueError("Archive does not match the moodtheme 00 catalog")
    checksums = {}
    checksum_file = Path("data/meta/autotagging_moodtheme_audio-low_sha256_tracks.txt")
    for line in checksum_file.read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        checksums[name.lstrip("*")] = digest
    for name in sorted(expected):
        if name not in checksums or sha256(root / name) != checksums[name]:
            raise ValueError(f"Track SHA-256 mismatch: {name}")
    report = {
        "archive_url": BASE_URL + ARCHIVE,
        "archive_sha256": ARCHIVE_SHA256,
        "metadata_url": METADATA_URL + "autotagging_moodtheme.tsv",
        "metadata_sha256": sha256(config.data.metadata_path),
        "selection_manifest_sha256": sha256(config.data.selection_manifest),
        "catalog_tracks": len(tracks),
        "instrumental_tracks": len(selected),
        "verified_audio_files": len(expected),
    }
    (root / "source_verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    from diegesis_ai.music.metadata import prepare_metadata

    print(json.dumps(prepare_metadata(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    prepare()

"""MTG-Jamendo metadata loading and development-set selection."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

EXPECTED_COLUMNS = ("TRACK_ID", "ARTIST_ID", "ALBUM_ID", "PATH", "DURATION", "TAGS")


@dataclass(frozen=True)
class TrackRecord:
    track_id: str
    artist_id: str
    album_id: str
    relative_audio_path: PurePosixPath
    audio_path: Path
    catalog_duration_sec: float
    tags: tuple[str, ...]


def load_mtg_tracks(
    metadata_path: Path | str,
    audio_root: Path | str,
    path_prefix: str = "",
) -> list[TrackRecord]:
    """Load MTG rows, retaining every tag column after the fixed metadata columns."""

    metadata = Path(metadata_path)
    root = Path(audio_root)
    records: list[TrackRecord] = []

    with metadata.open(encoding="utf-8", newline="") as metadata_file:
        reader = csv.reader(metadata_file, delimiter="\t")
        try:
            header = tuple(next(reader))
        except StopIteration as exc:
            raise ValueError(f"MTG metadata is empty: {metadata}") from exc

        if header != EXPECTED_COLUMNS:
            raise ValueError(f"Unexpected MTG metadata header in {metadata}: {header!r}")

        for line_number, row in enumerate(reader, start=2):
            if len(row) < len(EXPECTED_COLUMNS):
                raise ValueError(
                    f"MTG metadata row {line_number} has {len(row)} fields; expected at least 6"
                )

            relative_path = PurePosixPath(row[3])
            relative_text = relative_path.as_posix()
            if path_prefix and not relative_text.startswith(path_prefix):
                continue

            try:
                duration_sec = float(row[4])
            except ValueError as exc:
                raise ValueError(
                    f"Invalid duration at MTG metadata row {line_number}: {row[4]!r}"
                ) from exc

            records.append(
                TrackRecord(
                    track_id=row[0],
                    artist_id=row[1],
                    album_id=row[2],
                    relative_audio_path=relative_path,
                    audio_path=root.joinpath(*relative_path.parts),
                    catalog_duration_sec=duration_sec,
                    tags=tuple(tag for tag in row[5:] if tag),
                )
            )

    return records

"""MTG metadata and externally judged instrumental selection."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import pyarrow.parquet as pq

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
            if relative_path.is_absolute() or ".." in relative_path.parts:
                raise ValueError(f"Unsafe MTG audio path: {relative_path}")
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

    ids = [track.track_id for track in records]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate track IDs in MTG metadata")
    return records


def select_instrumental_tracks(
    tracks: list[TrackRecord], manifest_path: Path | str
) -> list[TrackRecord]:
    """Use only explicit true judgements; keep MTG order and the configured audio root."""
    table = pq.read_table(manifest_path)
    required = {"track_id", "is_instrumental", "audio_path"}
    if not required.issubset(table.column_names):
        raise ValueError(f"Selection manifest requires columns: {sorted(required)}")
    judgements = table.to_pylist()
    ids = [row["track_id"] for row in judgements]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate track IDs in vocal-filter manifest")
    by_id = {track.track_id: track for track in tracks}
    if set(ids) != set(by_id):
        raise ValueError("Vocal-filter manifest must cover exactly the configured MTG subset")
    selected = set()
    for row in judgements:
        if type(row["is_instrumental"]) is not bool:
            raise ValueError(f"Missing or non-boolean judgement: {row['track_id']}")
        track = by_id[row["track_id"]]
        # External machine-local roots are not trusted; relative suffix must match MTG.
        expected = track.relative_audio_path.with_suffix(".low.mp3")
        source = PurePosixPath(row["audio_path"])
        if source.parts[-len(expected.parts) :] != expected.parts:
            raise ValueError(f"Vocal-filter audio path mismatch: {row['track_id']}")
        if row["is_instrumental"]:
            selected.add(row["track_id"])
    if not selected:
        raise ValueError("No instrumental tracks selected")
    from dataclasses import replace

    return [
        replace(
            track,
            relative_audio_path=track.relative_audio_path.with_suffix(".low.mp3"),
            audio_path=track.audio_path.with_suffix(".low.mp3"),
        )
        for track in tracks
        if track.track_id in selected
    ]

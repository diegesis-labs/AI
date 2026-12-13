"""Read an existing music run and print reproducible descriptive statistics as JSON."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pyarrow.parquet as pq
import soundfile as sf


def summarize(values: list[float]) -> dict:
    ordered = sorted(values)
    if not ordered:
        return {"count": 0}

    def percentile(p: float) -> float:
        position = (len(ordered) - 1) * p
        index = int(position)
        return ordered[index] + (ordered[min(index + 1, len(ordered) - 1)] - ordered[index]) * (
            position - index
        )

    return {
        "count": len(ordered),
        "total_sec": sum(ordered),
        "mean_sec": sum(ordered) / len(ordered),
        "min_sec": ordered[0],
        "p25_sec": percentile(0.25),
        "median_sec": percentile(0.5),
        "p75_sec": percentile(0.75),
        "p90_sec": percentile(0.9),
        "p95_sec": percentile(0.95),
        "max_sec": ordered[-1],
        "under_1s": sum(x < 1 for x in ordered),
        "under_5s": sum(x < 5 for x in ordered),
        "under_10s": sum(x < 10 for x in ordered),
        "over_60s": sum(x > 60 for x in ordered),
        "over_120s": sum(x > 120 for x in ordered),
    }


def statistics(run_dir: Path) -> dict:
    run = json.loads((run_dir / "run.json").read_text())
    cache = Path(run["config"]["output"]["allinone_cache_dir"])
    raw = [
        segment
        for tid in run["track_ids"]
        for segment in json.loads((cache / f"{tid}.json").read_text())["segments"]
    ]
    merged = pq.read_table(run_dir / "segments.internal.parquet").to_pylist()
    embeddings = pq.read_table(run_dir / "embeddings.internal.parquet").to_pylist()
    release = run_dir / "release"
    final = [
        json.loads(line)
        for path in sorted(release.glob("bundle_*/segments.jsonl"))
        for line in path.read_text().splitlines()
    ]
    if len({x["id"] for x in final}) != len(final):
        raise ValueError("Duplicate final segment IDs")
    by_id = {row["segment_id"]: row for row in merged}
    stages = {
        "raw": [(x["label"], x["end"] - x["start"]) for x in raw],
        "merged": [(x["label"], x["duration_sec"]) for x in merged],
        "final": [(by_id[x["id"]]["label"], (x["end_ms"] - x["start_ms"]) / 1000) for x in final],
    }
    selected_audio_sec = sum(
        sf.info(track["audio_path"]).duration for track in run["selected_tracks"]
    )
    short_ids = {
        x["segment_id"] for x in embeddings if x["inference_status"] == "skipped_too_short"
    }
    short = [by_id[sid] for sid in short_ids]
    start = datetime.fromisoformat(run["context"]["created_at"]).timestamp()
    segment_end = (run_dir / "segments.internal.parquet").stat().st_mtime
    embedding_end = (run_dir / "embeddings.internal.parquet").stat().st_mtime
    end = (run_dir / "all.completed.json").stat().st_mtime
    file_paths = [run_dir / "segments.internal.parquet", run_dir / "embeddings.internal.parquet"]
    file_paths += sorted(p for p in release.rglob("*") if p.is_file() and "audio" not in p.parts)
    counts = Counter(x["track_id"] for x in final)
    return {
        "run_id": run["context"]["run_id"],
        "code_commit": run["context"]["git_commit"],
        "population": "The same selected tracks at all three stages; raw is before end clamping",
        "track_count": len(run["track_ids"]),
        "stages": {
            name: summarize([duration for _, duration in rows]) for name, rows in stages.items()
        },
        "labels": {
            label: {
                name: summarize([d for key, d in rows if key == label])
                for name, rows in stages.items()
            }
            for label in sorted({label for label, _ in stages["raw"]})
        },
        "merged_groups": sum(len(x["source_segment_indices"]) > 1 for x in merged),
        "max_group_sources": max(len(x["source_segment_indices"]) for x in merged),
        "boundary_clamps": sum(x["boundary_adjustment"] is not None for x in merged),
        "short_exclusions": {
            "count": len(short),
            "total_sec": sum(x["duration_sec"] for x in short),
            "labels": dict(Counter(x["label"] for x in short)),
        },
        "selected_audio_sec": selected_audio_sec,
        "final_coverage_ratio": sum(d for _, d in stages["final"]) / selected_audio_sec,
        "segments_per_track": {
            key.removesuffix("_sec"): value
            for key, value in summarize(
                [float(counts.get(tid, 0)) for tid in run["track_ids"]]
            ).items()
            if key in {"count", "min_sec", "mean_sec", "median_sec", "max_sec"}
        },
        "tracks_without_final_segments": sum(tid not in counts for tid in run["track_ids"]),
        "single_segment_tracks": sum(value == 1 for value in counts.values()),
        "embedding_statuses": dict(Counter(x["inference_status"] for x in embeddings)),
        "longest_final_segments": sorted(
            [
                {
                    "id": x["id"],
                    "label": by_id[x["id"]]["label"],
                    "duration_sec": (x["end_ms"] - x["start_ms"]) / 1000,
                }
                for x in final
            ],
            key=lambda x: x["duration_sec"],
            reverse=True,
        )[:5],
        "timing": {
            "method": "run.created_at and original file mtimes, not monotonic stage timers",
            "start_kst": datetime.fromtimestamp(start, ZoneInfo("Asia/Seoul")).isoformat(),
            "end_kst": datetime.fromtimestamp(end, ZoneInfo("Asia/Seoul")).isoformat(),
            "segment_phase_sec": segment_end - start,
            "embedding_phase_sec": embedding_end - segment_end,
            "finalize_sec": end - embedding_end,
            "total_sec": end - start,
        },
        "file_bytes": {str(p.relative_to(run_dir)): p.stat().st_size for p in file_paths},
        "selected_audio_bytes": sum(p.stat().st_size for p in (release / "audio").glob("*.mp3")),
        "release_total_bytes": sum(p.stat().st_size for p in release.rglob("*") if p.is_file()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    args = parser.parse_args()
    print(json.dumps(statistics(args.run_dir), ensure_ascii=False, indent=2, allow_nan=False))

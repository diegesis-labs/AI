"""YAML configuration for the music segment embedding pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class DataConfig:
    metadata_path: Path
    audio_root: Path
    path_prefix: str
    source_is_excerpt: bool
    filter_instrumental: bool
    selection_manifest: Path | None = None


@dataclass(frozen=True)
class SegmentationConfig:
    implementation: str
    implementation_revision: str
    model: str
    device: str
    work_dir: Path
    boundary_policy: str
    boundary_tolerance_sec: float
    include_labels: tuple[str, ...]
    merge_consecutive_labels: bool = True


@dataclass(frozen=True)
class EmbeddingConfig:
    model_id: str
    model_revision: str
    model_cache_dir: Path
    device: str
    sample_rate: int
    internal_window_sec: float
    dtype: str
    windowing: str
    short_segment_policy: str
    minimum_segment_duration_sec: float
    output_normalization: str


@dataclass(frozen=True)
class OutputConfig:
    allinone_cache_dir: Path
    embedding_cache_dir: Path
    segments_path: Path
    embeddings_path: Path
    overwrite: bool
    track_metadata_path: Path | None = None


@dataclass(frozen=True)
class PipelineConfig:
    data: DataConfig
    segmentation: SegmentationConfig
    embedding: EmbeddingConfig
    output: OutputConfig


def _required(mapping: dict[str, Any], key: str, section: str) -> Any:
    try:
        return mapping[key]
    except KeyError as exc:
        raise ValueError(f"Missing required config value: {section}.{key}") from exc


def _section(document: dict[str, Any], name: str) -> dict[str, Any]:
    value = _required(document, name, "root")
    if not isinstance(value, dict):
        raise TypeError(f"Config section must be a mapping: {name}")
    return value


def _required_bool(mapping: dict[str, Any], key: str, section: str) -> bool:
    value = _required(mapping, key, section)
    if not isinstance(value, bool):
        raise TypeError(f"Config value must be a boolean: {section}.{key}")
    return value


def load_config(path: Path | str) -> PipelineConfig:
    """Load and validate the pipeline YAML without resolving paths against the machine."""

    config_path = Path(path)
    with config_path.open(encoding="utf-8") as config_file:
        document = yaml.safe_load(config_file)

    if not isinstance(document, dict):
        raise TypeError("Config root must be a mapping")

    data = _section(document, "data")
    segmentation = _section(document, "segmentation")
    embedding = _section(document, "embedding")
    output = _section(document, "output")

    include_labels = _required(segmentation, "include_labels", "segmentation")
    if not isinstance(include_labels, list) or not all(
        isinstance(label, str) for label in include_labels
    ):
        raise ValueError("segmentation.include_labels must be a list of strings")

    return PipelineConfig(
        data=DataConfig(
            metadata_path=Path(_required(data, "metadata_path", "data")),
            audio_root=Path(_required(data, "audio_root", "data")),
            path_prefix=str(_required(data, "path_prefix", "data")),
            source_is_excerpt=_required_bool(data, "source_is_excerpt", "data"),
            filter_instrumental=_required_bool(data, "filter_instrumental", "data"),
            selection_manifest=Path(data["selection_manifest"])
            if data.get("selection_manifest")
            else None,
        ),
        segmentation=SegmentationConfig(
            implementation=str(_required(segmentation, "implementation", "segmentation")),
            implementation_revision=str(
                _required(segmentation, "implementation_revision", "segmentation")
            ),
            model=str(_required(segmentation, "model", "segmentation")),
            device=str(_required(segmentation, "device", "segmentation")),
            work_dir=Path(_required(segmentation, "work_dir", "segmentation")),
            boundary_policy=str(_required(segmentation, "boundary_policy", "segmentation")),
            boundary_tolerance_sec=float(
                _required(segmentation, "boundary_tolerance_sec", "segmentation")
            ),
            include_labels=tuple(include_labels),
            merge_consecutive_labels=_required_bool(
                segmentation, "merge_consecutive_labels", "segmentation"
            ),
        ),
        embedding=EmbeddingConfig(
            model_id=str(_required(embedding, "model_id", "embedding")),
            model_revision=str(_required(embedding, "model_revision", "embedding")),
            model_cache_dir=Path(_required(embedding, "model_cache_dir", "embedding")),
            device=str(_required(embedding, "device", "embedding")),
            sample_rate=int(_required(embedding, "sample_rate", "embedding")),
            internal_window_sec=float(_required(embedding, "internal_window_sec", "embedding")),
            dtype=str(_required(embedding, "dtype", "embedding")),
            windowing=str(_required(embedding, "windowing", "embedding")),
            short_segment_policy=str(_required(embedding, "short_segment_policy", "embedding")),
            minimum_segment_duration_sec=float(
                _required(embedding, "minimum_segment_duration_sec", "embedding")
            ),
            output_normalization=str(_required(embedding, "output_normalization", "embedding")),
        ),
        output=OutputConfig(
            allinone_cache_dir=Path(_required(output, "allinone_cache_dir", "output")),
            embedding_cache_dir=Path(_required(output, "embedding_cache_dir", "output")),
            segments_path=Path(_required(output, "segments_path", "output")),
            embeddings_path=Path(_required(output, "embeddings_path", "output")),
            overwrite=_required_bool(output, "overwrite", "output"),
            track_metadata_path=Path(output["track_metadata_path"])
            if output.get("track_metadata_path")
            else None,
        ),
    )

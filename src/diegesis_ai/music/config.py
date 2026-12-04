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
    filter_instrumental: bool


@dataclass(frozen=True)
class SegmentationConfig:
    implementation: str
    implementation_revision: str
    model: str
    device: str
    work_dir: Path
    boundary_policy: str
    include_labels: tuple[str, ...]


@dataclass(frozen=True)
class EmbeddingConfig:
    model_id: str
    model_revision: str
    model_cache_dir: Path
    device: str
    sample_rate: int
    dtype: str
    windowing: str
    short_segment_policy: str
    output_normalization: str


@dataclass(frozen=True)
class OutputConfig:
    allinone_cache_dir: Path
    embedding_cache_dir: Path
    segments_path: Path
    embeddings_path: Path
    overwrite: bool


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
            filter_instrumental=bool(_required(data, "filter_instrumental", "data")),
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
            include_labels=tuple(include_labels),
        ),
        embedding=EmbeddingConfig(
            model_id=str(_required(embedding, "model_id", "embedding")),
            model_revision=str(_required(embedding, "model_revision", "embedding")),
            model_cache_dir=Path(_required(embedding, "model_cache_dir", "embedding")),
            device=str(_required(embedding, "device", "embedding")),
            sample_rate=int(_required(embedding, "sample_rate", "embedding")),
            dtype=str(_required(embedding, "dtype", "embedding")),
            windowing=str(_required(embedding, "windowing", "embedding")),
            short_segment_policy=str(_required(embedding, "short_segment_policy", "embedding")),
            output_normalization=str(_required(embedding, "output_normalization", "embedding")),
        ),
        output=OutputConfig(
            allinone_cache_dir=Path(_required(output, "allinone_cache_dir", "output")),
            embedding_cache_dir=Path(_required(output, "embedding_cache_dir", "output")),
            segments_path=Path(_required(output, "segments_path", "output")),
            embeddings_path=Path(_required(output, "embeddings_path", "output")),
            overwrite=bool(_required(output, "overwrite", "output")),
        ),
    )

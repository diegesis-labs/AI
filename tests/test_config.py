from pathlib import Path

import pytest

from diegesis_ai.music.config import load_config


def test_load_project_config() -> None:
    config = load_config(Path("configs/segment_embedding.yaml"))

    assert config.data.metadata_path == Path("data/meta/autotagging_moodtheme.tsv")
    assert config.data.filter_instrumental is True
    assert config.segmentation.merge_consecutive_labels is True
    assert config.data.path_prefix == "00/"
    assert config.data.source_is_excerpt is False
    assert config.segmentation.model == "harmonix-all"
    assert config.segmentation.work_dir == Path("data/work/allinone")
    assert config.segmentation.boundary_policy == "clamp_last_end_to_audio"
    assert config.segmentation.boundary_tolerance_sec == 0.01
    assert "start" in config.segmentation.include_labels
    assert "end" in config.segmentation.include_labels
    assert config.embedding.windowing == "model_native"
    assert config.embedding.short_segment_policy == "skip_below_minimum"
    assert config.embedding.minimum_segment_duration_sec == 0.05
    assert config.embedding.internal_window_sec == 10.0
    assert config.embedding.model_cache_dir == Path("data/models/muq-mulan")


def test_config_rejects_missing_sections(tmp_path: Path) -> None:
    config_path = tmp_path / "invalid.yaml"
    config_path.write_text("data: {}\n", encoding="utf-8")

    with pytest.raises(ValueError, match="root.segmentation"):
        load_config(config_path)


def test_config_rejects_quoted_boolean(tmp_path: Path) -> None:
    config_text = Path("configs/segment_embedding.yaml").read_text(encoding="utf-8")
    config_path = tmp_path / "invalid.yaml"
    config_path.write_text(
        config_text.replace("overwrite: false", 'overwrite: "false"'),
        encoding="utf-8",
    )

    with pytest.raises(TypeError, match="output.overwrite"):
        load_config(config_path)

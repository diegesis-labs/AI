"""MuQ-MuLan model-native segment embeddings and audio interval loading."""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any, Self

import soundfile as sf
import torch
import torchaudio.functional as audio_functional
from torch.nn import functional

from diegesis_ai.music.schemas import EMBEDDING_DIM, SCHEMA_VERSION, embedding_value

MUQ_VERSION = version("muq")
AUDIO_DECODE_BACKEND = "soundfile"


@dataclass(frozen=True)
class AudioInterval:
    waveform: torch.Tensor
    source_sample_rate: int


@dataclass(frozen=True)
class SegmentEmbedding:
    values: tuple[float, ...]
    norm_before_l2: float
    input_num_samples: int
    n_internal_windows: int


class MuQMuLanEmbedder:
    """Run MuQ-MuLan once per complete segment and normalize its mean output."""

    def __init__(
        self,
        model: Any,
        *,
        model_id: str,
        model_revision: str,
        device: str,
        sample_rate: int,
        internal_window_sec: float,
    ) -> None:
        self.model = model
        self.model_id = model_id
        self.model_revision = model_revision
        self.device = device
        self.sample_rate = sample_rate
        self.internal_window_sec = internal_window_sec

    @classmethod
    def from_pretrained(
        cls,
        *,
        model_id: str,
        model_revision: str,
        model_cache_dir: Path | str,
        device: str,
        sample_rate: int,
        internal_window_sec: float,
    ) -> Self:
        if device == "mps" and not torch.backends.mps.is_available():
            raise RuntimeError("MPS was requested but is not available")
        if device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA was requested but is not available")

        from muq import MuQMuLan

        cache_dir = Path(model_cache_dir)
        cache_dir.mkdir(parents=True, exist_ok=True)
        model = MuQMuLan.from_pretrained(
            model_id,
            revision=model_revision,
            cache_dir=cache_dir,
        )
        model.eval()
        model.to(device=device, dtype=torch.float32)

        model_sample_rate = int(model.sr)
        if model_sample_rate != sample_rate:
            raise ValueError(
                f"Configured sample rate {sample_rate} does not match model rate "
                f"{model_sample_rate}"
            )
        model_window_sec = float(model.clip_secs)
        if model_window_sec != internal_window_sec:
            raise ValueError(
                f"Configured internal window {internal_window_sec} does not match model window "
                f"{model_window_sec}"
            )

        return cls(
            model,
            model_id=model_id,
            model_revision=model_revision,
            device=device,
            sample_rate=sample_rate,
            internal_window_sec=model_window_sec,
        )

    def embed(self, waveform: torch.Tensor) -> SegmentEmbedding:
        if waveform.ndim != 1:
            raise ValueError(f"Expected mono waveform with one dimension, got {waveform.shape}")
        if waveform.numel() == 0:
            raise ValueError("Cannot embed an empty waveform")

        waveform = waveform.to(device=self.device, dtype=torch.float32)
        with torch.inference_mode():
            output = self.model(wavs=waveform.unsqueeze(0), parallel_processing=False)

        if output.shape != (1, EMBEDDING_DIM):
            raise ValueError(
                f"Expected MuQ-MuLan output shape (1, {EMBEDDING_DIM}), got {output.shape}"
            )

        mean_embedding = output[0].to(dtype=torch.float32)
        norm = torch.linalg.vector_norm(mean_embedding)
        norm_value = float(norm.detach().cpu())
        if not math.isfinite(norm_value) or norm_value <= 0:
            raise ValueError(f"Cannot L2-normalize embedding with norm {norm_value}")

        normalized = functional.normalize(mean_embedding, p=2, dim=0)
        values = tuple(float(value) for value in normalized.detach().cpu().tolist())
        samples_per_window = int(self.sample_rate * self.internal_window_sec)
        n_internal_windows = math.ceil(waveform.numel() / samples_per_window)
        return SegmentEmbedding(
            values=values,
            norm_before_l2=norm_value,
            input_num_samples=waveform.numel(),
            n_internal_windows=n_internal_windows,
        )

    def close(self) -> None:
        self.model.to("cpu")
        if self.device == "mps" and torch.backends.mps.is_available():
            torch.mps.empty_cache()
        if self.device == "cuda" and torch.cuda.is_available():
            torch.cuda.empty_cache()


def load_audio_interval(
    audio_path: Path | str,
    *,
    start_sec: float,
    end_sec: float,
    target_sample_rate: int,
) -> AudioInterval:
    """Decode only one interval, mix channels to mono, and resample to model rate."""

    if not math.isfinite(start_sec) or not math.isfinite(end_sec):
        raise ValueError("Audio interval boundaries must be finite")
    if start_sec < 0 or end_sec <= start_sec:
        raise ValueError(f"Invalid audio interval: {start_sec}..{end_sec}")

    info = sf.info(str(audio_path))
    start_frame = round(start_sec * info.samplerate)
    end_frame = round(end_sec * info.samplerate)
    if end_frame > info.frames:
        raise ValueError(
            f"Audio interval ends at frame {end_frame}, beyond file length {info.frames}"
        )

    samples, source_sample_rate = sf.read(
        str(audio_path),
        start=start_frame,
        stop=end_frame,
        dtype="float32",
        always_2d=True,
    )
    waveform = torch.from_numpy(samples).mean(dim=1)
    if waveform.numel() == 0:
        raise ValueError("Decoded audio interval is empty")
    if source_sample_rate != target_sample_rate:
        waveform = audio_functional.resample(
            waveform,
            orig_freq=source_sample_rate,
            new_freq=target_sample_rate,
        )
    return AudioInterval(
        waveform=waveform.contiguous(),
        source_sample_rate=int(source_sample_rate),
    )


def build_embedding_row(
    *,
    run_id: str,
    track_id: str,
    segment_id: str,
    segment_start_sec: float,
    segment_end_sec: float,
    segment_duration_sec: float,
    result: SegmentEmbedding,
    source_sample_rate: int,
    model_id: str,
    model_revision: str,
    model_dtype: str,
    sample_rate: int,
    internal_window_sec: float,
    internal_window_policy: str,
    short_segment_policy: str,
    minimum_segment_duration_sec: float,
    device: str,
    config_hash: str,
    git_commit: str,
    created_at: datetime,
) -> dict[str, object]:
    """Create one successful row for the fixed embedding Parquet schema."""

    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "track_id": track_id,
        "segment_id": segment_id,
        "segment_start_sec": segment_start_sec,
        "segment_end_sec": segment_end_sec,
        "embedding": embedding_value(result.values),
        "embedding_dim": EMBEDDING_DIM,
        "embedding_dtype": "float32",
        "embedding_normalization": "l2",
        "embedding_norm_before_l2": result.norm_before_l2,
        "model_id": model_id,
        "model_revision": model_revision,
        "muq_version": MUQ_VERSION,
        "model_dtype": model_dtype,
        "audio_decode_backend": AUDIO_DECODE_BACKEND,
        "source_sample_rate": source_sample_rate,
        "sample_rate": sample_rate,
        "input_num_samples": result.input_num_samples,
        "internal_window_sec": internal_window_sec,
        "internal_window_policy": internal_window_policy,
        "short_segment_policy": short_segment_policy,
        "minimum_segment_duration_sec": minimum_segment_duration_sec,
        "n_internal_windows": result.n_internal_windows,
        "segment_duration_sec": segment_duration_sec,
        "device": device,
        "inference_status": "success",
        "error_message": None,
        "config_hash": config_hash,
        "git_commit": git_commit,
        "created_at": created_at,
    }


def build_embedding_error_row(
    *,
    run_id: str,
    track_id: str,
    segment_id: str,
    segment_start_sec: float,
    segment_end_sec: float,
    segment_duration_sec: float,
    source_sample_rate: int | None,
    model_id: str,
    model_revision: str,
    model_dtype: str,
    sample_rate: int,
    internal_window_sec: float,
    internal_window_policy: str,
    short_segment_policy: str,
    minimum_segment_duration_sec: float,
    device: str,
    inference_status: str,
    error_message: str,
    config_hash: str,
    git_commit: str,
    created_at: datetime,
) -> dict[str, object]:
    """Create a traceable row when a segment is invalid or inference fails."""

    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "track_id": track_id,
        "segment_id": segment_id,
        "segment_start_sec": segment_start_sec,
        "segment_end_sec": segment_end_sec,
        "embedding": None,
        "embedding_dim": EMBEDDING_DIM,
        "embedding_dtype": "float32",
        "embedding_normalization": "l2",
        "embedding_norm_before_l2": None,
        "model_id": model_id,
        "model_revision": model_revision,
        "muq_version": MUQ_VERSION,
        "model_dtype": model_dtype,
        "audio_decode_backend": AUDIO_DECODE_BACKEND,
        "source_sample_rate": source_sample_rate,
        "sample_rate": sample_rate,
        "input_num_samples": 0,
        "internal_window_sec": internal_window_sec,
        "internal_window_policy": internal_window_policy,
        "short_segment_policy": short_segment_policy,
        "minimum_segment_duration_sec": minimum_segment_duration_sec,
        "n_internal_windows": None,
        "segment_duration_sec": segment_duration_sec,
        "device": device,
        "inference_status": inference_status,
        "error_message": error_message,
        "config_hash": config_hash,
        "git_commit": git_commit,
        "created_at": created_at,
    }

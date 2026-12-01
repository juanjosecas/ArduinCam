"""Read OpenMV sidecars without executing their contents."""

import math
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RecordingMetadata:
    summary: dict[str, str]
    fps: float
    fps_source: str
    warnings: tuple[str, ...]
    frames_csv: Path | None
    events_log: Path | None


def read_metadata(video: Path, fallback_fps: float = 15.0) -> RecordingMetadata:
    """Read optional sidecars and select the nominal acquisition rate."""
    if not math.isfinite(fallback_fps) or fallback_fps <= 0:
        raise ValueError("Fallback FPS must be finite and positive")
    summary_path = video.with_name(video.stem + "_summary.txt")
    frames = video.with_name(video.stem + "_frames.csv")
    events = video.with_name(video.stem + "_events.log")
    values: dict[str, str] = {}
    warnings: list[str] = []
    try:
        for line in summary_path.read_text(encoding="utf-8-sig").splitlines():
            key, separator, value = line.partition("=")
            key = key.strip()
            if not separator or not key:
                if line.strip():
                    warnings.append("Malformed summary line")
                continue
            if key in values:
                warnings.append(f"Duplicate summary key: {key}")
                continue
            values[key] = value.strip()
    except (OSError, UnicodeError) as exc:
        warnings.append(f"Summary unavailable: {exc}")
    fps = fallback_fps
    source = "fallback"
    try:
        nominal = float(values.get("fps_target", "nan"))
        if not math.isfinite(nominal) or nominal <= 0:
            raise ValueError
        fps, source = nominal, "fps_target"
    except ValueError:
        warnings.append("Nominal FPS unavailable or invalid; using fallback")
    if values.get("status") not in (None, "COMPLETE"):
        warnings.append("Recording status is not COMPLETE")
    for key in ("frames_missing", "slots_skipped"):
        if key in values:
            try:
                count = int(values[key])
                if count < 0:
                    raise ValueError
                if count:
                    warnings.append(f"{key}: {count}; constant FPS may alter timing")
            except ValueError:
                warnings.append(f"Invalid {key}")
    if "file_size" in values:
        try:
            if int(values["file_size"]) != video.stat().st_size:
                warnings.append("Recorded file size differs from actual size")
        except (ValueError, OSError):
            warnings.append("Cannot verify recorded file size")
    return RecordingMetadata(
        values, fps, source, tuple(warnings),
        frames if frames.is_file() else None,
        events if events.is_file() else None,
    )

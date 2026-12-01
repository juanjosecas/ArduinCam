"""Validated, non-destructive MJPEG remuxing."""

import math
import os
import subprocess
import tempfile
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from arduincam.ffmpeg import FFmpegTools
from arduincam.metadata import read_metadata
from arduincam.validator import VideoInfo, input_options, validate_video


@dataclass(frozen=True)
class ConversionResult:
    output: Path
    info: VideoInfo
    warnings: tuple[str, ...]


def convert_video(
    source: Path, destination: Path, tools: FFmpegTools, fps: float | None = None
) -> ConversionResult:
    """Remux to AVI or MKV, validate both streams and publish without overwriting."""
    source, destination = source.resolve(), destination.absolute()
    if destination.suffix.lower() not in (".avi", ".mkv"):
        raise ValueError("Only AVI and MKV are supported")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    metadata = read_metadata(source)
    rate = metadata.fps if fps is None else fps
    if not math.isfinite(rate) or rate <= 0:
        raise ValueError("FPS must be finite and positive")
    warnings = list(metadata.warnings)
    if fps is not None and fps != metadata.fps:
        warnings.append("Explicit FPS differs from metadata or fallback")
    original = validate_video(source, tools, rate)
    if original.codec != "mjpeg":
        raise ValueError("Input is not MJPEG")
    if "frames_written" in metadata.summary:
        try:
            expected = int(metadata.summary["frames_written"])
        except ValueError:
            warnings.append("Invalid frames_written metadata")
        else:
            if expected != original.frames:
                warnings.append("Decoded frame count differs from frames_written")
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        temporary = Path(directory) / destination.name
        subprocess.run(
            [str(tools.ffmpeg), "-nostdin", "-v", "error", "-xerror",
             *input_options(rate), "-i", str(source), "-map", "0:v:0",
             "-c:v", "copy", "-n", str(temporary)],
            check=True, capture_output=True,
        )
        info = validate_video(temporary, tools)
        if (info.frames, info.width, info.height, info.codec) != (
            original.frames, original.width, original.height, original.codec
        ):
            raise ValueError("Output stream differs from input")
        if abs(float(info.fps - Fraction(str(rate)))) > 0.001:
            raise ValueError("Output FPS differs from requested rate")
        # Hard link publishes atomically and fails if the destination exists.
        # On unsupported filesystems fail safely rather than overwrite.
        os.link(temporary, destination)
    return ConversionResult(destination, info, tuple(warnings))

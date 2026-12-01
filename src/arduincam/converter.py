"""Validated, non-destructive MJPEG remuxing."""

import math
import os
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from threading import Event

from arduincam.ffmpeg import FFmpegTools
from arduincam.metadata import read_metadata
from arduincam.process import check_cancelled, run_process
from arduincam.validator import VideoInfo, input_options, validate_video


@dataclass(frozen=True)
class ConversionResult:
    output: Path
    info: VideoInfo
    warnings: tuple[str, ...]


def convert_video(
    source: Path, destination: Path, tools: FFmpegTools, fps: float | None = None,
    *, cancel: Event | None = None, progress: Callable[[str], None] | None = None,
    crf: int = 18,
) -> ConversionResult:
    """Convert and validate both streams before publishing without overwriting."""
    check_cancelled(cancel)

    def stage(name: str) -> None:
        check_cancelled(cancel)
        if progress is not None:
            progress(name)
    source, destination = source.resolve(), destination.absolute()
    mp4 = destination.suffix.lower() == ".mp4"
    if destination.suffix.lower() not in (".avi", ".mkv", ".mp4"):
        raise ValueError("Only AVI, MKV and MP4 are supported")
    if not 0 <= crf <= 51:
        raise ValueError("CRF must be between 0 and 51")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    metadata = read_metadata(source)
    rate = metadata.fps if fps is None else fps
    if not math.isfinite(rate) or rate <= 0:
        raise ValueError("FPS must be finite and positive")
    warnings = list(metadata.warnings)
    if fps is not None and fps != metadata.fps:
        warnings.append("Explicit FPS differs from metadata or fallback")
    stage("validate_source")
    original = validate_video(source, tools, rate, cancel=cancel)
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
    codec_options = ["-c:v", "copy"]
    expected_codec = "mjpeg"
    if mp4:
        warnings.append("MP4/H.264 introduces lossy compression")
        codec_options = [
            "-c:v", "libx264", "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
        ]
        expected_codec = "h264"
    stage("convert")
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        temporary = Path(directory) / destination.name
        run_process(
            [str(tools.ffmpeg), "-nostdin", "-v", "error", "-xerror",
             *input_options(rate), "-i", str(source), "-map", "0:v:0",
             *codec_options, "-n", str(temporary)],
            cancel=cancel,
        )
        stage("validate_output")
        info = validate_video(temporary, tools, cancel=cancel)
        if (info.frames, info.width, info.height, info.codec) != (
            original.frames, original.width, original.height, expected_codec
        ):
            raise ValueError("Output stream differs from input")
        if abs(float(info.fps - Fraction(str(rate)))) > 0.001:
            raise ValueError("Output FPS differs from requested rate")
        # Hard link publishes atomically and fails if the destination exists.
        # On unsupported filesystems fail safely rather than overwrite.
        stage("publish")
        check_cancelled(cancel)
        os.link(temporary, destination)
    return ConversionResult(destination, info, tuple(warnings))

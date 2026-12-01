"""Strict decoding and stream inspection using FFmpeg."""

import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from threading import Event

from arduincam.ffmpeg import FFmpegTools
from arduincam.process import run_process


@dataclass(frozen=True)
class VideoInfo:
    frames: int
    fps: Fraction
    width: int
    height: int
    codec: str


def input_options(raw_fps: float | None) -> list[str]:
    """Explicitly describe elementary MJPEG inputs."""
    return [] if raw_fps is None else ["-f", "mjpeg", "-framerate", str(raw_fps)]


def validate_video(
    path: Path, tools: FFmpegTools, raw_fps: float | None = None,
    *, cancel: Event | None = None,
) -> VideoInfo:
    """Decode every frame and inspect the video stream; raise on failure."""
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("Video is missing or empty")
    options = input_options(raw_fps)
    run_process(
        [str(tools.ffmpeg), "-nostdin", "-v", "error", "-xerror",
         "-err_detect", "explode", *options, "-i", str(path.resolve()),
         "-map", "0:v:0", "-f", "null", "-"],
        cancel=cancel,
    )
    result = run_process(
        [str(tools.ffprobe), "-v", "error", *options, "-select_streams", "v:0",
         "-count_frames", "-show_streams", "-of", "json", str(path.resolve())],
        cancel=cancel,
    )
    if result.stderr.strip():
        raise ValueError(result.stderr.decode(errors="replace").strip())
    stream = json.loads(result.stdout)["streams"][0]
    info = VideoInfo(
        int(stream["nb_read_frames"]), Fraction(stream["avg_frame_rate"]),
        int(stream["width"]), int(stream["height"]), str(stream["codec_name"]),
    )
    if info.frames <= 0 or info.fps <= 0:
        raise ValueError("Invalid frame count or rate")
    return info

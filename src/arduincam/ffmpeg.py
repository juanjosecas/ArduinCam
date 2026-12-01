"""Locate and verify the external multimedia tools."""

import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class FFmpegTools:
    ffmpeg: Path
    ffprobe: Path


def locate_tools(configured_dir: Path | None = None) -> FFmpegTools:
    """Find a working pair in bundled bin, configured directory or PATH."""
    root = Path(sys.executable).parent if getattr(sys, "frozen", False) else None
    directories = [root / "bin" if root else None, configured_dir]
    suffix = ".exe" if sys.platform == "win32" else ""
    for directory in directories:
        if directory is not None:
            pair = FFmpegTools(
                directory / f"ffmpeg{suffix}", directory / f"ffprobe{suffix}"
            )
            if pair.ffmpeg.is_file() and pair.ffprobe.is_file():
                return verify_tools(pair)
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if ffmpeg and ffprobe:
        return verify_tools(FFmpegTools(Path(ffmpeg), Path(ffprobe)))
    raise FileNotFoundError("FFmpeg and FFprobe were not found")


def verify_tools(tools: FFmpegTools) -> FFmpegTools:
    """Verify both executables with a bounded version query."""
    resolved = FFmpegTools(tools.ffmpeg.resolve(), tools.ffprobe.resolve())
    for executable in (resolved.ffmpeg, resolved.ffprobe):
        subprocess.run(
            [str(executable), "-version"],
            check=True,
            capture_output=True,
            timeout=10,
        )
    return resolved

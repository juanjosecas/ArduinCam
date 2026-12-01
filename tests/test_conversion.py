import hashlib
import shutil
import subprocess
from pathlib import Path

import pytest

from arduincam.converter import convert_video
from arduincam.ffmpeg import FFmpegTools, locate_tools


@pytest.fixture
def tools() -> FFmpegTools:
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        pytest.skip("FFmpeg tools unavailable")
    return locate_tools()


@pytest.fixture
def recording(tmp_path: Path, tools: FFmpegTools) -> Path:
    source = tmp_path / "grabación de prueba.mjpeg"
    subprocess.run(
        [str(tools.ffmpeg), "-v", "error", "-f", "lavfi", "-i",
         "color=gray:s=320x240:r=15", "-frames:v", "15", "-threads", "1",
         "-c:v", "mjpeg", "-f", "mjpeg", str(source)],
        check=True, capture_output=True,
    )
    return source


@pytest.mark.parametrize("suffix", [".avi", ".mkv"])
def test_remux(recording: Path, tools: FFmpegTools, suffix: str) -> None:
    before = hashlib.sha256(recording.read_bytes()).digest()
    destination = recording.with_suffix(suffix)
    result = convert_video(recording, destination, tools)
    assert result.info.frames == 15
    assert result.info.fps == 15
    assert result.info.codec == "mjpeg"
    assert hashlib.sha256(recording.read_bytes()).digest() == before
    extracted = subprocess.run(
        [str(tools.ffmpeg), "-v", "error", "-i", str(destination),
         "-map", "0:v:0", "-c:v", "copy", "-f", "mjpeg", "-"],
        check=True, capture_output=True,
    ).stdout
    assert extracted == recording.read_bytes()
    with pytest.raises(FileExistsError):
        convert_video(recording, destination, tools)


def test_empty(tmp_path: Path, tools: FFmpegTools) -> None:
    source = tmp_path / "empty.mjpeg"
    source.touch()
    destination = source.with_suffix(".avi")
    with pytest.raises(ValueError):
        convert_video(source, destination, tools)
    assert not destination.exists()


def test_mp4(recording: Path, tools: FFmpegTools) -> None:
    result = convert_video(recording, recording.with_suffix(".mp4"), tools)
    assert result.info.frames == 15
    assert result.info.codec == "h264"
    assert any("lossy" in warning for warning in result.warnings)

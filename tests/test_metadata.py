from pathlib import Path

import pytest

from arduincam.metadata import read_metadata


def test_nominal_rate_and_missing_frames(tmp_path: Path) -> None:
    video = tmp_path / "recording_0001.mjpeg"
    video.write_bytes(b"abc")
    video.with_name("recording_0001_summary.txt").write_text(
        "fps_target=15\nfps_effective=14.5\nframes_missing=2\nfile_size=3\n",
        encoding="utf-8",
    )
    result = read_metadata(video)
    assert result.fps == 15
    assert result.fps_source == "fps_target"
    assert any("frames_missing" in warning for warning in result.warnings)
    assert video.read_bytes() == b"abc"


def test_missing_summary(tmp_path: Path) -> None:
    result = read_metadata(tmp_path / "test.mjpeg", 12)
    assert result.fps == 12
    assert result.fps_source == "fallback"
    assert result.warnings


@pytest.mark.parametrize("value", ["nan", "inf", "-1", "0", "invalid"])
def test_invalid_nominal_rate(tmp_path: Path, value: str) -> None:
    video = tmp_path / "test.mjpeg"
    video.with_name("test_summary.txt").write_text(f"fps_target={value}")
    assert read_metadata(video).fps_source == "fallback"

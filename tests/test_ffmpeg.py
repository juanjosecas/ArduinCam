import shutil
from pathlib import Path

import pytest

from arduincam.ffmpeg import locate_tools


def test_system_tools() -> None:
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        pytest.skip("External multimedia tools unavailable")
    tools = locate_tools()
    assert tools.ffmpeg.is_absolute()
    assert tools.ffprobe.is_absolute()


def test_missing_tools(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr("arduincam.ffmpeg.shutil.which", lambda _: None)
    with pytest.raises(FileNotFoundError):
        locate_tools(tmp_path)

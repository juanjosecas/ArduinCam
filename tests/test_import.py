import importlib

import pytest

import arduincam
from arduincam.main import main

MODULES = [
    "gui", "converter", "validator", "metadata", "models", "ffmpeg", "diagnostics", "config",
]


@pytest.mark.parametrize("name", MODULES)
def test_modules_importable(name: str) -> None:
    importlib.import_module(f"arduincam.{name}")


def test_version_and_main(capsys: pytest.CaptureFixture[str]) -> None:
    assert arduincam.__version__
    assert main(["--version"]) == 0
    assert arduincam.__version__ in capsys.readouterr().out

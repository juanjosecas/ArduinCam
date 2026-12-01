import sys
from threading import Event, Timer

import pytest

from arduincam.process import ConversionCancelled, run_process


def test_cancel_running_process() -> None:
    cancel = Event()
    timer = Timer(0.5, cancel.set)
    timer.start()
    try:
        with pytest.raises(ConversionCancelled):
            run_process([sys.executable, "-c", "import time; time.sleep(30)"], cancel=cancel)
    finally:
        timer.cancel()
        timer.join()

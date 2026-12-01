"""Cancellable subprocess execution without shell or pipe deadlocks."""

import subprocess
from threading import Event


class ConversionCancelled(Exception):
    """Raised when the caller requests cancellation."""


def check_cancelled(cancel: Event | None) -> None:
    """Raise if cancellation has been requested."""
    if cancel is not None and cancel.is_set():
        raise ConversionCancelled("Operation cancelled")


def run_process(
    args: list[str], *, cancel: Event | None = None
) -> subprocess.CompletedProcess[bytes]:
    """Collect process output while polling cancellation."""
    check_cancelled(cancel)
    with subprocess.Popen(
        args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    ) as process:
        try:
            while True:
                check_cancelled(cancel)
                try:
                    stdout, stderr = process.communicate(timeout=0.2)
                    break
                except subprocess.TimeoutExpired:
                    continue
        except BaseException:
            process.kill()
            process.communicate()
            raise
        check_cancelled(cancel)
        result = subprocess.CompletedProcess(args, process.returncode, stdout, stderr)
        result.check_returncode()
        return result

"""Optional command hook run when a task is completed."""

import shlex
import subprocess


def run_hook(command: str) -> str:
    """Run a command without invoking a shell and return its standard output."""
    return subprocess.check_output(shlex.split(command)).decode()

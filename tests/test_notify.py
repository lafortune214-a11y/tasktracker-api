"""Tests of the completion hook."""

from app.notify import run_hook


def test_run_hook_returns_output():
    assert run_hook("echo done").strip() == "done"


def test_shell_metacharacters_are_literal():
    assert run_hook("echo one; echo two").strip() == "one; echo two"


def test_quoted_argument_remains_one_argument():
    assert run_hook('echo "two words"').strip() == "two words"

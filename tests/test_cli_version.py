"""Version CLI tests for iterun."""

import subprocess
import sys
from pathlib import Path

import pytest

from cli import main as cli_main


def _expected_version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


@pytest.mark.parametrize("flag", ["--version", "-V"])
def test_cli_version_flags(flag: str, capsys) -> None:
    expected = f"iterun {_expected_version()}\n"
    with pytest.raises(SystemExit) as exc:
        cli_main.main([flag])
    assert exc.value.code == 0
    assert capsys.readouterr().out == expected


def test_cli_version_subprocess() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "-B", "-m", "cli.main", "--version"],
        cwd=repo_root,
        env={"PATH": "", "PYTHONPATH": str(repo_root)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == f"iterun {_expected_version()}"

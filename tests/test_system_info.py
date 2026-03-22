"""Tests for task 2: system information collector."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.system_info import ALL_KEYS
from src.system_info import collect_system_info
from src.system_info import main
from src.system_info import output_system_info


FAKE_UNAME = SimpleNamespace(
    sysname="TestOS",
    release="1.2.3-test",
    machine="x86_64-test",
)

FAKE_FULL = {
    "os": "TestOS",
    "version": "1.2.3-test",
    "processor": "x86_64-test",
    "kernels": 8,
}


def prepare_fake_system(monkeypatch) -> None:
    """Patch os.uname and os.cpu_count with predictable test values."""
    monkeypatch.setattr(os, "uname", lambda: FAKE_UNAME)
    monkeypatch.setattr(os, "cpu_count", lambda: 8)


# ── collect_system_info ────────────────────────────────────────────────────

def test_full_info_when_no_flags(monkeypatch) -> None:
    """No flags → all four fields returned."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py"])

    data, file_name = collect_system_info(sys.argv[1:])

    assert data == FAKE_FULL
    assert file_name is None


def test_only_os_flag(monkeypatch) -> None:
    """Only -o flag → only 'os' key in result."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "-o"])

    data, _ = collect_system_info(sys.argv[1:])

    assert data == {"os": "TestOS"}


def test_only_version_flag(monkeypatch) -> None:
    """Only --version flag → only 'version' key."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "--version"])

    data, _ = collect_system_info(sys.argv[1:])

    assert data == {"version": "1.2.3-test"}


def test_only_processor_flag(monkeypatch) -> None:
    """Only -p flag → only 'processor' key."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "-p"])

    data, _ = collect_system_info(sys.argv[1:])

    assert data == {"processor": "x86_64-test"}


def test_only_kernels_flag(monkeypatch) -> None:
    """Only -k flag → only 'kernels' key."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "-k"])

    data, _ = collect_system_info(sys.argv[1:])

    assert data == {"kernels": 8}


def test_two_flags_combined(monkeypatch) -> None:
    """-o -p → only os and processor keys."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "-o", "-p"])

    data, _ = collect_system_info(sys.argv[1:])

    assert data == {"os": "TestOS", "processor": "x86_64-test"}


def test_file_option_returned(monkeypatch) -> None:
    """-f option value is returned as second element of tuple."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py", "-f", "/tmp/out.txt"])

    _, file_name = collect_system_info(sys.argv[1:])

    assert file_name == "/tmp/out.txt"


def test_long_file_option(monkeypatch) -> None:
    """--file option works as well as -f."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(
        sys, "argv", ["task2.py", "--file", "/tmp/out2.txt"]
    )

    _, file_name = collect_system_info(sys.argv[1:])

    assert file_name == "/tmp/out2.txt"


def test_result_keys_match_long_option_names(monkeypatch) -> None:
    """Keys in result dict equal the long option names."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py"])

    data, _ = collect_system_info(sys.argv[1:])

    assert set(data.keys()) == set(ALL_KEYS)


# ── output_system_info ─────────────────────────────────────────────────────

def test_output_prints_to_stdout(capsys) -> None:
    """output_system_info without file_name prints to stdout."""
    data = {"os": "TestOS", "kernels": 8}

    output_system_info(data)

    captured = capsys.readouterr()
    assert captured.out.strip() == "{'os': 'TestOS', 'kernels': 8}"


def test_output_writes_to_file(tmp_path: Path) -> None:
    """output_system_info with file_name writes to that file."""
    data = {"version": "1.2.3-test"}
    target = tmp_path / "result.txt"

    output_system_info(data, str(target))

    assert target.read_text(encoding="utf-8") == "{'version': '1.2.3-test'}"


def test_output_uses_custom_stdout(capsys) -> None:
    """output_system_info respects custom stdout stream."""
    import io

    data = {"kernels": 4}
    stream = io.StringIO()

    output_system_info(data, stdout=stream)

    assert stream.getvalue().strip() == "{'kernels': 4}"


# ── main ───────────────────────────────────────────────────────────────────

def test_main_full_info_to_stdout(monkeypatch, capsys) -> None:
    """main() with no flags prints full info to stdout."""
    prepare_fake_system(monkeypatch)
    monkeypatch.setattr(sys, "argv", ["task2.py"])

    result = main()

    assert result == FAKE_FULL
    captured = capsys.readouterr()
    assert captured.out.strip() != ""


def test_main_writes_full_info_to_file(monkeypatch, tmp_path: Path) -> None:
    """main() with -f writes full info to file."""
    prepare_fake_system(monkeypatch)
    target = tmp_path / "system_info.txt"
    monkeypatch.setattr(sys, "argv", ["task2.py", "-f", str(target)])

    result = main()

    assert result == FAKE_FULL
    content = target.read_text(encoding="utf-8")
    assert "'os': 'TestOS'" in content
    assert "'kernels': 8" in content

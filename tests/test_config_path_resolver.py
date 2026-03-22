"""Tests for task 1: config path resolver."""

from __future__ import annotations

import sys

import pytest

from src.config_path_resolver import DEFAULT_CONFIG_PATH
from src.config_path_resolver import main
from src.config_path_resolver import resolve_config_path


def test_cli_short_option_has_highest_priority(monkeypatch) -> None:
    """CLI -c option overrides env variable and default."""
    monkeypatch.setenv("CONFIG_PATH", "/env/config.yaml")
    monkeypatch.setattr(sys, "argv", ["task1.py", "-c", "/cli/config.yaml"])

    result = resolve_config_path(sys.argv[1:])

    assert result == "/cli/config.yaml"


def test_cli_long_option_has_highest_priority(monkeypatch) -> None:
    """CLI --config option overrides env variable and default."""
    monkeypatch.setenv("CONFIG_PATH", "/env/config.yaml")
    monkeypatch.setattr(
        sys, "argv", ["task1.py", "--config", "/long/config.yaml"]
    )

    result = resolve_config_path(sys.argv[1:])

    assert result == "/long/config.yaml"


def test_env_variable_used_when_no_cli_option(monkeypatch) -> None:
    """CONFIG_PATH env variable is used when no CLI option provided."""
    monkeypatch.setenv("CONFIG_PATH", "/env/config.yaml")
    monkeypatch.setattr(sys, "argv", ["task1.py"])

    result = resolve_config_path(sys.argv[1:])

    assert result == "/env/config.yaml"


def test_default_used_when_no_option_and_no_env(monkeypatch) -> None:
    """Default path is used when neither CLI option nor env variable set."""
    monkeypatch.delenv("CONFIG_PATH", raising=False)
    monkeypatch.setattr(sys, "argv", ["task1.py"])

    result = resolve_config_path(sys.argv[1:])

    assert result == DEFAULT_CONFIG_PATH
    assert result == "~/.config.yaml"


def test_explicit_environ_mapping_overrides_os_environ(monkeypatch) -> None:
    """Passing explicit environ dict is respected over os.environ."""
    monkeypatch.delenv("CONFIG_PATH", raising=False)

    result = resolve_config_path([], environ={"CONFIG_PATH": "/dict/cfg.yaml"})

    assert result == "/dict/cfg.yaml"


def test_cli_overrides_explicit_environ_mapping() -> None:
    """CLI option wins even when explicit environ dict has CONFIG_PATH."""
    result = resolve_config_path(
        ["-c", "/cli/cfg.yaml"],
        environ={"CONFIG_PATH": "/dict/cfg.yaml"},
    )

    assert result == "/cli/cfg.yaml"


def test_main_prints_and_returns_resolved_path(monkeypatch, capsys) -> None:
    """main() prints the path and returns it."""
    monkeypatch.setenv("CONFIG_PATH", "/env/output.yaml")
    monkeypatch.setattr(sys, "argv", ["task1.py"])

    returned = main()

    captured = capsys.readouterr()
    assert returned == "/env/output.yaml"
    assert captured.out.strip() == "/env/output.yaml"


def test_main_uses_cli_arg(monkeypatch, capsys) -> None:
    """main() uses -c argument from sys.argv."""
    monkeypatch.delenv("CONFIG_PATH", raising=False)
    monkeypatch.setattr(sys, "argv", ["task1.py", "-c", "/direct/path.yaml"])

    returned = main()

    assert returned == "/direct/path.yaml"
    captured = capsys.readouterr()
    assert captured.out.strip() == "/direct/path.yaml"

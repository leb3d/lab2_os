"""Task 1: resolve the configuration file path."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Mapping, Sequence

DEFAULT_CONFIG_PATH = "~/.config.yaml"
ENV_VAR_NAME = "CONFIG_PATH"


def build_parser() -> argparse.ArgumentParser:
    """Create an argument parser for task 1."""
    parser = argparse.ArgumentParser(
        description="Resolve configuration file path.",
    )
    parser.add_argument(
        "-c",
        "--config",
        dest="config",
        help="Path to the configuration file.",
    )
    return parser


def resolve_config_path(
    argv: Sequence[str] | None = None,
    environ: Mapping[str, str] | None = None,
) -> str:
    """Resolve config path using CLI option, environment, then default."""
    parser = build_parser()
    args = parser.parse_args(argv)
    env = os.environ if environ is None else environ

    if args.config:
        return args.config

    if ENV_VAR_NAME in env:
        return env[ENV_VAR_NAME]

    return DEFAULT_CONFIG_PATH


def main() -> str:
    """Print the resolved config path and return it."""
    result = resolve_config_path(sys.argv[1:])
    print(result)
    return result


if __name__ == "__main__":
    main()

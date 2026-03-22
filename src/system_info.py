"""Task 2: collect selected system information."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Mapping, Sequence
from typing import Any, TextIO

ALL_KEYS = ("os", "version", "processor", "kernels")


def build_parser() -> argparse.ArgumentParser:
    """Create an argument parser for task 2."""
    parser = argparse.ArgumentParser(
        description="Collect system information.",
    )
    parser.add_argument("-o", "--os", action="store_true", dest="os")
    parser.add_argument(
        "-v", "--version", action="store_true", dest="version"
    )
    parser.add_argument(
        "-p",
        "--processor",
        action="store_true",
        dest="processor",
    )
    parser.add_argument(
        "-k", "--kernels", action="store_true", dest="kernels"
    )
    parser.add_argument(
        "-f",
        "--file",
        dest="file_name",
        help="Write result to file.",
    )
    return parser


def _full_system_info() -> dict[str, Any]:
    """Gather all available system information."""
    uname_info = os.uname()
    return {
        "os": uname_info.sysname,
        "version": uname_info.release,
        "processor": uname_info.machine,
        "kernels": os.cpu_count(),
    }


def collect_system_info(
    argv: Sequence[str] | None = None,
) -> tuple[dict[str, Any], str | None]:
    """Return system info dictionary and optional output file name."""
    parser = build_parser()
    args = parser.parse_args(argv)

    info = _full_system_info()
    selected_keys = [key for key in ALL_KEYS if getattr(args, key)]
    if not selected_keys:
        selected_keys = list(ALL_KEYS)

    result = {key: info[key] for key in selected_keys}
    return result, args.file_name


def output_system_info(
    data: Mapping[str, Any],
    file_name: str | None = None,
    stdout: TextIO | None = None,
) -> None:
    """Write system info to file or print to stdout."""
    rendered = str(dict(data))
    if file_name:
        with open(file_name, "w", encoding="utf-8") as fh:
            fh.write(rendered)
        return

    stream = sys.stdout if stdout is None else stdout
    print(rendered, file=stream)


def main() -> dict[str, Any]:
    """Run task 2 CLI entry point."""
    data, file_name = collect_system_info(sys.argv[1:])
    output_system_info(data, file_name)
    return data


if __name__ == "__main__":
    main()

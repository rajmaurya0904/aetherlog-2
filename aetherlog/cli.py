"""Command-line interface for aetherlog."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the aetherlog CLI."""
    parser = argparse.ArgumentParser(
        prog="aetherlog",
        description="Query, search, and summarize local Docker container logs.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for the aetherlog CLI."""
    parser = build_parser()
    parser.parse_args(argv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
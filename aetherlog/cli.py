"""Command-line interface for aetherlog.

Examples:
    Query error logs for container myapp:
        $ aetherlog query --container myapp --severity error

    Search logs for keyword timeout:
        $ aetherlog search --keyword timeout

    Show last 5 log lines:
        $ aetherlog tail --lines 5
"""

import argparse

from aetherlog.filter import filter_by_severity
from aetherlog.service_filter import filter_by_service

# Sample container logs for demonstration.
_SAMPLE_LOGS = [
    "2024-01-01 error: myapp failed to start",
    "2024-01-01 info: myapp started successfully",
    "2024-01-01 warning: myapp low memory",
    "2024-01-01 error: myapp connection timeout",
    "2024-01-01 info: myapp request handled",
    "2024-01-01 debug: myapp tracing request",
    "2024-01-01 error: otherapp crash",
    "2024-01-01 info: otherapp health check",
]


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the aetherlog CLI."""
    parser = argparse.ArgumentParser(
        prog="aetherlog",
        description="Query, search, and summarize local Docker container logs.",
    )
    subparsers = parser.add_subparsers(dest="command")

    query_parser = subparsers.add_parser(
        "query",
        help="Filter logs by container and severity level.",
    )
    query_parser.add_argument(
        "--container",
        required=False,
        help="Name of the container to filter logs for.",
    )
    query_parser.add_argument(
        "--severity",
        required=False,
        help="Severity level to filter (error, warning, info, debug).",
    )
    query_parser.add_argument(
        "--service",
        required=False,
        help="Name of the service to filter logs for.",
    )

    search_parser = subparsers.add_parser(
        "search",
        help="Print log lines containing a keyword.",
    )
    search_parser.add_argument(
        "--container",
        required=False,
        help="Name of the container to filter logs for.",
    )
    search_parser.add_argument(
        "--service",
        required=False,
        help="Name of the service to filter logs for.",
    )
    search_parser.add_argument(
        "--keyword",
        required=True,
        help="Keyword to search for in log lines.",
    )

    tail_parser = subparsers.add_parser(
        "tail",
        help="Print the last N log lines (default 10).",
    )
    tail_parser.add_argument(
        "--lines",
        type=int,
        default=10,
        help="Number of recent lines to show.",
    )
    tail_parser.add_argument(
        "--container",
        required=False,
        help="Name of the container to filter logs for.",
    )
    tail_parser.add_argument(
        "--service",
        required=False,
        help="Name of the service to filter logs for.",
    )
    tail_parser.add_argument(
        "--severity",
        required=False,
        help="Severity level to filter (error, warning, info, debug).",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for the aetherlog CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "query":
        try:
            logs = _SAMPLE_LOGS
            if args.severity:
                logs = filter_by_severity(logs, args.severity)
            if args.container:
                logs = [line for line in logs if args.container in line]
            if args.service:
                logs = filter_by_service(logs, args.service)
            for line in logs:
                print(line)
        except ValueError as exc:
            print(f"Error: {exc}")
            return 1
    elif args.command == "search":
        try:
            logs = _SAMPLE_LOGS
            if args.container:
                logs = [line for line in logs if args.container in line]
            if args.service:
                logs = filter_by_service(logs, args.service)
            if args.keyword:
                logs = [line for line in logs if args.keyword in line]
            for line in logs:
                print(line)
        except ValueError as exc:
            print(f"Error: {exc}")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
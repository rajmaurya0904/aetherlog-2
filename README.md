# Aetherlog

**An MCP server that enables LLM agents to query, search, and summarize local Docker container logs in real time with filtering by severity and service.**

Docker containers emit high-volume logs to stdout/stderr, but finding relevant entries across multiple containers is painful. You're left grepping through timestamps, hunting for error patterns, and manually correlating events — a slow, error-prone process especially when debugging production incidents.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
# Show the help text
$ aetherlog --help
usage: aetherlog [-h] {query,search,tail} ...

Query, search, and summarize local Docker container logs.

positional arguments:
  {query,search,tail}
    query              Filter logs by container and severity level.
    search             Print log lines containing a keyword.
    tail               Print the last N log lines (default 10).

options:
  -h, --help           show this help message and exit
```

```bash
# List all error-level log entries
$ aetherlog query --severity error
2024-01-01 error: myapp failed to start
2024-01-01 error: myapp connection timeout
2024-01-01 error: otherapp crash
```

```bash
# Find lines containing a keyword
$ aetherlog search --keyword crash
2024-01-01 error: otherapp crash
```

```bash
# Show the last five log entries
$ aetherlog tail --lines 5
2024-01-01 info: myapp request handled
2024-01-01 debug: myapp tracing request
2024-01-01 error: otherapp crash
2024-01-01 info: otherapp health check
```

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).

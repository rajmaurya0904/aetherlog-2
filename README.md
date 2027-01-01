# Aetherlog

[![CI](https://img.shields.io/github/actions/status/aetherlog-2/main)](https://github.com/aetherlog-2/aetherlog-2/actions/workflows/ci.yml)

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

- **Docker log fetch**: Logs are streamed from local Docker container stdout/stderr via the MCP server interface.
- **Filter**: `filter_by_severity` and `filter_by_service` narrow entries by severity level (error/warning/info/debug) and service name.
- **Summarize**: `summarize` joins the filtered lines into a single string, truncating with `... [truncated]` if the output exceeds the line limit.
- **MCP response**: The processed, concise log text is returned to the LLM agent via the Model Context Protocol server.

## Limitations

- No remote API authentication; only local Docker containers are supported.
- Single-host only; it cannot query logs from multiple hosts or orchestrators.
- No persistent storage; logs are streamed live and not archived.
- No support for structured log formats (e.g., JSON); only plain‑text logs are parsed.
- No filtering by timestamp range; only severity, service, and keyword filters are available.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## Contributing

```bash
pip install -e ".[test]"
pre-commit install
```

Run the test suite with `pytest -q`.

## License

MIT -- see [LICENSE](LICENSE).

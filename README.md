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

<!-- The 2-4 commands people actually need, one line each. -->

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

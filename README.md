# DevMind AI

A lightweight, dependency-free command-line assistant that scans Python projects for common maintenance issues. DevMind AI is an early-stage static checker: it highlights things worth reviewing, but it does not replace tests, code review, or a security audit.

## Features

- Finds `TODO`, `FIXME` and `XXX` comments.
- Reports lines longer than a configurable limit.
- Flags calls to `eval()` and `exec()` for manual review.
- Flags bare `except:` handlers.
- Reports Python syntax errors.
- Skips common virtual-environment, cache, build and dependency directories.
- Runs without third-party runtime dependencies.

## Requirements

Python 3.10 or newer.

## Install

From the repository root:

```bash
python -m pip install -e .
```

## Usage

Scan the current project:

```bash
devmind scan .
```

Scan a single Python file:

```bash
devmind scan src/example.py
```

Set a different maximum line length:

```bash
devmind scan . --max-line-length 120
```

Show help and version:

```bash
devmind --help
devmind --version
```

The command exits with code `0` when no findings are reported, `1` when findings exist, and `2` for invalid input or scan errors.

## Development

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the unit tests and checks the CLI on pushes and pull requests.

## Project status

**Version:** 0.1.0 (early MVP)

The current version uses deterministic static checks. AI-powered explanations and broader language support are future possibilities, not features of this release.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security concerns privately; see [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).

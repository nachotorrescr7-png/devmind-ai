# Contributing

Thanks for helping improve DevMind AI.

## Development setup

1. Fork the repository and clone your fork.
2. Create and activate a virtual environment.
3. Install the project in editable mode:

   ```bash
   python -m pip install -e .
   ```

## Run tests

The test suite uses Python's standard library:

```bash
python -m unittest discover -s tests -v
```

## Contribution guidelines

- Keep the core package dependency-free where practical.
- Add or update tests for behavior changes.
- Explain the reason for a change in the pull request.
- Do not include secrets, credentials, or private source code in examples.
- Report security concerns privately to the repository maintainer rather than opening a public issue with exploit details.

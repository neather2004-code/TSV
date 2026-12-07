# TSV

A small Python utility for inspecting tab-separated values (TSV) files.

## Requirements

- Python 3.10 or newer
- No third-party dependencies

## Usage

```bash
python tsv_inspector.py path/to/file.tsv
```

The utility reports the number of data rows and columns, and checks whether every row has the same number of columns as the header.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Continuous integration

GitHub Actions runs the test suite and checks Python syntax on pushes and pull requests to `main`.
<!-- updated via Termux -->

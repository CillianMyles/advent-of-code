# Advent of Code

## Python

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from the repo root.

```sh
make setup
make days
make run
make test
```

All Python years share the root `.venv`. `make run` and `make test` default to the latest Python year and its latest numbered day. Select a different day with `make test YEAR=2025 DAY=3` (or `DAY=03`). Pass pytest options with `make test ARGS="-k sample -x"`.

Use `make format` to apply Ruff formatting and `make lint` to check all Python years. Set `YEAR=2025` to check one year, or add `DAY=3` to check one day. Run `make format ARGS=--check` to check formatting without editing files.

Use `make test-year YEAR=2025` for one year and `make test-all` for every Python year. These commands start a separate pytest process in each day's directory so that modules named `main` and relative input paths resolve correctly.

For an interactive shell, run `source .venv/bin/activate` from the repo root. When changing development dependencies in `pyproject.toml`, run `uv lock` and commit the updated `uv.lock` with it.

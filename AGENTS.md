# Test

This is a Hunter Studio quantitative trading strategy project managed with `uv`.

## Project Layout

- `strategy.py`: Strategy logic (`class Strategy(hunter.Strategy)`). Keep this file focused on strategy code; Hunter Studio loads `Strategy` directly from here.
- `main.py`: Standalone backtest runner (`uv run main.py`). Writes results to `storage/backtest.sqlite` under strategy name `"local"`, shared with Hunter Studio's charts and history view.
- `pyproject.toml` / `.python-version` / `uv.lock`: Python 3.15 environment and dependencies (`hunter-quant`).
- `storage/`: Local backtest SQLite database (gitignored).

## Workflow

1. Inspect the real `hunter` Python API from the installed type stubs before writing or modifying strategy code:
   ```sh
   find .venv -name "hunter.pyi" -maxdepth 5
   ```
   Do not guess method names or signatures — verify them in `hunter.pyi`.
2. Edit `strategy.py` (or add helper modules imported by `strategy.py`).
3. Run a local backtest and inspect the performance report:
   ```sh
   uv run main.py
   ```
4. Iterate on logic and parameters. Hunter Studio automatically reloads saved edits and refreshes charts from `storage/backtest.sqlite`.

## Conventions

- Keep `class Strategy(hunter.Strategy)` in `strategy.py`.
- Use `hunter.Input.*` descriptors for tunable parameters so they appear in Hunter Studio.
- Follow the `[tool.ruff]` settings in `pyproject.toml` (`line-length = 100`).

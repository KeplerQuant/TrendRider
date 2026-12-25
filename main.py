"""Run the local strategy backtest outside Hunter Studio."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

import hunter

from strategy import Strategy


class LocalStrategy(Strategy):
    name = "local"


def _parse_time_ms(value: Any) -> int | None:
    if not isinstance(value, str) or not value.strip():
        return None
    dt = datetime.fromisoformat(value.strip())
    if dt.tzinfo is None:
        dt = dt.astimezone()
    return int(dt.timestamp() * 1000)


def _load_backtest_options(path: Path) -> tuple[hunter.SimulatorConfig, int | None, int | None]:
    if not path.is_file():
        return hunter.SimulatorConfig(), None, None
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return hunter.SimulatorConfig(), None, None

    kwargs: dict[str, Any] = {}
    for key in ("maker_fee", "taker_fee", "equity", "available_balance"):
        value = raw.get(key)
        if value is not None and str(value).strip():
            kwargs[key] = str(value).strip()
    for key in ("entry_latency_ms", "response_latency_ms"):
        value = raw.get(key)
        if value is not None and str(value).strip():
            kwargs[key] = int(str(value).strip())

    return (
        hunter.SimulatorConfig(**kwargs),
        _parse_time_ms(raw.get("replay_from")),
        _parse_time_ms(raw.get("replay_until")),
    )


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    simulator_config, replay_from_ms, replay_until_ms = _load_backtest_options(
        root / "storage" / "backtest.json"
    )
    hunter.run(
        LocalStrategy,
        mode="backtest",
        data_dir=root.parents[1] / "data",
        storage=hunter.StorageConfig(str(root / "storage")),
        simulator_config=simulator_config,
        replay_from_ms=replay_from_ms,
        replay_until_ms=replay_until_ms,
    )

"""Run the local strategy backtest outside Hunter Studio."""

from pathlib import Path

import hunter

from strategy import Strategy


class LocalStrategy(Strategy):
    name = "local"


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    hunter.run(
        LocalStrategy,
        mode="backtest",
        data_dir=root.parents[1] / "data",
        storage=hunter.StorageConfig(str(root / "storage")),
    )

"""Example local backtest. Edit the Strategy class and run again."""

import hunter


class Strategy(hunter.Strategy):
    name = "TrendRider"
    connector = hunter.Input.string("BINANCE:USDM")
    symbol = hunter.Input.string("BTC-USDT")
    timeframe = hunter.Input.string("15m")
    target_notional = hunter.Input.float(200.0, min=100, title="Target Notional", tunable=True)
    fast = hunter.Input.int(7, min=2, max=100, title="Fast SMA", tunable=True)
    slow = hunter.Input.int(25, min=2, max=100, title="Slow SMA", tunable=True)

    def __init__(self):
        warmup_period = self.slow + 1

        self.feed = self.candles(self.symbol, self.connector, self.timeframe, warmup_period)
        self.exchange = self.broker(connector_id=self.connector)

    def on_bar(self, symbol: str, interval: str) -> None:
        if not self.feed.matches(symbol, interval):
            return

        fast = self.feed.ta.sma(self.fast)
        slow = self.feed.ta.sma(self.slow)
        pair = self.feed.symbol
        pos = self.exchange.get_position(pair)

        if pos.is_flat and fast.cross_over(slow):
            self.exchange.market_buy_notional(pair, self.target_notional)
        elif pos.is_long and fast.cross_under(slow):
            self.exchange.set_target_position(pair, 0)

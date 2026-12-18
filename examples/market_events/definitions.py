from pathlib import Path

import dagster as dg

from market_events import event_returns, load_events, load_prices

DATA_DIR = Path(__file__).resolve().parent / "data"
COLUMNS = (
    "event_id", "event_date", "title", "symbol",
    "before_date", "before_close", "after_date", "after_close", "return_pct", "status",
)


class PriceConfig(dg.Config):
    path: str = str(DATA_DIR / "prices.csv")


class EventConfig(dg.Config):
    path: str = str(DATA_DIR / "political_events.csv")


@dg.asset
def stock_prices(config: PriceConfig):
    return load_prices(Path(config.path))


@dg.asset
def political_events(config: EventConfig):
    return load_events(Path(config.path))


@dg.asset
def political_event_returns(stock_prices, political_events):
    rows = [
        dict(zip(COLUMNS, values))
        for values in event_returns(stock_prices, political_events)
    ]
    return dg.Output(
        rows,
        metadata={
            "row_count": len(rows),
            "insufficient_prices": sum(row["status"] == "insufficient_prices" for row in rows),
        },
    )


defs = dg.Definitions(assets=[stock_prices, political_events, political_event_returns])

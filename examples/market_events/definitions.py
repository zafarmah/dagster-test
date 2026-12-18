from pathlib import Path

import dagster as dg

from market_events import attach_weather, event_returns, load_events, load_prices, load_weather

DATA_DIR = Path(__file__).resolve().parent / "data"
COLUMNS = (
    "event_id", "event_date", "title", "symbol",
    "before_date", "before_close", "after_date", "after_close", "return_pct", "status",
)


class PriceConfig(dg.Config):
    path: str = str(DATA_DIR / "prices.csv")


class EventConfig(dg.Config):
    path: str = str(DATA_DIR / "political_events.csv")


class WeatherConfig(dg.Config):
    path: str = str(DATA_DIR / "weather.csv")


@dg.asset
def stock_prices(config: PriceConfig):
    return load_prices(Path(config.path))


@dg.asset
def political_events(config: EventConfig):
    return load_events(Path(config.path))


@dg.asset
def daily_weather(config: WeatherConfig):
    return load_weather(Path(config.path))


@dg.asset
def political_event_returns(stock_prices, political_events, daily_weather):
    if daily_weather is None or (isinstance(daily_weather, dict) and not daily_weather):
        return dg.Output([], metadata={"missing_weather": True})
    price_rows = (
        dict(zip(COLUMNS, values))
        for values in event_returns(stock_prices, political_events)
    )
    rows = list(attach_weather(price_rows, daily_weather))
    return dg.Output(
        rows,
        metadata={
            "row_count": len(rows),
            "missing_weather": sum(row["weather_status"] == "missing" for row in rows),
            "insufficient_prices": sum(row["status"] == "insufficient_prices" for row in rows),
        },
    )


defs = dg.Definitions(assets=[stock_prices, political_events, daily_weather, political_event_returns])

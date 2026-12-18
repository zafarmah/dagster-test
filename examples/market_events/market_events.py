"""Join dated political events with daily stock closes."""

import csv
from bisect import bisect_left
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation, localcontext


def read_rows(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if not set(columns).issubset(reader.fieldnames or ()):
            raise ValueError(f"{path} requires columns: {', '.join(columns)}")
        for row in reader:
            values = tuple((row[column] or "").strip() for column in columns)
            if None in row or not all(values):
                raise ValueError(f"{path}:{reader.line_num}: malformed row or missing required value")
            yield reader.line_num, values


def parse_date(value, path, line):
    try:
        day = date.fromisoformat(value)
        if day.isoformat() != value:
            raise ValueError
    except ValueError:
        raise ValueError(f"{path}:{line}: expected a date in YYYY-MM-DD format") from None
    return day


def load_prices(path):
    prices = defaultdict(dict)
    for line, (symbol, value, close) in read_rows(path, ("symbol", "date", "close")):
        symbol = symbol.upper()
        day = parse_date(value, path, line)
        try:
            price = Decimal(close)
        except InvalidOperation:
            raise ValueError(f"{path}:{line}: close must be a positive number") from None
        if not price.is_finite() or price <= 0:
            raise ValueError(f"{path}:{line}: close must be a positive number")
        if day in prices[symbol]:
            raise ValueError(f"{path}:{line}: duplicate close for {symbol} on {day}")
        prices[symbol][day] = price
    if not prices:
        raise ValueError(f"{path}: no price records")
    return [(symbol, sorted(series), series) for symbol, series in sorted(prices.items())]


def load_events(path):
    events = {}
    for line, (event_id, value, title) in read_rows(path, ("event_id", "date", "title")):
        if event_id in events:
            raise ValueError(f"{path}:{line}: duplicate event ID {event_id}")
        events[event_id] = (parse_date(value, path, line), title)
    return sorted((day, event_id, title) for event_id, (day, title) in events.items())


def event_returns(prices, events):
    for event_date, event_id, title in events:
        for symbol, trading_days, closes in prices:
            index = bisect_left(trading_days, event_date)
            row = (event_id, event_date, title, symbol)
            if index == 0 or index == len(trading_days):
                yield (*row, "", "", "", "", "", "insufficient_prices")
                continue
            before, after = trading_days[index - 1:index + 1]
            with localcontext() as context:
                context.prec = 34
                change = (closes[after] / closes[before] - 1) * 100
            yield (*row, before, closes[before], after, closes[after], f"{change:.6f}", "ok")



def load_weather(path):
    observations = {}
    columns = ("symbol", "date", "location", "temperature_c", "precipitation_mm")
    for line, (symbol, value, location, temperature, precipitation) in read_rows(path, columns):
        day = parse_date(value, path, line)
        key = (symbol.upper(), day)
        if key in observations:
            raise ValueError(f"{path}:{line}: duplicate weather observation for {key[0]} on {day}")
        try:
            temperature = Decimal(temperature)
            precipitation = Decimal(precipitation)
        except InvalidOperation:
            raise ValueError(f"{path}:{line}: invalid temperature or precipitation") from None
        if not temperature.is_finite() or not precipitation.is_finite() or precipitation < 0:
            raise ValueError(f"{path}:{line}: weather values must be finite and precipitation nonnegative")
        observations[key] = (location, temperature, precipitation)
    return observations


def attach_weather(rows, observations):
    for row in rows:
        key = (row["symbol"], row["event_date"])
        weather = observations.get(key)
        if weather is None:
            location, temperature, precipitation = None, None, None
        else:
            location, temperature, precipitation = weather
        yield {
            **row,
            "weather_location": location,
            "temperature_c": temperature,
            "precipitation_mm": precipitation,
            "weather_status": "matched" if weather is not None else "missing",
        }

# Stock prices, political events, and weather

This Dagster example joins daily stock closes, a dated political event log, and
daily weather observations. The bundled CSVs use fictional data.

Run from this directory in a Python environment with Dagster installed.

```sh
dagster asset materialize -f definitions.py --select '*'
```

The `political_event_returns` asset produces one row per political event and
stock symbol. Dagster stores the rows through its configured I/O manager. The
materialization reports the total row count, missing weather, and insufficient
price history.

Use these run-config keys to supply your own CSVs.

| Run-config key | Required CSV columns |
| --- | --- |
| `ops.stock_prices.config.path` | `symbol,date,close` |
| `ops.political_events.config.path` | `event_id,date,title` |
| `ops.daily_weather.config.path` | `symbol,date,location,temperature_c,precipitation_mm` |

Use dates in `YYYY-MM-DD` format and a consistent closing price basis for each
symbol. Assign each symbol a relevant weather location before preparing the
weather CSV, with at most one observation per symbol and date.

The asset compares the last available close strictly before the event date with
the first available close on or after it. This handles weekends and holidays
when the price source omits those days. A row is marked `insufficient_prices`
when either close is missing. Weather joins on symbol and the event's calendar
date, including weekends. A missing observation leaves the weather fields null
and sets `weather_status` to `missing`, independently of price coverage.

The data describes price movement across the selected window. It does not
establish the effect of political events or weather on prices.

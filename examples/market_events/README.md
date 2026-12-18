# Stock prices and political events

This Dagster example combines daily stock closes with a dated political event log.
The bundled events and prices are fictional.

Run from this directory in a Python environment with Dagster installed.

```sh
dagster asset materialize -f definitions.py --select '*'
```

The `stock_prices` and `political_events` assets read the input CSVs. The
`political_event_returns` asset stores one record per event and stock symbol
through Dagster's I/O manager. Its materialization shows the total number of rows
and the number with insufficient price history.

Supply your own data by setting `ops.stock_prices.config.path` and
`ops.political_events.config.path` in a run config. The price CSV needs
`symbol,date,close` columns and the event CSV needs `event_id,date,title`.
Use dates in `YYYY-MM-DD` format and a consistent closing price basis for each
symbol.

Each record compares the last available close strictly before the event date with
the first available close on or after it. This handles weekends and holidays when
the source omits those days. If either close is missing, the record has status
`insufficient_prices`. Daily data cannot distinguish events published before and
after the market close. The percentage return describes price movement across the
window and does not establish a causal effect.

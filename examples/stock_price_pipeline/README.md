# Stock Price Pipeline
This pipeline generates synthetic daily closing prices for two stock ticker symbols (`AAPL` and `GOOGL`). The generated data is for testing and demonstration purposes only.

## Startup Commands
1. Ensure Dagster and the required dependencies are installed.
2. Run the pipeline using:
   ```bash
   dagster pipeline execute -f examples/stock_price_pipeline/definitions.py
   ```

## Sample Results
The pipeline generates the following synthetic data:
```json
[
    {'symbol': 'AAPL', 'date': '2023-01-01', 'close': 150.0},
    {'symbol': 'AAPL', 'date': '2023-01-02', 'close': 153.0},
    {'symbol': 'GOOGL', 'date': '2023-01-01', 'close': 2800.0},
    {'symbol': 'GOOGL', 'date': '2023-01-02', 'close': 2825.0}
]
```

## Notes
- The generated data is synthetic and should not be used for actual trading decisions.
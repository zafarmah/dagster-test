# Order fulfillment pipeline

This example materializes a small order feed and summarizes how many orders have each fulfillment status. It uses in-memory sample data and requires no external services.

Install Dagster, the Dagster webserver, and pytest in a Python environment, then run these commands from this example directory:

```sh
python -m pip install dagster dagster-webserver pytest
python -m pytest -q
dagster dev -f definitions.py
```

Open the Dagster UI and materialize both assets. `fulfillment_summary` should return two shipped orders and one pending order. Blank or duplicate order IDs and unsupported statuses fail validation before the summary is returned.

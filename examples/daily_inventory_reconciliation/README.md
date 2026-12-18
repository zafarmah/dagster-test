# Daily Inventory Reconciliation Pipeline

## Overview
This Dagster pipeline helps with daily inventory reconciliation by processing inventory movements to determine net movement and final quantities across SKUs.

## Setup
1. Ensure Dagster is installed.
2. Include all dependent libraries if necessary.
3. Load your actual inventory movements dataset or modify the sample data in `definitions.py`.

## Expected Output
The pipeline, once executed, will produce aggregated inventory movements per SKU, while ensuring:
- No duplicate movement IDs exist.
- No resulting stocks are negative.
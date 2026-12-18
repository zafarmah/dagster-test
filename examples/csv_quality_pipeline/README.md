# CSV Quality Pipeline

This example demonstrates a CSV data quality pipeline for order processing.

## CSV Format
The input CSV format should include the following headers:
- order_id
- order_date
- quantity
- unit_price

### Sample CSV
```csv
order_id,order_date,quantity,unit_price
1,2023-10-01,5,10.00
2,2023-10-01,3,5.50
3,2023-10-02,2,15.00
4,2023-10-02,-1,5.00
5,2023-10-03,0,0.00
```

## Getting Started
1. Clone the repository.
2. Install the required dependencies using `pip install -r requirements.txt`.
3. Run the pipeline using Dagster.

### Expected Results
The pipeline will output accepted and rejected orders along with a summary of accepted order counts and total revenue by day.

## Running Tests
Use `pytest test_quality.py` to run the tests for the validator functions.
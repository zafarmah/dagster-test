import csv
from decimal import Decimal
from datetime import datetime

required_headers = ['order_id', 'order_date', 'quantity', 'unit_price']

class ValidationError(Exception):
    pass

def validate_row(row, index):
    errors = []
    if not all(header in row for header in required_headers):
        errors.append(f'Row {index}: Missing required headers.') 
    if not row['order_id']: 
        errors.append(f'Row {index}: order_id is required.') 
    if not is_unique(row['order_id']): 
        errors.append(f'Row {index}: Duplicate order_id found.') 
    if not valid_iso_date(row['order_date']): 
        errors.append(f'Row {index}: order_date {row['order_date']} is not valid ISO format.') 
    if int(row['quantity']) <= 0:
        errors.append(f'Row {index}: quantity must be a positive integer.') 
    try:
        price = Decimal(row['unit_price'])
        if price < 0:
            errors.append(f'Row {index}: unit_price must be non-negative.') 
    except ValueError:
        errors.append(f'Row {index}: unit_price {row['unit_price']} is not a valid number.') 
    if errors:
        raise ValidationError(errors)
    return row

# Hypothetical implementations of the validity checks
# def is_unique(order_id): pass
# def valid_iso_date(date_string): pass


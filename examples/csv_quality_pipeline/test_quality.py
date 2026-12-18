import pytest
from quality import validate_row, ValidationError

def test_validate_row_valid_data():
    row = {'order_id': '1', 'order_date': '2023-10-01', 'quantity': '5', 'unit_price': '10.00'}
    assert validate_row(row, 0) == row

def test_validate_row_missing_order_id():
    row = {'order_date': '2023-10-01', 'quantity': '5', 'unit_price': '10.00'}
    with pytest.raises(ValidationError):
        validate_row(row, 1)

def test_validate_row_invalid_date():
    row = {'order_id': '1', 'order_date': 'not-a-date', 'quantity': '5', 'unit_price': '10.00'}
    with pytest.raises(ValidationError):
        validate_row(row, 2)
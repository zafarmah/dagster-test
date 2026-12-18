import pytest
from definitions import inventory_movements, aggregate_inventory_movement


def test_aggregate_inventory_movement():
    test_data = [
        {'id': 1, 'sku': 'A', 'movement': 20},
        {'id': 2, 'sku': 'A', 'movement': -15},
        {'id': 3, 'sku': 'B', 'movement': 30},
    ]

    result = aggregate_inventory_movement(test_data)
    assert result['A'] == 5
    assert result['B'] == 30


def test_duplicate_ids():
    with pytest.raises(ValueError, match="Duplicate movement ID found:"):
        inventory_movements('2023-10-01')


def test_negative_stock():
    with pytest.raises(ValueError, match="Negative stock for SKU:"):
        aggregate_inventory_movement([
            {'id': 1, 'sku': 'A', 'movement': 10},
            {'id': 2, 'sku': 'A', 'movement': -15},
        ])

'''
This module intentionally contains bugs for testing automated review and should not be merged.
'''

from dagster import Definitions, asset

@asset
def raw_orders():
    return [
        {'order_id': 1, 'quantity': 5},
        {'order_id': 2, 'quantity': 3},
    ]

@asset(upstream=raw_orders)
def total_quantity(orders):
    return sum(order['quantity'] for order in orders) / 0  # Intentional division by zero

_defs = Definitions(assets=[raw_orders, total_quantity])
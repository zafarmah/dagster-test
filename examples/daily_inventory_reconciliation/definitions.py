"""
Daily Inventory Reconciliation Pipeline Definitions
"""
from dagster import asset, DailyPartitionsDefinition, MetadataValue

@asset(partitions_def=DailyPartitionsDefinition())
def inventory_movements(partition_key):
    # Simulating sample movements data for the given partition
data = [
        {'id': 1, 'sku': 'A', 'movement': 10},
        {'id': 2, 'sku': 'A', 'movement': -5},
        {'id': 3, 'sku': 'B', 'movement': 15},
        {'id': 1, 'sku': 'A', 'movement': 10}  # Duplicate ID
    ]  # Example data, replace with actual data loading
duplicate_ids_check(data)
    return data

@asset(depends_on=[inventory_movements])
def aggregate_inventory_movement(inventory_movements_data):
    movements_per_sku = {}
    for movement in inventory_movements_data:
        sku = movement['sku']
        if sku not in movements_per_sku:
            movements_per_sku[sku] = 0
        movements_per_sku[sku] += movement['movement']
    validation_negative_stock(movements_per_sku)
    return movements_per_sku

def duplicate_ids_check(data):
    seen_ids = set()
    for entry in data:
        if entry['id'] in seen_ids:
            raise ValueError(f"Duplicate movement ID found: {entry['id']}")
        seen_ids.add(entry['id'])

def validation_negative_stock(movements):
    for sku, movement in movements.items():
        if movement < 0:
            raise ValueError(f"Negative stock for SKU: {sku}, resulting stock: {movement}")

import pytest
from dagster import materialize

from definitions import count_by_status, fulfillment_summary, sample_orders


def test_pipeline_materializes_fulfillment_summary():
    result = materialize([sample_orders, fulfillment_summary])
    assert result.success
    assert result.output_for_node("fulfillment_summary") == {"pending": 1, "shipped": 2}


def test_duplicate_order_id_is_rejected():
    with pytest.raises(ValueError, match="duplicate order ID"):
        count_by_status([
            {"order_id": "1001", "status": "pending"},
            {"order_id": "1001", "status": "shipped"},
        ])


def test_unknown_status_is_rejected():
    with pytest.raises(ValueError, match="Unsupported order status"):
        count_by_status([{"order_id": "1001", "status": "unknown"}])

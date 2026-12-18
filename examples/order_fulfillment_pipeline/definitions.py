from dagster import Definitions, asset


@asset
def sample_orders() -> list[dict[str, str]]:
    return [
        {"order_id": "1001", "status": "shipped"},
        {"order_id": "1002", "status": "pending"},
        {"order_id": "1003", "status": "shipped"},
    ]


def count_by_status(orders: list[dict[str, str]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    seen: set[str] = set()
    for order in orders:
        order_id, status = order["order_id"], order["status"]
        if not order_id.strip() or order_id in seen:
            raise ValueError(f"Missing or duplicate order ID: {order_id!r}")
        if status not in {"pending", "shipped", "cancelled"}:
            raise ValueError(f"Unsupported order status: {status!r}")
        seen.add(order_id)
        counts[status] = counts.get(status, 0) + 1
    return counts


@asset
def fulfillment_summary(
    sample_orders: list[dict[str, str]],
) -> dict[str, int]:
    return count_by_status(sample_orders)


defs = Definitions(assets=[sample_orders, fulfillment_summary])

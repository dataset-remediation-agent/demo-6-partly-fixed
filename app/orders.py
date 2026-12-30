"""Orders of the checkout."""


def complete_order(order_id):
    """Mark an order as completed."""
    return {"id": order_id, "status": "completed"}

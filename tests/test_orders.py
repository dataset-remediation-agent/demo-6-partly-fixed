"""Tests for the orders."""

from app.orders import complete_order


def test_complete_order():
    assert complete_order("7") == {"id": "7", "status": "completed"}

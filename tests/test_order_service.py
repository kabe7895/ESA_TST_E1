from src.order_service import OrderService
from unittest.mock import patch
from datetime import datetime


def test_create_order_contains_fixed_timestamp():
    fixed_time = datetime(2026, 1, 1, 12, 0, 0)

    with patch("src.order_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = fixed_time

        service = OrderService()
        order = service.create_order()

        assert "created_at" in order
        assert order["created_at"] == fixed_time
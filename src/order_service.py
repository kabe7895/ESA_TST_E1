from datetime import datetime


class OrderService:
    def create_order(self):
        return {
            "created_at": datetime.now()
        }
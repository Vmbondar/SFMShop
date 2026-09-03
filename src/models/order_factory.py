from src.models.order import Order
from src.services.order_service import OrderValidator


class OrderFactory:
    """Фабрика для создания заказов"""

    @staticmethod
    def create_order(order_id, products, user):
        order = Order(user, products, order_id=order_id)
        OrderValidator.validate(order)
        return order

    @classmethod
    def create_order_from_dict(cls, data):
        """Создание заказа из словаря"""
        return cls.create_order(
            data["order_id"],
            data["products"],
            data["user"],
        )
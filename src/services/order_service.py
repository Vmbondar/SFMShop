from src.models.order import Order
from src.services.base import NotificationService, Database, DiscountStrategy


class OrderValidator:
    """Проверяет корректность заказа"""

    @staticmethod
    def validate(order: Order):
        if not order.products:
            raise ValueError("Заказ не должен быть пустым!")
        if not order.user:
            raise ValueError("Заказ должен иметь пользователя")
        return True


class OrderCalculator:
    """Считает стоимость заказа"""

    @staticmethod
    def calculate_total(order: Order, discount: DiscountStrategy = None):
        total = 0
        for product in order.products:
            total += product.price * product.quantity
        if discount:
            total = discount.apply(total)
        return total


class OrderService:
    """Обрабатывает заказы."""

    def __init__(self, notification: NotificationService, database: Database):
        self.notification = notification
        self.database = database

    def process_order(self, order: Order, discount: DiscountStrategy = None):
        OrderValidator.validate(order)
        total = OrderCalculator.calculate_total(order, discount)
        self.database.save(order)
        message = f"Заказ #{order.order_id} оформлен на сумму {total}"
        self.notification.send(order.user, message)
        return total

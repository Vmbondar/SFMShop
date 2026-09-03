from datetime import datetime
from src.models.descriptors import OneOf
from src.models.mixins import LoggableMixin, SerializableMixin
from src.models.metaclasses import ModelMeta

class Order(LoggableMixin, SerializableMixin, metaclass=ModelMeta):
    status = OneOf("new", "paid", "shipped", "cancelled")

    def __init__(self, user, products, created_at=None, status="new", order_id=None):
        self.user = user
        self.products = products
        self.order_id = order_id
        self.created_at = created_at or datetime.now()
        self.status = status
        self.log(f"Создан: {user}")

    def __len__(self):
        """Количество товаров в заказе"""
        return len(self.products)

    def __contains__(self, item):
        """Проверка наличия товара"""
        return item in self.products

    def __add__(self, other):
        """Объединение заказов"""
        return Order(self.user, self.products + other.products, order_id=self.order_id)

    def __lt__(self, other):
        """Сравнение по ID — для сортировки"""
        return self.order_id < other.order_id

if __name__ == "__main__":
    from src.models.product import Product

    laptop = Product("Ноутбук", 75000, 1)
    keyboard = Product("Клавиатура", 3500, 1)

    order1 = Order("Вадим", [laptop], order_id=2)
    order2 = Order("Вадим", [keyboard], order_id=1)

    print(len(order1))
    print(laptop in order1)
    print(len(order1 + order2))
    print([o.order_id for o in sorted([order1, order2])])
    orders = [order1, order2, order1 + order2]
    print([o.order_id for o in orders if len(o) > 1])
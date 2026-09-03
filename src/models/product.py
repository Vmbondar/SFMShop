from src.models.descriptors import PositiveNumber, CachedProperty
from src.models.mixins import LoggableMixin, SerializableMixin
from src.models.metaclasses import ModelMeta

class Product(LoggableMixin, SerializableMixin, metaclass=ModelMeta):
    """Модель товара: только данные."""

    price = PositiveNumber()
    quantity = PositiveNumber()

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    @CachedProperty
    def total_value(self):
        """Общая стоимость позиции с кэшированием"""
        print("Вычисление total_value...")
        return self.price * self.quantity

    def __str__(self):
        return f"{self.name}: {self.price} x {self.quantity}"

if __name__ == "__main__":
    product = Product("Ноутбук", 1000, 10)

    print(product.total_value)
    print(product.total_value)
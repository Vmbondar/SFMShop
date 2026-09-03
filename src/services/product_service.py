from src.models.product import Product
from src.services.base import DiscountStrategy


class ProductValidator:
    """Проверяет корректность товара."""

    @staticmethod
    def validate(product: Product):
        if not product.name:
            raise ValueError("Название товара не может быть пустым!")
        return True


class ProductCalculator:
    """Считает цену товара."""

    @staticmethod
    def calculate_price(product: Product, discount: DiscountStrategy = None):
        price = product.price
        if discount:
            price = discount.apply(price)
        return price
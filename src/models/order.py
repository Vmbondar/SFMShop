from src.models.exceptions import InvalidOrderError
from src.models.product import Product

class Order:
    def __init__(self, user, products):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")
        self.user = user
        self.products = products
    

    def calculate_total(self):
        total = 0
        for product in self.products:
            total = total + product.get_total_price()
        return total
    
    def add_product(self, product):
        if not isinstance(product, Product):
            raise InvalidOrderError('Не является объектом класса Product')
        self.products.append(product)
    
    def __str__(self):
        return f'Заказ пользователя {self.user} на сумму {self.total} руб.'
    
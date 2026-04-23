from src.models.exceptions import NegativePriceError, InsufficientStockError, ValidationError


class Product:                                      # Класс Продукта
    def __init__(self, name, price, quantity):
        
        self.name = name
        if price < 0:
            raise NegativePriceError("Цена не может быть отрицательной")
        
        self.price = price

        if self.quantity < 0:
            raise ValidationError("Количество товара не может быть отрицательным")
        self.quantity = quantity

    def set_price(self, price):
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        self.price = price


    def get_total_price(self):              # Получение общей стоимости товара

        return self.price * self.quantity
    
    def sell(self, amount):                     # Продажа товара
        if self.quantity < amount:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity = self.quantity - amount


    def apply_discount(self, discount):                     #Проверка git
        self.price = self.price * (1 - discount)
        return self.price
    

    def calculate_shipping(self,shipping_price):            # Тестовый метод
        return self.price * self.quantity + shipping_price


    def get_category(self):                             #Тестовый метод 2
        pass

    def __str__(self):
        return f'Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}'
    
    def __repr__(self):
        return "Product('" + self.name + "', " + str(self.price) + ", " + str(self.quantity) + ")"
    
    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price
    
    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price
    
    
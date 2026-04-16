from src.models.exceptions import NegativePriceError, InsufficientStockError, InvalidOrderError, ValidationError
from src.models.product import Product
from src.models.user import User
from src.models.order import Order
from src.models.payment import Payment, PayPalPayment, CardPayment

# user_1 = User('Иван Иванов', 'ivan@test.ru')

# product_1 = Product('Ноутбук', 50000, 1)
# product_2 = Product('Мышь', 1500, 2)

# products = [product_1, product_2]

# order_1 = Order(user_1, products)

# print(user_1.get_info())
# print("Общая стоимость заказа:", order_1.calculate_total())

# card_payment = CardPayment(1500, '1234567887654321')
# pp_payment = PayPalPayment(2500, 'Vadim@email.com')

# payments = [card_payment, pp_payment]

# for payment in payments:
#     print(payment.process_payment())


# product_1 = Product('Ноутбук', 50000, 1)
# product_2 = Product('Мышь', 1500, 2)
# product_3 = Product('Nout', 40000, 3)

# products = [product_1, product_2, product_3]

# order_1 = Order(1, 50000, 'Иван')

# products.sort()

# for product in products:
#     print(product)
    
# print(order_1)

# try:
#     product = Product("Ноутбук", -50000, 10)
# except NegativePriceError as e:
#     print("Ошибка валидации:", e)
#     product = Product("Ноутбук", 50000, 10)

# try:
#     product.sell(100)
# except InsufficientStockError as e:
#     print('Ошибка бизнес-логики:', e)

# try:
#     order = Order('Ivan',[])

# except InvalidOrderError as e:
#     print('Ошибка бизнес-логики:', e)

def process_order_system():

    user = User("Иван", "ivan@test.com")

    product1 = Product("Ноутбук", 50000, 2)
    product2 = Product("Мышь", 1500, 3)

    order = Order(user, [product1, product2])

    total = order.calculate_total()
    print("Общая стоимость заказа:", total)

    payments = [
    CardPayment(1000, "1234 5678 9012 3456"),
    PayPalPayment(2000, "test@paypal.com")
    ]

    for payment in payments:
        print(payment.process_payment())

    sorted_products = sorted([product1, product2])
    for product in sorted_products:
        print(product)

    try:
        product.set_price(-1000)  # Вызовет ValidationError
    except ValidationError as e:
        print("Ошибка валидации:", e)

process_order_system()
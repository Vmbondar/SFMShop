from src.models.metaclasses import ModelMeta
from src.models.product import Product
from src.models.user import User
from src.models.order_factory import OrderFactory
from src.models.delivery_strategy import StandardDelivery, ExpressDelivery
from src.models.payment import CardPayment, PayPalPayment


def process_advanced_order_system():
    """Демонстрация всех продвинутых концепций ООП"""

    # 1. Дескрипторы: PositiveNumber валидирует price и quantity при создании
    laptop = Product("Ноутбук", 75000, 1)
    mouse = Product("Мышь", 1200, 2)
    user = User(1, "Вадим", "vadim@test.ru", 30, 100000)

    # 2. Factory: создание заказа вместе с валидацией
    order = OrderFactory.create_order(1, [laptop, mouse], user)

    # 3. Магические методы
    print("Товаров в заказе:", len(order))
    print("Ноутбук в заказе:", laptop in order)

    # 4. Strategy: расчёт доставки
    delivery = StandardDelivery()
    delivery_cost = delivery.calculate_cost(5.0)
    print("Доставка:", delivery_cost, "| экспресс:", ExpressDelivery().calculate_cost(5.0))

    # 5. Полиморфизм + миксины: платежи логируют себя и сериализуются
    for payment in (CardPayment(1, 75000), PayPalPayment(2, 1200)):
        payment.process()
        payment.log("Платёж обработан")
        print(payment.to_json())

    # 6. Метакласс: реестр классов
    print("Реестр моделей:", ModelMeta._registry)

    # 7. CachedProperty: второй вызов идёт из кэша
    print(laptop.total_value)
    print(laptop.total_value)

    return {
        "order": order.to_dict(),
        "delivery_cost": delivery_cost,
        "product": laptop.to_dict(),
    }


if __name__ == "__main__":
    print(process_advanced_order_system())
from abc import ABC, abstractmethod

from src.models.mixins import LoggableMixin, SerializableMixin


class Payment(ABC):
    """Абстрактный платёж: хранит данные и задаёт контракт для всех способов оплаты."""

    def __init__(self, order_id, amount):
        super().__init__()
        self.order_id = order_id
        self.amount = amount
        self.status = "pending"

    @abstractmethod
    def process(self):
        """Провести платёж"""
        pass

    @abstractmethod
    def calculate_fee(self):
        """Комиссия способа оплаты"""
        pass

    def total(self):
        """Сумма к списанию вместе с комиссией"""
        return self.amount + self.calculate_fee()


class CardPayment(LoggableMixin, SerializableMixin, Payment):
    """Оплата картой"""

    def __init__(self, order_id, amount):
        super().__init__(order_id, amount)
        self.log(f"Создан платёж по карте: {amount}")

    def calculate_fee(self):
        if self.amount > 10000:
            return self.amount * 0.02
        return self.amount * 0.03

    def process(self):
        self.log(f"Обработка платежа по карте на сумму: {self.total()} рублей")
        self.status = "completed"
        return True


class PayPalPayment(LoggableMixin, SerializableMixin, Payment):
    """Оплата через PayPal"""

    def __init__(self, order_id, amount):
        super().__init__(order_id, amount)
        self.log(f"Создан платёж PayPal: {amount}")

    def calculate_fee(self):
        return self.amount * 0.035

    def process(self):
        self.log(f"Обработка платежа PayPal на сумму: {self.total()} рублей")
        self.status = "completed"
        return True


class BankTransferPayment(LoggableMixin, SerializableMixin, Payment):
    """Банковский перевод"""

    def __init__(self, order_id, amount):
        super().__init__(order_id, amount)
        self.log(f"Создан банковский перевод: {amount}")

    def calculate_fee(self):
        return 50.0

    def process(self):
        self.log(f"Банковский перевод на сумму: {self.total()} рублей")
        self.status = "completed"
        return True


if __name__ == "__main__":

    print("MRO класса CardPayment:")
    for cls in CardPayment.mro():
        print("   ", cls.__name__)

    payment = CardPayment(order_id=1, amount=15000)
    payment.process()
    print(payment.to_json())

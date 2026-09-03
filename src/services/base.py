from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    

    @abstractmethod
    def apply(self, price: float) -> float:
        pass

class PercentDiscount(DiscountStrategy):

    def __init__(self, percent: float):
        self.percent = percent

    def apply(self, price: float) -> float:
        return price * (1 - self.percent / 100)


class FixedDiscount(DiscountStrategy):

    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, price: float) -> float:
        return float(max(0.0, price - self.amount))


class NotificationService(ABC):
    """Абстрактный класс для уведомлений"""

    @abstractmethod
    def send(self, recipient, message):
        pass


class EmailNotification(NotificationService):
    """Класс для отправки email-уведомлений"""
    
    def send(self, recipient, message):
        """Отправка email"""

        print(f"Отправка email на {recipient.email}: {message}")

class SMSNotification(NotificationService):
    """Класс для отправки СМС уведомлений"""

    def send(self, recipient, message):
        print(f"Сообщение: '{message}' отправлено на номер: {recipient.phone}")


class Database(ABC):
    """Абстрактный класс баз данных"""

    @abstractmethod
    def save(self, obj):
        pass

class MySQL(Database):

    def save(self, obj):
        print(f"Сохранение {obj} в MySQL")


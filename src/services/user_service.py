from src.models.user import User
from src.services.base import Database, NotificationService, DiscountStrategy

class UserValidator:

    @staticmethod
    def validate_user(user: User):
        """Валидация пользователя"""
        if not user.name:
            raise ValueError("Имя не может быть пустым")
        if "@" not in user.email:
            raise ValueError("Email должен содержать @")
        if user.age < 18:
            raise ValueError("Пользователь должен быть старше 18 лет")
        return True

class UserCalculator:

    @staticmethod
    def calculate_total_spent(user: User):
        """Расчет общей потраченной суммы"""
        total = 0
        for order in user.orders:
            total += order.total
        return total


class UserService:

    def __init__(self, notification: NotificationService, database: Database):
        self.notification = notification
        self.database = database

    def registration(self, user: User):

        UserValidator.validate_user(user)
        self.database.save(user)
        message = f"Добро пожаловать, {user.name}!"
        self.notification.send(user, message)

    def apply_discount(self, user: User, discountstrategy: DiscountStrategy):
        user.balance = discountstrategy.apply(user.balance)

    def generate_report(self, user: User):
        """Генерация отчета"""
        report = f"Пользователь: {user.name}\n"
        report += f"Email: {user.email}\n"
        report += f"Всего заказов: {len(user.orders)}\n"
        report += f"Потрачено: {UserCalculator.calculate_total_spent(user)}\n"
        print(report)
        return report
        
    

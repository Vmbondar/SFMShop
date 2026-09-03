from src.models.payment import Payment, CardPayment, PayPalPayment, BankTransferPayment


class PaymentValidator:

    @staticmethod
    def validate_payment(payment: Payment):
        """Валидация платежа"""
        if payment.amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        return True


class PaymentRepository:

    def __init__(self, db_name: str):
        self.db_name = db_name

    def save_to_database(self, payment: Payment) -> None:
        print(f"Сохранение платежа {payment.order_id} в {self.db_name}")


class NotificationService:

    def send_notification(self, payment: Payment):
        """Отправка уведомления"""
        print(f"Отправка email о платеже {payment.order_id}")


class PaymentProcessor:
    """Обрабатывает любой платёж через полиморфизм."""

    def __init__(self, repository: PaymentRepository, notification_service: NotificationService):
        self.repository = repository
        self.notification_service = notification_service

    def process(self, payment: Payment) -> str:
        PaymentValidator.validate_payment(payment)

        if not payment.process():
            payment.status = "failed"
            raise ValueError("Ошибка обработки платежа")

        self.repository.save_to_database(payment)
        self.notification_service.send_notification(payment)
        return payment.status


if __name__ == "__main__":
    repository = PaymentRepository("PostgreSQL")
    notifier = NotificationService()
    processor = PaymentProcessor(repository, notifier)

    class CryptoPayment(CardPayment):
        """Новый способ оплаты — добавляется без правки PaymentProcessor (OCP)."""

        def calculate_fee(self):
            return self.amount * 0.01

        def process(self):
            self.log(f"Оплата криптовалютой на сумму: {self.total()}")
            self.status = "completed"
            return True

    payments = [
        CardPayment(1, 15000),
        PayPalPayment(2, 15000),
        BankTransferPayment(3, 15000),
        CryptoPayment(4, 15000),
    ]

    for payment in payments:
        print(processor.process(payment), "\n")

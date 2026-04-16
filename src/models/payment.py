class Payment:

    def __init__(self, amount):
        self.amount = amount

    def process_payment(self):
        raise NotImplementedError
    

class CardPayment(Payment):

    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.__card_numder = card_number

    def process_payment(self):
        return f'Оплата картой {self.__card_numder[-4:]}: {self.amount} руб.'
    

class PayPalPayment(Payment):
    def __init__(self, amount, email):
        super().__init__(amount)
        self.email = email

    def process_payment(self):
        return f'Оплата PayPal ({self.email}): {self.amount} руб.'
    


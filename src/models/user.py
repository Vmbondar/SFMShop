from src.models.descriptors import PositiveNumber
from src.models.metaclasses import ModelMeta

class User(metaclass=ModelMeta):
    balance = PositiveNumber()                                  

    def __init__(self, user_id, name, email, age, balance):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.age = age
        self.balance = balance
        self.orders = []
        self.is_active = True
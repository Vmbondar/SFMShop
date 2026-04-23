from src.models.exceptions import ValidationError

class User:                                         # Класс Юзер

    def __init__(self, name, email):
        
        self.name = name
        if '@' not in email:
            raise ValueError("Неверный формат email")
        self._email = email

    def set_email(self, email):                     #Валидация email
        if '@' not in email:
            raise ValidationError("Неверный формат email")
        self._email = email

    def get_email(self):
        return self._email
    
    def get_info(self):

        return f'Пользователь: {self.name}, Email: {self.email}'
    
    
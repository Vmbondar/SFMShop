#  Базовый класс обработки ошибок проекта
class SFMShopException(Exception):
    pass

# для ошибок валидации
class ValidationError(SFMShopException):
    pass

# для ошибок бизнес-логики
class BusinessLogicError(SFMShopException):
    pass

# для ошибок базы данных
class DatabaseError(SFMShopException):
    pass


# отрицательная цена
class NegativePriceError(ValidationError):
    pass

# недостаточно товара
class InsufficientStockError(BusinessLogicError):
    pass

# невалидный заказ
class InvalidOrderError(BusinessLogicError):
    pass


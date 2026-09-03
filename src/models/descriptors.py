class PositiveNumber:
    """Дескриптор для валидации положительных чисел"""
    
    def __set_name__(self, owner, name):
            self.storage_name = "_" + name

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Значение не может быть отрицательным")
        setattr(instance, self.storage_name, value)

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)



class OneOf:
    """Дескриптор: разрешает только значения из заданного набора"""

    def __init__(self, *allowed):
        self.allowed = set(allowed)

    def __set_name__(self, owner, name):
        self.storage_name = "_" + name

    def __set__(self, instance, value):
        if value not in self.allowed:
            raise ValueError(f"Недопустимое значение: {value}. Разрешено: {', '.join(sorted(self.allowed))}")
        setattr(instance, self.storage_name, value)

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)


class CachedProperty:
    """Дескриптор для кэширования вычисляемых свойств"""

    def __init__(self, func):
        self.func = func
        self.name = func.__name__

    def __get__(self, instance, owner):
        """Получение значения с кэшированием"""
        if instance is None:
            return self

        cache_attr = f"_cached_{self.name}"
        if hasattr(instance, cache_attr):
            return getattr(instance, cache_attr)

        value = self.func(instance)
        setattr(instance, cache_attr, value)
        return value


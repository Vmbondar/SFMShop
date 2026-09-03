class ModelMeta(type):
    """Метакласс для автоматического добавления методов и
    автоматической регистрации всех классов моделей в реестре."""
    _registry = {}

    def __new__(cls, name, bases, attrs):
        def to_dict(self):
            return self.__dict__
    
        attrs["to_dict"] = to_dict
        
        new_class = super().__new__(cls, name, bases, attrs)
        if name != "Model":
            ModelMeta._registry[name] = new_class
        return new_class



if __name__ == "__main__":
    
    class Model(metaclass=ModelMeta):
        pass      
    class Product(Model, metaclass=ModelMeta):
        def __init__(self,name,price,quantity):
            
            self.name = name
            self.price = price
            self.quantity = quantity

    class Order(Model, metaclass=ModelMeta):
        def __init__(self, user, products, order_id=None):
            self.user = user
            self.products = products
            self.order_id = order_id


    class User(Model, metaclass=ModelMeta):
        def __init__(self, name, email):
            self.name = name
            self.email = email

    u = User("Вадим", "vadim@test.ru")
    p = Product("Ноутбук", 3000, 10)
    o = Order(u, [p], order_id=1)

    print(u.to_dict())    
    print(o.to_dict())    
    print(ModelMeta._registry)
    print("Model" in ModelMeta._registry)   

import time
import random
from datetime import datetime, timedelta

random.seed(42)



class Product:
    """Товар каталога"""

    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

class BenchItem:
    """Позиция заказа"""

    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

class BenchOrder:
    """Заказ"""

    def __init__(self,id, user_id, created_at, items):
        self.id = id
        self.user_id = user_id
        self.created_at = created_at
        self.items = items

def find_product_in_list(products, product_id):
    """Поиск товара по id перебором списка (медленный).Сложность: O(n)"""
    for product in products:
        if product.id == product_id:
            return product
    return None


def find_product_in_dict(products_dict, product_id):
    """Поиск товара по id в словаре (быстрый).Сложность: O(1)"""
    return products_dict.get(product_id)



def build_orders_slow(count):
    """Создать список заказов циклом с append() (медленный вариант).Сложность: O(n)."""
    orders = []
    base_date = datetime.now()
    for i in range(count):
        order = BenchOrder(i, user_id=random.randint(1, 100), created_at=base_date+timedelta(days=random.randint(1, 100)), items=[BenchItem(price=100, quantity=2), BenchItem(price=200, quantity=1)])
        orders.append(order)

    return orders

def build_orders(count):
    """Создать список заказов списковым включением (быстрый вариант).Сложность: O(n)"""
    base_date = datetime.now()
    orders = [BenchOrder(i, user_id=random.randint(1, 100), created_at=base_date+timedelta(days=random.randint(1, 100)), items=[BenchItem(price=100, quantity=2), BenchItem(price=200, quantity=1)]) for i in range(count)]
    return orders



def calculate_total_orders_slow(orders):
    """Рассчитать общую сумму всех заказов вложенными циклами (медленный).

    Сложность: O(n*m), где n — число заказов, m — товаров в заказе.
    """
    total = 0
    for order in orders:
        for item in order.items:
            total += item.price * item.quantity
    return total

def calculate_total_orders(orders):
    """Рассчитать общую сумму всех заказов через sum() (оптимизированный).

    Сложность: O(n*m) — та же, что у вложенных циклов.
    """
    return sum(
        item.price * item.quantity
        for order in orders
        for item in order.items
    )

def get_product_names_slow(products: list[Product]) -> list[str]:
    """Собрать названия товаров циклом с append() (медленный вариант).Сложность: O(n)."""
    names = []
    for product in products:
        names.append(product.name)
    return names


def get_product_names(products: list[Product]) -> list[str]:
    """Собрать названия товаров списковым включением (быстрый вариант).Сложность: O(n)"""
    return [product.name for product in products]


def create_products_catalog(products: list[Product]) -> dict[int, Product]:
    """Построить словарь-каталог товаров"""
    return {product.id: product for product in products}


def benchmark_search(products, product_id):
    """Сравнить время поиска товара в списке и в словаре-каталоге."""
    catalog = create_products_catalog(products)

    start = time.time()
    for _ in range(1000):
        result1 = find_product_in_list(products, product_id)
    time_list = time.time() - start

    start = time.time()
    for _ in range(1000):
        result2 = find_product_in_dict(catalog, product_id)
    time_dict = time.time() - start

    speedup = time_list / time_dict if time_dict > 0 else 0
    return {
        "time_list": time_list,
        "time_dict": time_dict,
        "speedup": speedup
        }



def sort_orders_manual(test_orders):
    """Отсортировать заказы вручную, пузырьком (медленный).Сложность: O(n^2)"""
    test_orders = test_orders.copy()

    n = len(test_orders)

    for i in range(n):                  # внешний: сколько проходов
        for j in range(n - 1):          # внутренний: один проход по парам
            if test_orders[j].created_at > test_orders[j + 1].created_at:
                test_orders[j], test_orders[j + 1] = test_orders[j + 1], test_orders[j]
    return test_orders

def sort_orders(test_orders):
    """Отсортировать заказы встроенной sorted() (быстрый).Сложность: O(n log n)"""
    return sorted(test_orders, key=lambda order: order.created_at)

def benchmark_optimizations():
    """Измерить производительность оптимизированных функций."""
    results = {}

    # Тест 1: поиск товара — O(n) → O(1)
    products = [Product(id=i, name=f"Товар {i}", price=i * 100) for i in range(10000)]
    search_results = benchmark_search(products, 9999)

    results["Поиск товара"] = {
        "time_before": search_results["time_list"],
        "time_after": search_results["time_dict"],
        "speedup": search_results["speedup"],
    }

    # Тест 2: сумма заказов — вложенные циклы → sum()
    orders = build_orders(200000)

    start = time.time()
    for _ in range(10):
        result_1 = calculate_total_orders_slow(orders)
    cto_slow_time = time.time() - start

    start = time.time()
    for _ in range(10):
        result_2 = calculate_total_orders(orders)
    cto_time = time.time() - start

    results["Сумма заказов"] = {
        "time_before": cto_slow_time,
        "time_after": cto_time,
        "speedup": cto_slow_time / cto_time if cto_time > 0 else 0,
    }

    # Тест 3: названия товаров — append() → списковое включение
    test_products = [Product(id=i, name=f"Товар {i}", price=i * 100) for i in range(100000)]

    start = time.time()
    for _ in range(50):
        res1 = get_product_names_slow(test_products)
    gpn_slow_time = time.time() - start

    start = time.time()
    for _ in range(50):
        res2 = get_product_names(test_products)
    gpn_time = time.time() - start

    results["Названия товаров"] = {
        "time_before": gpn_slow_time,
        "time_after": gpn_time,
        "speedup": gpn_slow_time / gpn_time if gpn_time > 0 else 0,
    }

    # Тест 4: создание заказов — append() → списковое включение
    start = time.time()
    build_orders_slow(200000)
    bo_slow_time = time.time() - start

    start = time.time()
    build_orders(200000)
    bo_time = time.time() - start

    results["Создание заказов"] = {
        "time_before": bo_slow_time,
        "time_after": bo_time,
        "speedup": bo_slow_time / bo_time if bo_time > 0 else 0,
    }

    # Тест 5: сортировка заказов — O(n²) → O(n log n)
    test_orders = orders[:2000]

    start = time.time()
    sort_orders_manual(test_orders)
    manual_time = time.time() - start

    start = time.time()
    sort_orders(test_orders)
    fast_time = time.time() - start

    results["Сортировка заказов"] = {
        "time_before": manual_time,
        "time_after": fast_time,
        "speedup": manual_time / fast_time if fast_time > 0 else 0,
    }

    # Вывод результатов
    print("Результаты оптимизации:")
    for func_name, metrics in results.items():
        print(f"{func_name}:")
        print(f"  До:        {metrics['time_before']:.6f} сек")
        print(f"  После:     {metrics['time_after']:.6f} сек")
        print(f"  Ускорение: {metrics['speedup']:.2f}x")

    #
    print()
    print(f"Сумма заказов до и после совпадает:     {result_1 == result_2}")
    print(f"Названия товаров до и после совпадают:  {res1 == res2}")

    return results


if __name__ == "__main__":
    benchmark_optimizations()

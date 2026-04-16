

def load_orders_from_file(filename):

    try:
        with open(filename, 'r', encoding="utf-8") as file:
            lines = file.readlines()

        orders_data = []

        for line in lines:
            orders_data.append(line.strip())

        return orders_data  

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        return []


def calculate_order_total(price, discount_rate):

    order_total = price * (1 - discount_rate)

    return round(order_total, 2)


def get_discount_by_total(total):

    if total > 10000:
        discount_rate = 0.15

    elif total > 5000:
        discount_rate = 0.1

    else:
        discount_rate = 0.05

    if total <= 0:
        discount_rate = 0

    return discount_rate


def process_orders(orders_data):

    processed_orders = []
    
    for lines in orders_data:
        try:
            order = lines.split(':')

            if len(order) < 4:
                raise ValueError("Недостаточно полей в строке")

            price = int(order[1])

            discount_rate = get_discount_by_total(price)

            total_price = calculate_order_total(price, discount_rate)

            order_data = {"order_id": order[0], "total": total_price, "status": order[2], "user": order[3]}
                                
            processed_orders.append(order_data)
                        
        except ValueError as error:
            print(f'Ошибка: некорректная строка {lines}. ' + str(error))        

    return processed_orders


def analyze_orders(processed_orders):

    stats = {
    "total_orders": 0,
    "total_sum": 0,
    "by_status": {},
    "unique_users": set()
}
    new_order_count = 0
    processed_order_count = 0

    for order in processed_orders:

        stats["total_orders"] = int(stats["total_orders"]) + 1

        stats["total_sum"] = int(stats["total_sum"]) + int(order['total'])

        stats["by_status"][order['status']] = stats["by_status"].get(order['status'], 0) + 1

        stats["unique_users"].add(order['user'])

    return stats


def process_order_file(input_file, output_file):

    orders_data = load_orders_from_file(input_file)

    processed_orders = process_orders(orders_data)

    stats = analyze_orders(processed_orders)

    with open(output_file, 'w', encoding='utf-8') as file:

        file.write(f'Обработано заказов: {stats["total_orders"]}\nОбщая сумма: {stats["total_sum"]} руб.\nПо статусам: {", ".join(f"{k}: {v}" for k, v in stats["by_status"].items())}\nУникальных пользователей: {len(stats["unique_users"])}')


"""main.py"""
from functions import (
    demo_imports, create_customer, build_cart, make_order_for_customer,
    summarize_orders, apply_discount_to_order, inspect_customer_wallet,
    make_random_product, display_order
)
from models import Customer, Product, Order
from helpers import logger

def demo():
    """
    Шаг 10: функция, вызывающая все функции из шагов 2-9
    """
    logger("-------------------")

    #Шаг 2. Функция, в которой демонстрируется работоспособность импортов из п. 1.
    imp = demo_imports()
    logger(f"Демо: {imp}")

    #Шаг 9.5. Создание объекта data-класса на основе передаваемых параметров (которые не являются объектов data-класса).
    artyom = create_customer(1, "Артём", balance=1000.0)
    lisa = create_customer(2, "Лиза", balance=500.0)

    #Шаг 9.2. Работа со списком из объектов data-классов.
    cart1 = build_cart(3)
    cart2 = build_cart(2)

    #Шаг 9.1. Передача объекта data-класса как параметр.
    order1 = make_order_for_customer(101, artyom, cart1)
    order2 = make_order_for_customer(102, lisa, cart2)

    #Шаг 9.3. Работа со словарём, где в качестве значения выступает объект data-класса.
    summary = summarize_orders()
    logger(f"Итог: {summary}")

    #Шаг 9.4. Модификация значений объекта data-класса.
    apply_discount_to_order(order1, 10)

    #Показываем итоговые балансы (инспекция по data-классам).
    bal_a = inspect_customer_wallet(artyom)
    bal_b = inspect_customer_wallet(lisa)
    logger(f"Баланс Артёма: {bal_a}, Баланс Лизы: {bal_b}")

    #Отображение заказа с локализацией.
    print(display_order(order1))
    print(display_order(order2))

    logger("-------------------")
    return {
        "imports_demo": imp,
        "orders": summary,
        "balances": {"Артём": float(bal_a), "Лиза": float(bal_b)}
    }

if __name__ == "__main__":
    demo()

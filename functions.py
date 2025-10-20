"""functions.py"""
#В этом файле размещены функции, соответствующие шагам 2-9 (кроме main).
from models import Customer, Product, Order  #data-классы.
from calculations import compute_tax, discounted_price, compute_shipping_weight
from storage import save_order, list_orders, register_customer
from randoms import rand_items_count, random_pick_price
from formatting import locale_currency, set_locale
from money import cents_to_decimal, apply_fee, customer_balance_after_order
from helpers import decimal_round, logger
from decimal import Decimal

def demo_imports():
    """
    Шаг 2: Функция, в которой демонстрируется работоспособность импортов из п. 1.
    """
    set_locale()
    price = random_pick_price()
    disc = discounted_price(price)
    tax = compute_tax(disc, 7.5)
    return {
        "raw_price": price,
        "discounted": disc,
        "tax": tax,
        "formatted": locale_currency(disc)
    }

def make_random_product(sku_prefix='P'):
    """
    Шаг 4: Минимум 2 функции, использующие разные методы из модуля random.
    """
    idx = rand_items_count(1000)
    price = random_pick_price()
    return Product(sku=f"{sku_prefix}{idx}", name=f"Item{idx}", price=price, weight=0.5)

def build_cart(n=None):
    """
    Доп. функция: создаёт список продуктов.
    """
    if n is None:
        n = rand_items_count(5)
    items = [make_random_product() for _ in range(n)]
    return items

def finalize_total(products):
    """
    Шаг 7: вычисляет итог заказа с Decimal, применяет fee.
    Шаг 9.5: создание объекта data-класса (Order) на основе параметров (не являющихся data-классами).
    """
    total = sum(p.price for p in products)
    dec = cents_to_decimal(int(round(total * 100)))
    dec_after_fee = apply_fee(dec, 2.5)  #снимаем 2.5% обработки
    return dec_after_fee

#Шаг 9: минимум 5 функций, работающих с data-классами
def create_customer(id, name, balance=0.0):
    """
    Шаг 9.5 и Шаг 8: Создание объекта data-класса на основе передаваемых параметров.
    """
    c = Customer(id=id, name=name, balance=balance)
    register_customer(c)
    return c

def make_order_for_customer(order_id, customer: Customer, products):
    """
    Шаг 9.1: принимает объект data-класса как параметр (customer).
    Шаг 9.2: работа со списком объектов data-классов (products).
    Шаг 9.4: модификация значений объекта data-класса (обновим customer.balance).
    Шаг 9.5: создание Order на основе передаваемых параметров.
    """
    total_dec = finalize_total(products)
    #Обновляем баланс клиента.
    new_bal = customer_balance_after_order(customer, total_dec)
    #Обновим объект data-класса.
    customer.balance = float(new_bal)
    #Создаём заказ.
    order = Order(id=order_id, customer_id=customer.id, items=products, total=float(total_dec))
    save_order(order)
    return order

def summarize_orders():
    """
    Шаг 9.2 и 9.3: работа со списком и словарём с объектами data-классов.
    """
    orders = list_orders()
    summary = {}
    for o in orders:
        summary[o.id] = {
            "customer_id": o.customer_id,
            "total": o.total,
            "count": len(o.items)
        }
    return summary

def apply_discount_to_order(order: Order, percent):
    """
    Шаг 9.4: модификация значений объекта data-класса.
    """
    for p in order.items:
        p.price = float(discounted_price(p.price))
    order.total = float(sum(p.price for p in order.items))
    save_order(order)
    return order

def inspect_customer_wallet(customer: Customer):
    """
    Пример работы с data-классом (читает поля) и util decimal_round.
    """
    bal = Decimal(customer.balance)
    return decimal_round(bal, 2)

def display_order(order: Order):
    """
    Шаг 6: использует форматирование локали для отображения total.
    """
    set_locale()
    formatted = locale_currency(order.total)
    return f"Заказ {order.id}, цена: {formatted}"

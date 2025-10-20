"""storage.py"""
#3 функции; импортирует функции из helpers.py чтобы создать цепочку (файл №6 -> №7).
from helpers import logger
from typing import Dict, List
from models import Order, Product, Customer

_db_orders: Dict[int, Order] = {}
_db_customers: Dict[int, Customer] = {}

def save_order(order: Order):
    """
    Шаг 1: функция сохраняет заказ (демонстрация работы со словарём, где значением является data-класс).
    Шаг 9.3: сохраняет объект data-класса в словарь.
    """
    _db_orders[order.id] = order
    logger(f"Заказ {order.id} сохранён.")
    return True

def list_orders():
    """
    Возвращает список объектов data-классов (Order).
    Шаг 9.2: возвращает список объектов data-классов.
    """
    return list(_db_orders.values())

def register_customer(customer: Customer):
    """
    Шаг 1: сохраняет customer.
    """
    _db_customers[customer.id] = customer
    logger(f"Покуатель {customer.id} зарегистрирован.")
    return True

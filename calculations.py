"""calculations.py"""
#В этом модуле объявлено 3 функции; импортирует функции из randoms.py (создаёт link в древе).
from randoms import rand_discount  #Импорт из файла №2 (randoms).
from math import sin, ceil, floor

def compute_tax(amount, rate):
    """
    Шаг 1: Функция 1 в файле (использует math).
    Шаг 5: Использует методы из модуля math (ceil).
    """
    raw = amount * rate / 100.0
    return ceil(raw)

def compute_shipping_weight(volume, density=1.0):
    """
    Шаг 1: Функция 2 в файле (использует math).
    Шаг 5: Использует метод floor.
    """
    weight = volume * density
    #Трансформация с использованием math.floor.
    return floor(weight)

def discounted_price(amount):
    """
    Шаг 1: Функция 3 в файле (импортирует функцию из random).
    Демонстрирует зависимость от randoms.rand_discount.
    """
    discount = rand_discount()  #Случайная скидка в %.
    taxed = amount * (100 - discount) / 100.0
    return taxed

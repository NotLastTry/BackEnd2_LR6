"""helpers.py"""
#3 функции; конец цепочки импортов (файл №7).
import math
from decimal import Decimal

def logger(msg):
    """
    Простая лог-функция.
    """
    print("[LOG]", msg)

def compute_distance(x1, y1, x2, y2):
    """
    Вспомогательная функция на math (не обязательна, но демонстрирует использование math).
    """
    return math.hypot(x2 - x1, y2 - y1)

def decimal_round(dec: Decimal, places=2):
    """
    Шаг 7: Вспомогательная функция, использующая Decimal.
    """
    q = Decimal(10) ** -places
    return dec.quantize(q)

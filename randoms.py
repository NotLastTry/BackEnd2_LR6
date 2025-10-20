"""randoms.py"""
#3 функции; импортирует функции из formatting.py (для демонстрации древовидности).
from formatting import locale_currency  #Импорт из файла №3 (formatting).
import random

def rand_discount():
    """
    Шаг 4: функция использует random.random() и random.choice() (минимум 2 метода random).
    """
    #Возвращает целую скидку в процентах: 5,10,15,20 или случайно 0-4
    if random.random() < 0.3:
        return random.choice([5, 10, 15, 20])
    else:
        return random.randint(0, 4)

def rand_items_count(max_items=10):
    """
    Шаг 4: Использует random.randint().
    """
    return random.randint(1, max_items)

def random_pick_price():
    """
    Шаг 4: Использует random.uniform().
    """
    return round(random.uniform(1.0, 500.0), 2)

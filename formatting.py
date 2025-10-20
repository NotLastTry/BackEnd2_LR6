"""formatting.py"""
#3 функции; импортирует функции из money.py (чтобы продолжить древовидность).
from money import cents_to_decimal  #Импорт из файла №4 (money).
import locale

def set_locale(loc='en_US.UTF-8'):
    """
    Утилита: установка локали.
    """
    try:
        locale.setlocale(locale.LC_ALL, loc)
    except locale.Error:
        pass
    return locale.getlocale()

def locale_currency(amount, curr='USD'):
    """
    Шаг 6: Использует модуль locale.
    Форматирование суммы в локаль (использует cents_to_decimal).
    """
    dec = cents_to_decimal(int(round(amount * 100)))
    try:
        return locale.currency(float(dec), grouping=True)
    except Exception:
        return f"{dec} {curr}"

def format_date_simple(dt):
    """
    Простая функция форматирования (не является требованием напрямую).
    """
    return dt.isoformat()

"""money.py"""
#3 функции; импортирует функции из models.py (файл №5).
from models import Customer  #Импорт из файла №5 (models).
from decimal import Decimal, getcontext
getcontext().prec = 10

def cents_to_decimal(cents):
    """
    Шаг 7: использует Decimal для представления денежной суммы.
    """
    return Decimal(cents) / Decimal(100)

def apply_fee(amount_dec, fee_percent):
    """
    Шаг 7: использует Decimal арифметику.
    """
    multiplier = (Decimal(100) - Decimal(fee_percent)) / Decimal(100)
    return (amount_dec * multiplier).quantize(Decimal('0.01'))

def customer_balance_after_order(customer: Customer, order_amount):
    """
    Необходим импорт Customer, демонстрация использования Decimal и простой логики.
    """
    bal = Decimal(customer.balance)
    new = bal - Decimal(order_amount)
    return new

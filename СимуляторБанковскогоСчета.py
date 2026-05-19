# Пропишите нужные импорты.
from datetime import datetime
from decimal import Decimal, getcontext

# Напишите код функции.
def get_monthly_payment(summ, months, percent):
    # Банк делит названную сумму на названное количество месяцев
    # и увеличивает ежемесячный платёж на оговоренный процент.
    platezh = (Decimal("1")+Decimal(f"{percent}")/Decimal("100"))*Decimal(f"{summ}")/Decimal(f"{months}")
    # Функция должна вернуть сумму ежемесячного платежа по кредиту.
    return platezh


# Вызовите функцию get_monthly_payment()
# с указанными в задании аргументами
# и распечатайте нужное сообщение.
getcontext().prec = 3
print(f"Ежемесячный платёж: {get_monthly_payment(54, 24, 9)} ВтК ")# Пропишите нужные импорты.
import datetime as d
from decimal import Decimal

DATE_FORMAT = '%Y-%m-%d'


def add(items, title, amount, expiration_date=None):
    """
    Добавляет продукт в словарь items.

    Параметры:
    - items: словарь с продуктами
    - title: название продукта (строка)
    - amount: количество продукта (Decimal)
    - expiration_date: срок годности в формате 'YYYY-MM-DD' (строка) или None
    """
    if title in items:
        if expiration_date is None:
            items[title] += [{"amount": amount, "expiration_date": None}]
        else:
            items[title] += [{"amount": amount, "expiration_date": d.datetime.date(d.datetime.strptime(expiration_date, '%Y-%m-%d'))}]
    else:
        if expiration_date is None:
            items[title] = [{"amount": amount, "expiration_date": None}]
        else:
            items[title] = [{"amount": amount, "expiration_date": d.datetime.date(d.datetime.strptime(expiration_date, '%Y-%m-%d'))}]


def add_by_note(items, note):
    """
    Добавляет продукты из текстовой записи в формате:
    'Название продукта количество дата' или 'Название продукта количество'
    Параметры:
    - items: словарь с продуктами
    - note: строка с описанием продукта
    "Колобок oxygenniy крепостью 1488 99"
    """
    data = str.split(note)
    if "-" in data[len(data)-1]:
        title = ""
        for c in range(0, len(data)-2):
            title += " "
            title += data[c]
        title = str.strip(title, " ")
        if title in items:
            items[title] += [{"amount": Decimal(data[len(data) - 2]), "expiration_date": d.datetime.date(d.datetime.strptime(data[len(data)-1], '%Y-%m-%d'))}]
        else:
            items[title] = [{"amount": Decimal(data[len(data) - 2]),
                              "expiration_date": d.datetime.date(d.datetime.strptime(data[len(data) - 1], '%Y-%m-%d'))}]
    else:
        title = ""
        for c in range(0, len(data)-1):
            title += " "
            title += data[c]
        title = str.strip(title, " ")
        if title in items:
            items[title] += [{"amount": Decimal(data[len(data) - 1]), "expiration_date": None}]
        else:
            items[title] = [{"amount": Decimal(data[len(data) - 1]),
                              "expiration_date": None}]


def find(items, needle):
    """
    Ищет продукты, название которых содержит поисковый запрос (без учёта регистра).

    Параметры:
    - items: словарь с продуктами
    - needle: поисковый запрос (строка)

    Возвращает:
    - список названий найденных продуктов
    """
    needle_low = needle.lower()
    holodilnik_copy = []
    for title in items:
        if needle_low in title.lower():
            holodilnik_copy.append(title)
    return holodilnik_copy


def amount(items, needle):
    """
    Подсчитывает общее количество продуктов, подходящих под поисковый запрос.

    Параметры:
    - items: словарь с продуктами
    - needle: поисковый запрос (строка)

    Возвращает:
    - общее количество типа Decimal
    """
    havka = find(items, needle)
    amount = Decimal("0")
    for title in havka:
        for partiya in items[title]:
            amount += partiya.get("amount")
    return amount


goods = {
    'Пельмени Универсальные': [
        # Первая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('0.5'), 'expiration_date': d.date(2023, 7, 15)},
        # Вторая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('2'), 'expiration_date': d.date(2023, 8, 1)},
    ],
    'Вода': [
        {'amount': Decimal('1.5'), 'expiration_date': None}
    ],
}

add(goods, "Вода", 99, "2026-03-27")
add(goods, "Ноги", 99, "1999-01-01")
add(goods, "Сыр", 99, "1999-01-01")

add_by_note(goods, 'Яйца Фабрики №1 4 2023-07-15')

for item in goods:
    print(item)
    print(goods[item])

print()
print(amount(goods, "Сыр"))
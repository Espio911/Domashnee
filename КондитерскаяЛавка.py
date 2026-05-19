def print_pack_report(starting_value):
    for i in range(starting_value, 0, -1):
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i} - расфасуем по 3 или по 5")
        elif i % 3 == 0:
            print(f"{i} - расфасуем по 3")
        elif i % 5 == 0:
            print(f"{i} - расфасуем по 5")
        else:
            print(i, "-", "не заказываем!")


print_pack_report(31)
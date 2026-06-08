def input_denominations() -> list[int]:
    while True:
        try:
            list_denominations = []
            denomination = 1
            while denomination != 0:
                denomination = int(input('Введите номинал монеты. Если хотите завершить ввод номиналов, введите 0: '))
                if denomination != 0:
                    list_denominations.append(denomination)
            return list_denominations
        except Exception as e:
            print(f'Ошибка: {e}')


list_denominations = input_denominations()


def input_sum() -> int:
    while True:
        try:
            s = int(input('Введите S (Сумму): '))
            return s
        except Exception as e:
            print(f'Ошибка {e}')


s = input_sum()


def min_count_coins(list_denominations: list[int], s: int):
    count = 0
    while s > 0:
        if list_denominations:
            dict_den_stock = {}
            for denomination in list_denominations:
                dict_den_stock[denomination] = s % denomination
            best_denomination = min(dict_den_stock, key=dict_den_stock.get)

            count += s // best_denomination
            s %= best_denomination
        else:
            return -1

    return count


count = min_count_coins(list_denominations, s)
print(count)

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
    # Создаём список, где dp[i] = минимальное количество монет для суммы i
    # Изначально заполняем большим числом (999999), чтобы показать "невозможно"
    ways = [999999] * (s + 1)

    # Для суммы 0 нужно 0 монет
    ways[0] = 0

    # Проходим по всем суммам от 1 до s
    for i in range(1, s + 1):
        # Пробуем каждую монету
        for coin in list_denominations:
            # Если монета не больше текущей суммы
            if coin <= i:
                # Проверяем, можно ли улучшить результат
                if ways[i - coin] + 1 < ways[i]:
                    ways[i] = ways[i - coin] + 1

    # Если для суммы s всё ещё 999999, значит размен невозможен
    if ways[s] == 999999:
        return -1
    else:
        return ways[s]


count = min_count_coins(list_denominations, s)
print(count)

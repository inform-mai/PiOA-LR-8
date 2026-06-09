def input_data():
    while True:
        try:
            n = int(input('Введите кол-во предметов (n): '))
            data_dict = {i + 1:
                             {'w': int(input(f'Введите вес предмета номер {i + 1}: ')),
                              'v': int(input(f'Введите ценность предмета номер {i + 1}: '))}
                         for i in range(n)}
            W = int(input('\nВведите вместимость рюкзака (вес): '))

            return data_dict, W
        except Exception as e:
            print(f'Ошибка: {e}')


data_dict, bp_weight = input_data()


def backpack_equipment(data_dict, bp_weight: int):
    n = len(data_dict)

    # Создаём списки весов и ценностей
    weights = [0]
    values = [0]

    for i in range(1, n + 1):
        weights.append(data_dict[i]['w'])
        values.append(data_dict[i]['v'])

    # Таблица динамического программирования
    dp = [[0] * (bp_weight + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(bp_weight + 1):
            dp[i][j] = dp[i - 1][j]
            if weights[i] <= j:
                dp[i][j] = max(dp[i][j], dp[i - 1][j - weights[i]] + values[i])

    # Восстанавливаем выбранные предметы
    selected_items = []
    current_weight = bp_weight

    for i in range(n, 0, -1):
        if dp[i][current_weight] != dp[i - 1][current_weight]:
            selected_items.append(i)
            current_weight -= weights[i]

    selected_items.reverse()

    # Считаем totals
    total_value = sum(values[i] for i in selected_items)
    total_weight = sum(weights[i] for i in selected_items)

    return selected_items, total_value, total_weight


selected_items, total_value, total_weight = backpack_equipment(data_dict, bp_weight)

print("\nЭкипировка рюкзака:")
print("№ предмета | Вес | Ценность")
print("-" * 30)

for item_num in selected_items:
    w = data_dict[item_num]['w']
    v = data_dict[item_num]['v']
    print(f"{item_num} | {w} | {v}")

print("-" * 30)
print(f"Общая ценность: {total_value}")
print(f"Общий вес: {total_weight}")

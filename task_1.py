def input_final_number():
    try:
        n = int(input('Введите число n: '))
        return n
    except Exception as e:
        print(f"Ошибка ввода числа: {e}")


n = input_final_number()


def count_routes(n):
    if n == 1:
        return 1
    elif n == 2:
        return 1
    elif n == 3:
        return 2
    else:
        try:
            # dp[i] = количество способов добраться до камня i
            list_counts = [0] * (n + 1)
            list_counts[1] = 1
            list_counts[2] = 1
            list_counts[3] = 2

            for i in range(4, n + 1):
                list_counts[i] = list_counts[i - 1] + list_counts[i - 2] + list_counts[i - 3]

            return list_counts[n]
        except Exception as e:
            print(f"Ошибка: {e}")


routes = count_routes(n)
if routes == None:
    print('Ошибка в ходе программы, кол-во маршрутов не посчитано!')
else:
    print(routes)

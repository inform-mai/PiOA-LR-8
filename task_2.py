from random import randint


def input_numbers() -> tuple[int, int, int]:
    while True:
        try:
            m, n = int(input('Введите кол-во строк: ')), int(input('Введите кол-во столбцов: '))
            max_number = int(input('Введите максимально возможное неотрицательное число в матрице: '))
            return m, n, max_number
        except Exception as e:
            print(f"Ошибка ввода числа: {e}")


m, n, max_number = input_numbers()


def create_matrix(m: int, n: int) -> list[list[int]]:
    matrix = []
    for i in range(m):
        mx = [randint(0, max_number) for j in range(n)]
        matrix.append(mx)

    return matrix


matrix = create_matrix(m, n)

print('Дана матрица:')

for row in matrix:
    print(row)


def min_sum(matrix: list[list[int]], m: int, n: int) -> int:
    # sum_matrix[i][j] — минимальная сумма пути до клетки (i, j)
    sum_matrix = [[0] * n for _ in range(m)]
    sum_matrix[0][0] = matrix[0][0]

    # Первая строка — только слева
    for j in range(1, n):
        sum_matrix[0][j] = sum_matrix[0][j - 1] + matrix[0][j]

    # Первый столбец — только сверху
    for i in range(1, m):
        sum_matrix[i][0] = sum_matrix[i - 1][0] + matrix[i][0]

    # Остальные клетки — минимум из сверху и слева
    for i in range(1, m):
        for j in range(1, n):
            sum_matrix[i][j] = matrix[i][j] + min(sum_matrix[i - 1][j], sum_matrix[i][j - 1])

    return sum_matrix[m - 1][n - 1]


total_sum = min_sum(matrix, m, n)

print(f"Минимальная сумма: {total_sum}")

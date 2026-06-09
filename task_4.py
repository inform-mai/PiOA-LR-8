def input_array() -> list[int]:
    while True:
        try:
            array = []
            number = -1
            while number != 0:
                number = int(
                    input('Введите число, которое будет в массиве. Если хотите завершить ввод, напишите 0: '))
                if number != 0:
                    array.append(number)
            return array
        except Exception as e:
            print(f'Ошибка: {e}')


array = input_array()
print(array)


def find_max_subsequence(array: list[float]) -> int:
    list_counts = []
    count = 1
    for left in range(len(array) - 2):
        left_number = array[left]
        for right in range(left + 1, len(array) - 1):
            right_number = array[right]
            if right_number > left_number:
                count += 1
                left_number = array[right]
            else:
                list_counts.append(count)
                count = 1
                break

    return max(list_counts)


max_subsequence = find_max_subsequence(array)
print(max_subsequence)

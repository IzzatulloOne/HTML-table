numbers = [999999994, 7, 1, 1000000000,9, 3,111111]

max_value = numbers[0]  # берём первый элемент как начальный максимум

for num in numbers:
    if num > max_value:
        max_value = num

print("Максимальное значение:", max_value)

def function_6(array):
    print("Сумма элементов каждой строки:")
    for row in array:
        print(sum(row))
    print("Сумма элеметов каждого столбца:")
    for col_index, col in enumerate(zip(*array)):
        print(f"Столбец {col_index}: {sum(col)}")
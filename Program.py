def function_5(array):
    for row_index, row in enumerate(array):
        for col_index, value in enumerate(row):
            if value % 5 ==0:
                print(f"Элемент {value} имеет индекс: [{row_index}][{col_index}]")
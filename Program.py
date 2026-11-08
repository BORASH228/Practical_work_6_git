




def function_3(array):
    for row_index, row in enumerate(array):
        for col_index, value in enumerate(row):
            if value < 0:
                print(f"Элемент {value} имеет индекс: [{row_index}][{col_index}]")
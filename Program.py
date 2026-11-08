def function_22(array):
    sum_of_elements = 0
    for row in array:
        for value in row:
            if value % 2 == 0:
                sum_of_elements += value
    print(f"Сумма чётных элементов массива равна: {sum_of_elements}")
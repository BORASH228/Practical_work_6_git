def function_15(array):
    last_row = array[-1].copy() 
    for i in range(len(array) - 1):
        for j in range(len(array[i])):
            array[i][j] -= last_row[j]
    print(array)
    return array

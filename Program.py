"""Программа для работы с двумерными массивами."""
import random
import sys
<<<<<<< HEAD
print("Вот здесь будет конфликт")
=======
print("Нет, здесь не будет конфликта!")
>>>>>>> develop

def function_3(array):
    """Находит и выводит индексы отрицательных элементов массива."""
    for row_index, row in enumerate(array):
        for col_index, value in enumerate(row):
            if value < 0:
                print(f"Элемент {value} имеет индекс: "
                      f"[{row_index}][{col_index}]")


def function_5(array):
    """Выводит элементы, кратные 5, и их индексы."""
    for row_index, row in enumerate(array):
        for col_index, value in enumerate(row):
            if value % 5 == 0:
                print(f"Элемент {value} имеет индекс: "
                      f"[{row_index}][{col_index}]")


def function_6(array):
    """Вычисляет сумму элементов каждой строки и каждого столбца."""
    print("Сумма элементов каждой строки:")
    for row in array:
        print(sum(row))
        
    print("Сумма элементов каждого столбца:")
    for col_index, col in enumerate(zip(*array)):
        print(f"Столбец {col_index}: {sum(col)}")


def function_22(array):
    """Находит сумму всех чётных элементов двумерного массива."""
    sum_of_elements = 0
    for row in array:
        for value in row:
            if value % 2 == 0:
                sum_of_elements += value
    print(f"Сумма чётных элементов массива равна: {sum_of_elements}")


def function_15(array):
    """Поэлементно вычитает последнюю строку из всех остальных."""
    last_row = array[-1].copy()
    for i in range(len(array) - 1):
        for j in range(len(array[i])):
            array[i][j] -= last_row[j]
    for row in array:
        print(row)
    return array


def main_menu(width=None, height=None, array=None):
    """Главное меню программы."""
    print("Выберите действие:")
    options = [
        "1. Ввод размера массива",
        "2. Создание массива",
        "3. Просмотр созданного массива",
        "4. Выполнение функций",
        "5. Выход",
    ]
    for option in options:
        print(option)

    try:
        choice = int(input())
    except ValueError:
        print("Ошибка: введите число!")
        return main_menu(width, height, array)

    if choice == 1:
        print("Введите ширину массива")
        width = int(input())
        print("Введите высоту массива")
        height = int(input())
        main_menu(width, height, array)

    elif choice == 2:
        if width is None or height is None:
            print("Сначала задайте размеры массива (пункт 1)!")
            return main_menu(width, height, array)
            
        print("Выберите действие: ")
        variants = ["1. Вручную", "2. Автоматически", "3. Назад"]
        for variant in variants:
            print(variant)
            
        variant = int(input())
        if variant == 1:
            array = []
            for k in range(height):
                row = []
                for j in range(width):
                    print(f"Введите элемент под индексом [{k}][{j}]")
                    row.append(int(input()))
                array.append(row)
            main_menu(width, height, array)
            
        elif variant == 2:
            array = [
                [random.randint(-100, 100) for _ in range(width)]
                for _ in range(height)
            ]
            main_menu(width, height, array)
            
        elif variant == 3:
            main_menu(width, height, array)

    elif choice == 3:
        if array is None:
            print("Массив еще не создан!")
        else:
            for row in array:
                print(row)
        main_menu(width, height, array)

    elif choice == 4:
        print("Выберите функцию для выполнения:")
        functions = [
            "А: Напечатать индексы отрицательных элементов массива",
            "Б: Вывести на экран элементы массива, кратные 5, и их индексы",
            "В: Вычислить сумму элементов каждого столбца и строки",
            "Г: Найти сумму всех чётных элементов двумерного массива "
            "целых чисел",
            "Д: Поэлементно вычесть последнюю строку из всех строк, "
            "кроме последней",
        ]
        for func_desc in functions:
            print(func_desc)
            
        function_choice = input().strip().lower()
        if function_choice == "а":
            function_3(array)
        elif function_choice == "б":
            function_5(array)
        elif function_choice == "в":
            function_6(array)
        elif function_choice == "г":
            function_22(array)
        elif function_choice == "д":
            function_15(array)
        else:
            main_menu(width, height, array)

    elif choice == 5:
        sys.exit()


if __name__ == "__main__":
    main_menu()

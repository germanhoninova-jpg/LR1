# импорт библиотек
import random
import time


# описание функций
def generate_matrix(rows, cols):
    """Генерация матрицы случайных чисел (O(n*m))"""
    return [[random.randint(-50, 50) for _ in range(cols)] for _ in range(rows)]


def get_nested_element(matrix, row, col):
    """Получение элемента по индексам (O(1))"""
    return matrix[row][col]


def find_min_in_nested(data):
    """Поиск минимального значения во вложенном списке (O(n))"""
    return min(item for sublist in data for item in (sublist if isinstance(sublist, list) else [sublist]))


def test_nested_operations(size):
    """Тестирование операций с вложенными списками"""
    print(f"\n{'=' * 60}")
    print(f"Тестирование для размера {size}x{size}")
    print(f"{'=' * 60}")

    # Генерация данных
    start = time.time()
    matrix = generate_matrix(size, size)
    gen_time = time.time() - start
    print(f"\n1. Сгенерирована матрица {size}x{size}")
    print(" Первые 3 строки:")
    print(matrix[:3])
    print(f" Время генерации: {gen_time:.6f} cек")

    # Тест доступа к элементу
    test_row, test_col = size // 2, size // 3
    start = time.time()
    element = get_nested_element(matrix, test_row, test_col)
    access_time = time.time() - start
    print(f"\n2. Доступ к элементу [{test_row}][{test_col}]:")
    print(f" Значение: {element}")
    print(f" Время доступа: {access_time:.6f} cек")

    # Проверка: является ли элемент минимальным в своём столбце
    column_elements = [row[test_col] for row in matrix]
    is_min_in_column = element == min(column_elements)
    print(f"   Элемент [{test_row}][{test_col}] минимальный в столбце {test_col}: {is_min_in_column}")

    # Тест поиска минимума в матрице
    start = time.time()
    min_val = find_min_in_nested(matrix)
    min_time = time.time() - start
    print(f"\n3. Поиск минимального значения в матрице:")
    print(f"    Минимальное значение: {min_val}")
    print(f"    Время поиска: {min_time:.6f} сек")

    # Создание структуры c температурой
    months = ["янв", "фев", "мар", "апр", "май", "июн",
              "июл", "авг", "сен", "окт", "ноя", "дек"]
    temps = [[m, random.randint(-30, 30)] for m in months[:size]]

    start = time.time()
    min_temp = find_min_in_nested([t[1] for t in temps])
    temp_time = time.time() - start
    print(f"\n4. Анализ температурных данных:")
    print(f"    Температуры: {temps[:3]}...")
    print(f"    Минимальная температура: {min_temp}")
    print(f"    Время поиска: {temp_time:.6f} сек")

    return {
        "gen_time": gen_time,
        "access_time": access_time,
        "min_time": min_time,
        "temp_time": temp_time
    }


# Основная программа
sizes = [10, 100, 1000]
results = []

print("Результаты тестирования операций с вложенными списками")
print("=" * 80)
print(f"{'Размер':<10} | {'Генерация':<12} | {'Доступ':<12} | {'Поиск min':<12} | {'Температуры':<12}")
print("-" * 80)

for size in sizes:
    res = test_nested_operations(size)
    results.append((size, res))
    print(f"{size:<10} | {res['gen_time']:<12.6f} | {res['access_time']:<12.6f} | "
          f"{res['min_time']:<12.6f} | {res['temp_time']:<12.6f}")

# Анализ сложности
print("\nАнализ сложности операций:")
print("- Генерация матрицы: O(n*m)")
print("- Доступ к элементу: O(1)")
print("- Поиск минимума: O(n*m)")
print("- Обработка температур: O(n)")
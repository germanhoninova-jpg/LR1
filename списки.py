import time
import random
from statistics import mode
from collections import Counter

def generate_list(n):
    return [random.randint(-50, 50) for _ in range(n)]

def filter_list(data):
    return [x for x in data if x < -10 or x > 10]

def square_pos(data):
    modified_data = data.copy()
    cnt = 0
    for i in range(0, len(modified_data)):
        if modified_data[i] > 25:
            modified_data[i] = modified_data[i] ** 2
            cnt += 1
    return modified_data, cnt

def calculate_mode(data):
    try:
        return mode(data)
    except:
        #Расчет моды если statistics.mode не работает
        counter = Counter(data)
        most_common = counter.most_common(1)
        return most_common[0][0] if most_common else None

#Тестирование с подробным выводом каждого этапа

sizes = [1000, 10000, 100000]

for n in sizes:
    print(f"\n{'='*50}")
    print(f"Тестирование для n = {n}")
    print(f"{'='*50}")

    start_total = time.time()

    # 1. Генерация списка
    start = time.time()
    original_data = generate_list(n)
    gen_time = time.time() - start
    print(f"\n1. Генерация списка:")
    print(f"   Первые 5 элементов: {original_data[:5]}")
    print(f"   Длина: {len(original_data)}, Диапазон: [{min(original_data)}, {max(original_data)}]")
    print(f"   Время: {gen_time:.5f} сек")

    # 2. Фильтрация
    start = time.time()
    filtered_data = filter_list(original_data)
    filter_time = time.time() - start
    print(f"\n2. Фильтрация:")
    print(f"   Первые 5 элементов: {filtered_data[:5]}")
    print(f"   Удалено элементов: {len(original_data) - len(filtered_data)}")
    print(f"   Осталось элементов: {len(filtered_data)}")
    print(f"   Время: {filter_time:.5f} сек")

    # 3. Замена эл-ов > 25
    start = time.time()
    squared_data, cnt = square_pos(filtered_data)
    square_time = time.time() - start
    print(f"\n3. Замена позиций > 25:")
    print(f"   Первые 5 элементов: {squared_data[:5]}")
    print(f"   Изменено элементов: {cnt}")
    print(f"   Время: {square_time:.5f} сек")

    # 4. Расчёт моды
    start = time.time()
    moda_value = calculate_mode(squared_data)
    mode_time = time.time() - start
    print(f"\n4. Поиск моды:")
    print(f"   Мода: {moda_value}")
    print(f"   Время: {mode_time:.5f} сек")

    # Итоги
    total_time = time.time() - start_total
    print(f"\nИтоговые результаты:")
    print(f"   Мода: {moda_value}")
    print(f"   Общее время выполнения: {total_time:.5f} сек")
    print(f"   Соотношение времён (ген:фильтр:квадр:мода): "
          f"{gen_time / total_time:.2f}:{filter_time / total_time:.2f}:"
          f"{square_time / total_time:.2f}:{mode_time / total_time:.2f}")
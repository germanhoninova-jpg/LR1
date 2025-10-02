import random
import time

# Вычисление гармонического среднего
def harmonic_mean(data):
    """Вычисление гармонического среднего"""
    try:
        # Фильтрация эл-ов
        non_zero_data = [x for x in data if x != 0]
        if not non_zero_data:
            return 0
        return len(non_zero_data) / sum(1/x for x in non_zero_data)
    except ZeroDivisionError:
        return 0

print("Начало выполнения программы")
print("=" * 60)

# Общее время выполнения
total_start_time = time.time()

# Генерация списка
gen_start_time = time.time()
n = 140
data = [random.randint(-75, 75) for _ in range(n)]
gen_time = time.time() - gen_start_time

print("\n1. Генерация списка:")
print(f"Длина: {len(data)}")
print(f"Первые 5 элементов: {data[:5]}")
print(f"Время выполнения: {gen_time:.6f} сек")
print()

# 1. Замена среза [35:105] на единицы
slice_start_time = time.time()
demonstration_data = data.copy()
data[35:105] = [1] * (105 - 35)
slice_time = time.time() - slice_start_time

print("2. Замена среза [35:105] на ед-цы:")
print(f"Заменяемый срез: {demonstration_data[35:105]}")
print(f"Первые 5 элементов после среза: {data[:5]}")
print(f"Элементы с 30 по 45: {data[30:46]}")
print(f"Время выполнения: {slice_time:.6f} сек")
print()

# 2. Вставка 555 после каждого кратного 9
insert_start_time = time.time()
new_data = []
insert_count = 0

for num in data:
    new_data.append(num)
    # Проверка числа на крастость и не ноль
    if num != 0 and num % 9 == 0:
        new_data.append(555)
        insert_count += 1

data = new_data
insert_time = time.time() - insert_start_time

print("3. Вставка 555 после каждого кратного 9:")
print(f"Количество вставленных элементов 555: {insert_count}")
print(f"Длина списка после вставок: {len(data)}")
print(f"Первые 15 элементов после вставок: {data[:15]}")
print(f"Время выполнения: {insert_time:.6f} сек")
print()

# 3. Добавление в конец гармонического среднего
harm_start_time = time.time()

harm_mean = harmonic_mean(data)
data.append(harm_mean)
harm_time = time.time() - harm_start_time

print("4. Добавление гармонического среднего:")
print(f"Гармоническое среднее: {harm_mean:.6f}")
print(f"Время выполнения: {harm_time:.6f} сек")

# Общее время выполнения
total_time = time.time() - total_start_time

print("\n" + "=" * 60)
print("Итоговые результаты:")
print("=" * 60)

print(f"Общее время выполнения: {total_time:.6f} сек")
print(f"Длина итогового списка: {len(data)}")
print(f"Последний элемент (гармоническое среднее): {data[-1]:.6f}")
print(f"Первые 20 элементов: {data[:20]}")
print(f"Количество единиц в срезе [35:105]: {data[35:105].count(1)}")

print("\n" + "=" * 60)
print("Сводная таблица результатов:")
print("=" * 60)
print(f"{'Размер':<10} | {'Генерация (сек)':<15} | {'Замена (сек)':<12} | {'Вставка (сек)':<12} | {'Соотношение':<10}")
print("-" * 75)

# Вычисление соотношения для текущего размера
ratio = gen_time / slice_time if slice_time > 0 else 0

print(f"{n:<10} | {gen_time:<15.6f} | {slice_time:<12.6f} | {insert_time:<12.6f} | {ratio:.2f}x")

print("\n" + "=" * 60)
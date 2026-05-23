import random
import time
import tracemalloc
import matplotlib.pyplot as plt
from collections import deque

# Налаштування

N = 100000
INSERT_COUNT = 1000

# Створення списків

array_list = []
linked_list = deque()

# Дані для графіків

operations = []

array_times = []
linked_times = []

array_memory = []
linked_memory = []

print("ПОРІВНЯННЯ ArrayList (list) та LinkedList (deque)\n")

# Заповнення списку даними

print("1. Заповнення списку даними")

# ArrayList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(N):
    array_list.append(random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

array_fill_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_fill_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB\n")

operations.append("Заповнення")
array_times.append(array_fill_time)
array_memory.append(peak / 1024)

# LinkedList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(N):
    linked_list.append(random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

linked_fill_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_fill_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB\n")

linked_times.append(linked_fill_time)
linked_memory.append(peak / 1024)

# Random Access

print("2. Random Access")

# ArrayList

start_time = time.perf_counter()

x = array_list[N // 2]

end_time = time.perf_counter()

array_random_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_random_time:.6f} мс")

operations.append("Random Access")
array_times.append(array_random_time)
array_memory.append(0)

# LinkedList

start_time = time.perf_counter()

x = list(linked_list)[N // 2]

end_time = time.perf_counter()

linked_random_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_random_time:.6f} мс\n")

linked_times.append(linked_random_time)
linked_memory.append(0)

# Sequential Access

print("3. Sequential Access")

# ArrayList

start_time = time.perf_counter()

for item in array_list:
    temp = item

end_time = time.perf_counter()

array_seq_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_seq_time:.3f} мс")

operations.append("Sequential")
array_times.append(array_seq_time)
array_memory.append(0)

# LinkedList

start_time = time.perf_counter()

for item in linked_list:
    temp = item

end_time = time.perf_counter()

linked_seq_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_seq_time:.3f} мс\n")

linked_times.append(linked_seq_time)
linked_memory.append(0)

# Вставка на початок

print("4. Вставка на початок")

# ArrayList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):
    array_list.insert(0, random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

array_begin_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_begin_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB")

operations.append("Початок")
array_times.append(array_begin_time)
array_memory.append(peak / 1024)

# LinkedList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):
    linked_list.appendleft(random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

linked_begin_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_begin_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB\n")

linked_times.append(linked_begin_time)
linked_memory.append(peak / 1024)

# Вставка в кінець

print("5. Вставка в кінець")

# ArrayList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):
    array_list.append(random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

array_end_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_end_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB")

operations.append("Кінець")
array_times.append(array_end_time)
array_memory.append(peak / 1024)

# LinkedList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):
    linked_list.append(random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

linked_end_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_end_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB\n")

linked_times.append(linked_end_time)
linked_memory.append(peak / 1024)

# Вставка в середину

print("6. Вставка в середину")

# ArrayList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):
    array_list.insert(len(array_list) // 2,
                      random.randint(0, N))

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

array_middle_time = (end_time - start_time) * 1000

print(f"ArrayList (list): {array_middle_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB")

operations.append("Середина")
array_times.append(array_middle_time)
array_memory.append(peak / 1024)

# LinkedList

tracemalloc.start()

start_time = time.perf_counter()

for i in range(INSERT_COUNT):

    temp = list(linked_list)

    temp.insert(len(temp) // 2,
                random.randint(0, N))

    linked_list = deque(temp)

end_time = time.perf_counter()

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()

linked_middle_time = (end_time - start_time) * 1000

print(f"LinkedList (deque): {linked_middle_time:.3f} мс")
print(f"Пам'ять: {peak / 1024:.2f} KB\n")

linked_times.append(linked_middle_time)
linked_memory.append(peak / 1024)

# Складність алгоритмів

print("СКЛАДНІСТЬ АЛГОРИТМІВ\n")

print("ArrayList (list):")
print("Random Access: O(1)")
print("Sequential Access: O(n)")
print("Вставка на початок: O(n)")
print("Вставка в кінець: O(1)")
print("Вставка в середину: O(n)\n")

print("LinkedList (deque):")
print("Random Access: O(n)")
print("Sequential Access: O(n)")
print("Вставка на початок: O(1)")
print("Вставка в кінець: O(1)")
print("Вставка в середину: O(n)\n")

# Графік часу

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)

plt.plot(operations,
         array_times,
         marker='o',
         label='ArrayList')

plt.plot(operations,
         linked_times,
         marker='o',
         label='LinkedList')

plt.title("Час виконання")
plt.xlabel("Операції")
plt.ylabel("Час (мс)")
plt.grid(True)
plt.legend()

# Графік пам'яті

plt.subplot(1, 2, 2)

plt.plot(operations,
         array_memory,
         marker='o',
         label='ArrayList')

plt.plot(operations,
         linked_memory,
         marker='o',
         label='LinkedList')

plt.title("Використання пам'яті")
plt.xlabel("Операції")
plt.ylabel("Пам'ять (KB)")
plt.grid(True)
plt.legend()

plt.tight_layout()

# Показ графіків

plt.show()
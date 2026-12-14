import os
import timeit

os.chdir(os.path.dirname(os.path.abspath(__file__)))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("hw-6.01")

sizes = [100, 1_000, 10_000, 100_000]
target = -1
number = 1000
repeat = 5

time_list = []
time_set = []
time_dict = []

print("Поиск элемента, которого нет в коллекции. target =", target)
print(f"timeit: number={number}, repeat={repeat}, берём минимум.")
print()

for n in sizes:
    data_list = list(range(n))
    data_set = set(range(n))
    data_dict = {i: i for i in range(n)}

    times_list = timeit.repeat(
        "target in data_list",
        globals={"target": target, "data_list": data_list},
        number=number,
        repeat=repeat,
    )
    times_set = timeit.repeat(
        "target in data_set",
        globals={"target": target, "data_set": data_set},
        number=number,
        repeat=repeat,
    )
    times_dict = timeit.repeat(
        "target in data_dict",
        globals={"target": target, "data_dict": data_dict},
        number=number,
        repeat=repeat,
    )

    best_list = min(times_list) / number * 1_000_000
    best_set = min(times_set) / number * 1_000_000
    best_dict = min(times_dict) / number * 1_000_000
    time_list.append(best_list)
    time_set.append(best_set)
    time_dict.append(best_dict)

    print(
        f"n={n:<7}  list={best_list:10.3f} мкс   "
        f"set={best_set:8.3f} мкс   "
        f"dict={best_dict:8.3f} мкс   "
        f"set быстрее list в {best_list / best_set:.1f} раз   "
        f"dict быстрее list в {best_list / best_dict:.1f} раз"
    )

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(sizes, time_list, "o-", color="crimson", linewidth=2, label="x in list  O(n)")
ax.plot(sizes, time_set, "s-", color="steelblue", linewidth=2, label="x in set  O(1)")
ax.plot(sizes, time_dict, "^-", color="seagreen", linewidth=2, label="x in dict  O(1)")
ax.set_xlabel("Размер коллекции (n)", fontsize=12)
ax.set_ylabel("Время одной проверки (мкс)", fontsize=12)
ax.set_title("Вхождение: list, set и dict, худший случай", fontsize=14, fontweight="bold")
ax.set_yscale("log")
ax.legend(fontsize=11)
ax.grid(True, which="both", alpha=0.2)
plt.tight_layout()
fig.savefig("screenshots/hw-6.01.png", dpi=150, bbox_inches="tight")
print()
print("График сохранён: screenshots/hw-6.01.png")

import timeit
import tracemalloc

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("hw-6.02")

sizes = [50_000, 200_000, 800_000]
names = ["append", "comprehension", "map+lambda"]
codes = [
    "out = []\nfor i in range(N):\n    out.append(i*i)",
    "out = [i*i for i in range(N)]",
    "out = list(map(lambda i: i*i, range(N)))",
]

times = [[], [], []]
memory = [[], [], []]

for n in sizes:
    print(f"N={n}")
    for i, code in enumerate(codes):
        measured = timeit.repeat(code, globals={"N": n}, number=1, repeat=5)
        best = min(measured)
        times[i].append(best * 1000)

        tracemalloc.start()
        exec(code, {"N": n})
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        memory[i].append(peak / 1024 / 1024)

        print(f"  {names[i]:<14} время={best*1000:8.2f} мс   память={peak / 1024 / 1024:6.2f} МБ")
    print()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
colors = ["crimson", "steelblue", "seagreen"]
markers = ["o", "s", "^"]
for i, name in enumerate(names):
    ax1.plot(sizes, times[i], markers[i] + "-", color=colors[i], linewidth=2, label=name)

ax1.set_xlabel("N")
ax1.set_ylabel("Время (мс)")
ax1.set_title("Время создания списка квадратов")
ax1.legend()
ax1.grid(True, alpha=0.3)

x = list(range(len(sizes)))
width = 0.25
for i, name in enumerate(names):
    shift = (i - 1) * width
    xs = [item + shift for item in x]
    ax2.bar(xs, memory[i], width=width, color=colors[i], label=name)

ax2.set_xticks(x)
ax2.set_xticklabels([f"N={n}" for n in sizes])
ax2.set_ylabel("Пиковая память (МБ)")
ax2.set_title("Память")
ax2.legend()
ax2.grid(True, axis="y", alpha=0.3)

plt.tight_layout()
fig.savefig("screenshots/hw-6.02.png", dpi=150, bbox_inches="tight")
print("График сохранён: screenshots/hw-6.02.png")

print()
print('Пиковая память у цикла с append, у list comprehension и у map почти одинаковая. Все три способа в конце держат один и тот же список из N целых чисел, а короткие промежуточные вызовы почти не влияют на пик. Память здесь определяется результатом, а не способом, которым список собрали.\n\nList comprehension быстрее цикла с append, потому что квадраты собираются внутри цикла на уровне C. В ручном цикле метод append вызывается N раз, и на этом теряется время.\n\nmap вместе с lambda обычно медленнее comprehension. Для каждого числа отдельно вызывается lambda, и эти вызовы дороже, чем тело comprehension.\n\nЕсли вместо списка сделать генератор (i*i for i in range(N)), пиковая память упадёт почти до константы. Числа не хранятся все сразу, а считаются по одному, когда их просят. Время полного прохода при этом останется сравнимым с обычным циклом, потому что генератор тоже идёт по элементам в Python.')

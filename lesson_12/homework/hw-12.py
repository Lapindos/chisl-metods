import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("screenshots", exist_ok=True)


def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")


def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


def report(x_nodes, y_nodes, x_test, true_fn, title):
    print(title)
    print(f"{'x':>8} | {'эталон':>12} | {'линейно':>12} | {'ошибка лин':>12} | {'Лагранж':>12} | {'ошибка Лагр':>12}")
    print("-" * 84)
    err_lin = []
    err_lag = []
    for x in x_test:
        true_val = true_fn(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        ref = float(np.interp(x, x_nodes, y_nodes))
        e_lin = abs(lin - true_val)
        e_lag = abs(lag - true_val)
        err_lin.append(e_lin)
        err_lag.append(e_lag)
        print(f"{x:8.2f} | {true_val:12.6f} | {lin:12.6f} | {e_lin:12.3e} | {lag:12.6f} | {e_lag:12.3e} | numpy {abs(lin - ref):.1e}")
    return err_lin, err_lag


print("hw-12")
print("\nЗадача 1")

x_table = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])
x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])
err_lin, err_lag = report(x_table, y_table, x_test, np.exp, "e^x, h = 0.5")
max_lin = max(err_lin)
max_lag = max(err_lag)
print(f"макс. ошибка линейная {max_lin:.3e}, Лагранж {max_lag:.3e}, отношение {max_lin / max_lag:.0f}")
print(
    "Лагранж точнее на несколько порядков: таблица снята с гладкой e^x, "
    "и многочлен использует все семь узлов. "
    f"Линейная ошибка до {max_lin:.3e}. При h = 0.5 оценка O(h^2) = O(0.25); "
    "для e^x на [0, 3] вторая производная не больше e^3 ≈ 20, "
    "грубая граница h^2/8 * 20 ≈ 0.63, и наблюдаемая ошибка того же порядка, меньше этой границы."
)

x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])
plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.exp(x_dense), "k--", lw=1, label="e^x — истина")
plt.plot(x_dense, y_linear, "b-", lw=2, label="линейная интерполяция")
plt.plot(x_dense, y_lagrange, "r-", lw=1.5, label="полином Лагранжа")
plt.plot(x_table, y_table, "ko", markersize=8, label="узлы таблицы")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 1. Интерполяция e^x")
plt.xlabel("x")
plt.ylabel("y")
plt.tight_layout()
plt.savefig("screenshots/hw-12-exp.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-12-exp.png")

print("\nЗадача 2")

x_abs = np.array([-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], dtype=float)
y_abs = np.abs(x_abs)
x_test2 = np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75])
err_lin2, err_lag2 = report(x_abs, y_abs, x_test2, np.abs, "|x| на [-2, 2]")
print(
    "На каждом отрезке между соседними узлами |x| — прямая, узлы включают 0 и стоят симметрично. "
    "Поэтому хорда линейной интерполяции совпадает с функцией, ошибка в этих точках нулевая. "
    "Полином Лагранжа степени 8 одну ломаную гладкой кривой не повторяет: "
    "в нуле производная скачет, и многочлен качается между узлами. "
    "Лагранж уместен для гладкой функции и небольшого числа узлов, не для излома."
)

x_dense = np.linspace(-2, 2, 400)
y_linear = np.array([linear_interp(x_abs, y_abs, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_abs, y_abs, x) for x in x_dense])
plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.abs(x_dense), "k--", lw=1, label="|x| — истина")
plt.plot(x_dense, y_linear, "b-", lw=2, label="линейная интерполяция")
plt.plot(x_dense, y_lagrange, "r-", lw=1.5, label="полином Лагранжа")
plt.plot(x_abs, y_abs, "ko", markersize=8, label="узлы таблицы")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 2. Интерполяция |x|")
plt.xlabel("x")
plt.ylabel("y")
plt.tight_layout()
plt.savefig("screenshots/hw-12-abs.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-12-abs.png")

print("\nЗадача 3")

hours = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], dtype=float)
temp = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8])
mask = hours != 12
x_temp = hours[mask]
y_temp = temp[mask]
true_12 = 23.1
lin_12 = linear_interp(x_temp, y_temp, 12)
lag_12 = lagrange(x_temp, y_temp, 12)
print(f"{'метод':<10} | {'значение':>10} | {'до 0.1':>8} | {'абс.':>8} | {'отн. %':>8}")
print("-" * 56)
for name, value in (("линейная", lin_12), ("Лагранж", lag_12)):
    shown = round(value, 1)
    abs_err = abs(shown - true_12)
    rel_err = abs_err / true_12 * 100
    print(f"{name:<10} | {value:10.4f} | {shown:8.1f} | {abs_err:8.1f} | {rel_err:8.2f}")

x_dense = np.linspace(0, 22, 400)
y_linear = np.array([linear_interp(x_temp, y_temp, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_temp, y_temp, x) for x in x_dense])
plt.figure(figsize=(10, 6))
plt.plot(x_dense, y_linear, "b-", lw=2, label="линейная интерполяция")
plt.plot(x_dense, y_lagrange, "r-", lw=1.5, label="полином Лагранжа")
plt.plot(x_temp, y_temp, "ko", markersize=8, label="узлы, кроме 12:00")
plt.plot([12], [lin_12], "bs", markersize=8, label="линейная в 12:00")
plt.plot([12], [lag_12], "r^", markersize=8, label="Лагранж в 12:00")
plt.plot([12], [true_12], "g*", markersize=12, label="настоящие 23.1")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 3. Температура, пропуск в 12:00")
plt.xlabel("час")
plt.ylabel("t, °C")
plt.tight_layout()
plt.savefig("screenshots/hw-12-temp.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-12-temp.png")

print(f"\n{'x':>6} | {'линейно':>10} | {'Лагранж':>10} | {'разница':>10}")
print("-" * 46)
for x in (3, 7, 13, 19):
    lin = linear_interp(x_temp, y_temp, x)
    lag = lagrange(x_temp, y_temp, x)
    print(f"{x:6.0f} | {lin:10.2f} | {lag:10.2f} | {abs(lin - lag):10.2f}")

print(
    f"В 12:00 точнее Лагранж: до одного знака {round(lag_12, 1):.1f} совпало с 23.1, "
    f"линейная дала {round(lin_12, 1):.1f}, ошибка {abs(round(lin_12, 1) - true_12):.1f} °C. "
    "Между 10:00 и 14:00 хорда даёт 22.25, это рядом, но не в запись. "
    "Суточная кривая гладкая, поэтому многочлен по 11 узлам в середине дня ещё попадает. "
    "К краям, в 3 и 19 часах, методы уже расходятся на полградуса. "
    "На 20 равномерных узлах такой многочлен обычно начинает колебаться, и пропуск им лучше не восстанавливать."
)

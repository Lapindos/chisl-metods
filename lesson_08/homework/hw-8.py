import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("hw-8")


def bisection(f, a, b, eps=1e-9, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(
            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
        )

    journal = []

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a

        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })

        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    return c, journal, "max_iter"


def print_journal(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | "
          f"{'f(c)':>14} | {'b-a':>10}")
    print("-" * 80)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
              f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | "
              f"{row['length']:>10.2e}")


here = os.path.dirname(os.path.abspath(__file__))

print("\nЗадача 1")

def f1(x):
    return x**3 - 2 * x - 5

print(f"f(2) = {f1(2)}")
print(f"f(3) = {f1(3)}")
print(f"f(2) * f(3) = {f1(2) * f1(3)}")

root1, j1, s1 = bisection(f1, 2, 3, eps=1e-6)
print_journal(j1, "f(x) = x³ − 2x − 5,  [2, 3],  ε = 1e-6")
print(f"корень: {root1:.12f},  f(root) = {f1(root1):.3e},  статус: {s1}")
print(f"итераций: {len(j1)}")
print(f"|f(корень)| < 1e-6: {abs(f1(root1)) < 1e-6}")

first = None
for row in j1:
    if row["length"] < 1e-6:
        first = row["iter"]
        break
estimate = math.log2((3 - 2) / 1e-6)
print(f"длина впервые < 1e-6 на итерации {first}")
print(f"log2(Δ0 / ε) = {estimate:.6f}")
print(f"n ≥ log2(Δ0 / ε): n ≥ {math.ceil(estimate)}")

print("\nЗадача 2")

def f2(x):
    return x**3 - 4 * x

grid = [x / 2 for x in range(-6, 7)]
print(f"{'x':>6} | {'f(x)':>12}")
print("-" * 22)
for x in grid:
    print(f"{x:6.1f} | {f2(x):12.6f}")

nonzero = [x for x in grid if f2(x) != 0]
intervals = []
for i in range(len(nonzero) - 1):
    left, right = nonzero[i], nonzero[i + 1]
    if f2(left) * f2(right) < 0:
        intervals.append((left, right))
analytic = [-2, 0, 2]

print("интервалы со сменой знака:", intervals)

print(f"\n{'интервал':<16} | {'числ.':>14} | {'аналит.':>8} | {'|Δ|':>12} | {'итераций':>8}")
print("-" * 72)
for (a, b), exact in zip(intervals, analytic):
    root, journal, status = bisection(f2, a, b, eps=1e-8)
    print_journal(journal, f"f(x) = x³ − 4x,  [{a}, {b}]")
    delta = abs(root - exact)
    print(f"[{a}, {b}] | {root:14.10f} | {exact:8} | {delta:12.3e} | {len(journal):8} | {status}")

root_all, j_all, s_all = bisection(f2, -3, 3, eps=1e-8)
print(f"бисекция на [-3, 3]: корень = {root_all:.12f}, итераций = {len(j_all)}, статус = {s_all}, f = {f2(root_all):.3e}")

xs = [-3 + i * 0.01 for i in range(601)]
ys = [f2(x) for x in xs]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(xs, ys, color="steelblue")
ax.axhline(0, color="black", linewidth=0.8)
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.set_title("f(x) = x³ − 4x")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(here, "screenshots", "hw-8-f.png"), dpi=140)
plt.close(fig)

print("\nЗадача 3")

def f3(x):
    return math.exp(x) - 3 * x

print(f"f(0) = {f3(0)}")
print(f"f(1) = {f3(1)}")
print(f"f(0) * f(1) = {f3(0) * f3(1)}")

epss = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iters = []
print(f"\n{'ε':>8} | {'итераций':>9} | {'b-a':>12} | {'|f(корень)|':>12} | {'log2(Δ0/ε)':>12}")
print("-" * 68)
for eps in epss:
    root, journal, status = bisection(f3, 0, 1, eps=eps)
    n = len(journal)
    iters.append(n)
    length = journal[-1]["length"]
    theory_n = math.log2(1 / eps)
    print(f"{eps:8.0e} | {n:9} | {length:12.3e} | {abs(f3(root)):12.3e} | {theory_n:12.4f} | {status}")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.semilogx(epss, iters, marker="o", color="steelblue")
ax.set_xlabel("ε")
ax.set_ylabel("число итераций")
ax.set_title("Бисекция: итерации от ε")
ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(here, "screenshots", "hw-8-eps.png"), dpi=140)
plt.close(fig)

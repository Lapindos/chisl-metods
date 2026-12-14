import math
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("hw-1.01")

def cond_number(x, f_value, df_value):
    return abs(x * df_value / f_value)

x1 = 1e-8
c1 = cond_number(x1, math.sqrt(x1), 1 / (2 * math.sqrt(x1)))

x2 = 1.001
c2 = cond_number(x2, math.log(x2), 1 / x2)

x3 = 1.000001
c3 = cond_number(x3, x3 - 1, 1)

x4 = math.pi / 2
c4 = cond_number(x4, math.sin(x4), math.cos(x4))

names = ["sqrt(x)", "ln(x)", "x - 1", "sin(x)"]
values = [c1, c2, c3, c4]
points = [x1, x2, x3, x4]

for name, x, c in zip(names, points, values):
    if c < 10:
        kind = "хорошо обусловлена"
    else:
        kind = "плохо обусловлена"
    print(f"{name} при x={x}: cond={c:.6g}  {kind}")

order = sorted(zip(values, names))
print("По возрастанию cond:", ", ".join(name for _, name in order))

print("hw-1.02")

a = 1 + 1e-8
b = 1
delta_a = 1e-9
f = a - b
f_new = (a + delta_a) - b
delta_f = f_new - f
cond_a = abs(a / (a - b))
relative_input = abs(delta_a / a)
relative_output = abs(delta_f / f)
predicted = cond_a * relative_input

print(f"a={a}, b={b}, f={f}")
print(f"cond по a = {cond_a:.6g}")
print(f"фактическое |Δf / f| = {relative_output:.6g}")
print(f"предсказание cond * |δa / a| = {predicted:.6g}")
print(f"Δf / δa = {delta_f / delta_a:.6g}")

import math

print("hw-1.03")

print("eps    сдвиг корня    отношение к предыдущему сдвигу")

eps_list = [1e-2, 1e-4, 1e-6]
prev_shift = None
for eps in eps_list:
    disc = 4 - 4 * (1 - eps)
    root = (2 - math.sqrt(disc)) / 2
    shift = abs(root - 1)
    if prev_shift is None:
        ratio_text = "-"
    else:
        ratio_text = f"{shift / prev_shift:.6g}"
    print(f"{eps:.0e}   {shift:.6e}   {ratio_text}")
    prev_shift = shift

import math

print("hw-1.04")

def taylor_exp(x, n=60):
    s = 1.0
    term = 1.0
    for k in range(1, n + 1):
        term = term * x / k
        s = s + term
    return s

xs = [-1, -5, -10, -15, -20]
print("x    cond    ряд Тейлора    math.exp    относ. ошибка ряда")
for x in xs:
    bad = taylor_exp(x)
    good = math.exp(x)
    err = abs(bad - good) / abs(good)
    print(f"{x:4}   {abs(x):5.1f}   {bad:.6e}   {good:.6e}   {err:.3e}")

import math

import mpmath as mp

print("hw-1.05")

mp.mp.dps = 50

def bad_root(a, b, c):
    disc = math.sqrt(b * b - 4 * a * c)
    return (-b + disc) / (2 * a)

def good_root(a, b, c):
    disc = math.sqrt(b * b - 4 * a * c)
    return 2 * c / (-b - disc)

def exact_root(b):
    a = mp.mpf(1)
    b = mp.mpf(b)
    c = mp.mpf(1)
    disc = mp.sqrt(b * b - 4 * a * c)
    return (-b + disc) / (2 * a)

def rel_err(approx, exact):
    return abs(mp.mpf(approx) - exact) / abs(exact)

print("b    ошибка плохого    ошибка хорошего")
for b in [1e4, 1e8, 1e12]:
    exact = exact_root(b)
    err_bad = rel_err(bad_root(1, b, 1), exact)
    err_good = rel_err(good_root(1, b, 1), exact)
    print(f"{b:.0e}   {float(err_bad):.6e}   {float(err_good):.6e}")

import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp

print("hw-1.06")

mp.mp.dps = 50

def bad(x):
    return (1 - math.cos(x)) / (x * x)

def good(x):
    s = math.sin(x / 2)
    return 2 * s * s / (x * x)

def exact(x):
    x = mp.mpf(x)
    return (1 - mp.cos(x)) / (x * x)

def rel_err(approx, exact_value):
    return abs(mp.mpf(approx) - exact_value) / abs(exact_value)

xs = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
err_bad = []
err_good = []
crossed = None

print("x    ошибка плохого    ошибка хорошего")
for x in xs:
    ref = exact(x)
    e_bad = float(rel_err(bad(x), ref))
    e_good = float(rel_err(good(x), ref))
    err_bad.append(e_bad)
    err_good.append(e_good)
    print(f"{x:.0e}   {e_bad:.6e}   {e_good:.6e}")
    if e_bad > 0.01 and crossed is None:
        crossed = x

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(xs, err_bad, "o-", color="crimson", label="плохо: (1 - cos x) / x^2")
ax.plot(xs, err_good, "s-", color="steelblue", label="хорошо: 2 sin(x/2)^2 / x^2")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("x")
ax.set_ylabel("Относительная ошибка")
ax.set_title("1 - cos x при малых x")
ax.legend()
ax.grid(True, which="both", alpha=0.2)
plt.tight_layout()
fig.savefig("screenshots/hw-1.06.png", dpi=150, bbox_inches="tight")
print("График сохранён: screenshots/hw-1.06.png")
if crossed is None:
    print("На этих x ошибка плохого способа ещё не превысила 1%.")
else:
    print(f"Ошибка плохого способа превышает 1% начиная с x = {crossed:.0e}.")

import math

import mpmath as mp

print("hw-1.07")

mp.mp.dps = 50

def bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)

def good(x):
    return 1 / (math.sqrt(x + 1) + math.sqrt(x))

def exact(x):
    x = mp.mpf(x)
    return mp.sqrt(x + 1) - mp.sqrt(x)

def rel_err(approx, exact_value):
    return abs(mp.mpf(approx) - exact_value) / abs(exact_value)

xs = [1e4, 1e8, 1e12, 1e14, 1e16]
err_bad = []
print("x    ошибка плохого    ошибка хорошего")
for x in xs:
    ref = exact(x)
    e_bad = float(rel_err(bad(x), ref))
    e_good = float(rel_err(good(x), ref))
    err_bad.append(e_bad)
    print(f"{x:.0e}   {e_bad:.6e}   {e_good:.6e}")

p = math.log(err_bad[-1] / err_bad[0]) / math.log(xs[-1] / xs[0])
print(f"показатель роста ошибки плохого способа ≈ {p:.2f}")

import math

import mpmath as mp

print("hw-1.08")

mp.mp.dps = 50

def rel_err(approx, exact_value):
    return abs(mp.mpf(approx) - exact_value) / abs(exact_value)

print("x    ошибка log(1+x)    ошибка log1p")
for x in [1e-2, 1e-8, 1e-12, 1e-16]:
    exact = mp.log(1 + mp.mpf(x))
    e_bad = float(rel_err(math.log(1 + x), exact))
    e_good = float(rel_err(math.log1p(x), exact))
    print(f"{x:.0e}   {e_bad:.6e}   {e_good:.6e}")

import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp

print("hw-1.09")

mp.mp.dps = 50

def rel_err(approx, exact_value):
    return abs(mp.mpf(approx) - exact_value) / abs(exact_value)

def naive_sum(n):
    s = 0.0
    k = 1
    while k <= n:
        s = s + 1.0 / k
        k = k + 1
    return s

ns = [10**5, 10**6, 10**7]
err_naive = []
err_sum = []
err_fsum = []

print("n    ошибка цикла    ошибка sum    ошибка fsum")
for n in ns:
    arr = [1.0 / k for k in range(1, n + 1)]
    exact = mp.harmonic(n)
    e1 = float(rel_err(naive_sum(n), exact))
    e2 = float(rel_err(sum(arr), exact))
    e3 = float(rel_err(math.fsum(arr), exact))
    err_naive.append(e1)
    err_sum.append(e2)
    err_fsum.append(e3)
    print(f"{n:.0e}   {e1:.6e}   {e2:.6e}   {e3:.6e}")

p = math.log(err_naive[-1] / err_naive[0]) / math.log(ns[-1] / ns[0])
print(f"ошибка наивного способа выросла примерно как n^{p:.2f}")

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ns, err_naive, "o-", color="crimson", label="цикл слева направо")
ax.plot(ns, err_sum, "s-", color="darkorange", label="sum")
ax.plot(ns, err_fsum, "^-", color="steelblue", label="math.fsum")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("n")
ax.set_ylabel("Относительная ошибка")
ax.set_title("Сумма 1/k")
ax.legend()
ax.grid(True, which="both", alpha=0.2)
plt.tight_layout()
fig.savefig("screenshots/hw-1.09.png", dpi=150, bbox_inches="tight")
print("График сохранён: screenshots/hw-1.09.png")

import math

import numpy as np
import mpmath as mp

print("hw-1.10")

mp.mp.dps = 50

def exact(x):
    x = mp.mpf(x)
    return (1 - mp.cos(x)) / (x * x)

def rel_from_exact(approx, x):
    ref = exact(x)
    return float(abs(mp.mpf(approx) - ref) / abs(ref))

def bad64(x):
    return (1 - math.cos(x)) / (x * x)

def good64(x):
    s = math.sin(x / 2)
    return 2 * s * s / (x * x)

def bad32(x):
    x = np.float32(x)
    one = np.float32(1)
    value = (one - np.cos(x)) / (x * x)
    return float(value)

print("Опыт (а). Плохой алгоритм, меняем x.")
err_a = []
xs = [1e-2, 1e-4, 1e-6, 1e-8]
for x in xs:
    err = rel_from_exact(bad64(x), x)
    err_a.append(err)
    print(f"  x={x:.0e}  ошибка={err:.6e}")
orders_a = math.log10(err_a[-1] / err_a[0])
print(f"  от первого x к последнему ошибка изменилась на {orders_a:.1f} порядков")

print("Опыт (б). x = 1e-4, меняем float32 и float64.")
x = 1e-4
err32 = rel_from_exact(bad32(x), x)
err64 = rel_from_exact(bad64(x), x)
print(f"  float32 ошибка={err32:.6e}")
print(f"  float64 ошибка={err64:.6e}")
if err64 == 0:
    print("  ошибка float64 здесь равна нулю в пределах печати")
else:
    print(f"  float32 хуже float64 в {err32 / err64:.3g} раз, это {math.log10(err32 / err64):.1f} порядков")

print("Опыт (в). x = 1e-8, меняем алгоритм.")
x = 1e-8
err_bad = rel_from_exact(bad64(x), x)
err_good = rel_from_exact(good64(x), x)
print(f"  плохой ошибка={err_bad:.6e}")
print(f"  хороший ошибка={err_good:.6e}")
print(f"  смена алгоритма меняет ошибку на {math.log10(err_bad / err_good):.1f} порядков")

import math

import numpy as np
import mpmath as mp

print("hw-1.11")

mp.mp.dps = 50
x = 1e-16
exact = mp.log(1 + mp.mpf(x))
by_math = math.log(1 + x)
by_numpy = float(np.log(1 + np.float64(x)))

print(f"x = {x}")
print(f"math.log(1 + x) = {by_math}")
print(f"numpy.log(1 + x) = {by_numpy}")
print(f"они равны через == : {by_math == by_numpy}")
print(f"эталон mpmath = {exact}")
print(f"math совпал с эталоном: {mp.almosteq(by_math, exact)}")
print(f"numpy совпал с эталоном: {mp.almosteq(by_numpy, exact)}")

import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

print("hw-1.12")

mp.mp.dps = 50
xs = np.logspace(2, 16, 8)

def bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)

def exact(x):
    x = mp.mpf(x)
    return mp.sqrt(x + 1) - mp.sqrt(x)

print("x    ошибка плохого")
errs = []
for x in xs:
    ref = exact(x)
    approx = bad(float(x))
    err = float(abs(mp.mpf(approx) - ref) / abs(ref))
    errs.append(err)
    print(f"{x:.3e}   {err:.6e}")

eps = np.finfo(float).eps
theory = eps * xs
p = math.log(errs[-1] / errs[0]) / math.log(xs[-1] / xs[0])
print(f"наклон по концам графика ≈ {p:.2f}")

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(xs, errs, "o-", color="crimson", label="факт")
ax.plot(xs, theory, "--", color="gray", label="eps * x")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("x")
ax.set_ylabel("Относительная ошибка")
ax.set_title("sqrt(x+1) - sqrt(x)")
ax.legend()
ax.grid(True, which="both", alpha=0.2)
plt.tight_layout()
fig.savefig("screenshots/hw-1.12.png", dpi=150, bbox_inches="tight")
print("График сохранён: screenshots/hw-1.12.png")

import math
import random
import sys

import numpy as np

print("hw-1.13")
print("Python", sys.version.split()[0])
print("numpy", np.__version__)

def make_data(seed):
    random.seed(seed)
    py_data = [random.random() for _ in range(10**5)]
    rng = np.random.default_rng(seed)
    np_data = rng.random(10**5)
    return py_data, np_data

def three_sums(values):
    return sum(values), math.fsum(values), float(np.sum(values))

def report(seed):
    py_data, np_data = make_data(seed)
    py_sums = three_sums(py_data)
    np_sums = three_sums(np_data)
    print(f"seed={seed}")
    print("  random.seed  sum / fsum / numpy.sum:", py_sums)
    print("  default_rng  sum / fsum / numpy.sum:", np_sums)
    print("  |sum - fsum| для random:", abs(py_sums[0] - py_sums[1]))
    print("  |sum - fsum| для rng:   ", abs(np_sums[0] - np_sums[1]))
    return py_sums, np_sums

first = report(42)
second = report(42)
third = report(43)

print("два запуска с seed=42 совпали:", first == second)
print("seed=43 дал другие суммы:", first != third)

import math

import numpy as np

print("hw-1.14")

def show(name, values):
    print(name)
    try:
        print("  sum:  ", sum(values))
    except Exception as e:
        print("  sum:  ", type(e).__name__, e)
    try:
        print("  fsum: ", math.fsum(values))
    except Exception as e:
        print("  fsum: ", type(e).__name__, e)
    try:
        print("  np.sum:", float(np.sum(values)))
    except Exception as e:
        print("  np.sum:", type(e).__name__, e)

base = [1.0, 2.0, 3.0]
show("обычные числа", base)
show("плюс очень большое 1e300", base + [1e300])
show("плюс очень маленькое 1e-300", base + [1e-300])
show("плюс ноль", base + [0.0])
show("плюс денормализованное 1e-320", base + [1e-320])
show("плюс inf", base + [float("inf")])
show("плюс nan", base + [float("nan")])
show("inf и -inf вместе", [float("inf"), float("-inf")])
show("всё сразу", [1e300, 1e-300, 0.0, 1e-320, float("inf"), float("nan")])

import math

import mpmath as mp
import numpy as np

print("hw-1.15")

mp.mp.dps = 50
xs = np.logspace(2, 16, 8)

def bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)

def good(x):
    return 1 / (math.sqrt(x + 1) + math.sqrt(x))

def exact(x):
    x = mp.mpf(x)
    return mp.sqrt(x + 1) - mp.sqrt(x)

print("x    плохой    хороший    эталон    ошибка плохого    ошибка хорошего")
for x in xs:
    x = float(x)
    ref = exact(x)
    bad_value = bad(x)
    good_value = good(x)
    err_bad = abs(mp.mpf(bad_value) - ref) / abs(ref)
    err_good = abs(mp.mpf(good_value) - ref) / abs(ref)
    print(
        f"{x:.3e}  {bad_value:.6e}  {good_value:.6e}  {float(ref):.6e}  "
        f"{float(err_bad):.3e}  {float(err_good):.3e}"
    )

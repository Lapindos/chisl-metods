import time

import numpy as np

print("hw-5.01")

def measure(fn, arr, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(arr)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_sum(arr):
    total = 0.0
    for x in arr:
        total += x
    return total

def numpy_sum(arr):
    return arr.sum()

sizes = [10**5, 10**6, 10**7]
speeds = []

for n in sizes:
    rng = np.random.default_rng(42)
    a = rng.normal(size=n)
    r_loop, t_loop = measure(loop_sum, a)
    r_numpy, t_numpy = measure(numpy_sum, a)
    speed = t_loop / t_numpy
    speeds.append(speed)
    print(f"n={n}")
    print(f"цикл:   {t_loop*1000:10.2f} мс   результат = {r_loop:.6f}")
    print(f"NumPy:  {t_numpy*1000:10.2f} мс   результат = {r_numpy:.6f}")
    print(f"ускорение: {speed:.1f}×")
    print(f"результаты совпадают: {np.isclose(r_loop, r_numpy)}")
    print()

print("n → ускорение:", end=" ")
for n, s in zip(sizes, speeds):
    print(f"{n} → {s:.1f}×", end="  ")
print()

import math
import time

import numpy as np

print("hw-5.02")

def measure(fn, arr, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(arr)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_mean_std(arr):
    s = 0.0
    s2 = 0.0
    for x in arr:
        s += x
        s2 += x * x
    n = arr.shape[0]
    mean = s / n
    var = s2 / n - mean * mean
    std = math.sqrt(var)
    return mean, std

def numpy_mean_std(arr):
    return arr.mean(), arr.std()

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
r_loop, t_loop = measure(loop_mean_std, a)
r_numpy, t_numpy = measure(numpy_mean_std, a)
print(f"цикл:   {t_loop*1000:10.2f} мс   результат = {r_loop[0]:.6f}, {r_loop[1]:.6f}")
print(f"NumPy:  {t_numpy*1000:10.2f} мс   результат = {r_numpy[0]:.6f}, {r_numpy[1]:.6f}")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.isclose(r_loop, r_numpy)}")
d_mean = abs(r_loop[0] - r_numpy[0])
d_std = abs(r_loop[1] - r_numpy[1])
print(f"|Δmean| = {d_mean:.3e}  до 1e-12: {d_mean <= 1e-12}")
print(f"|Δstd| = {d_std:.3e}  до 1e-12: {d_std <= 1e-12}")

import math
import time

import numpy as np

print("hw-5.03")

def measure(fn, arr, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(arr)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_y(arr):
    result = [0.0] * arr.shape[0]
    for i in range(arr.shape[0]):
        x = arr[i]
        result[i] = math.sin(x) + x * x
    return result

def numpy_y(arr):
    return np.sin(arr) + arr**2

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
r_loop, t_loop = measure(loop_y, a)
r_numpy, t_numpy = measure(numpy_y, a)
print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

import time

import numpy as np

print("hw-5.04")

def measure(fn, arr, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(arr)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_clip(arr):
    result = [0.0] * arr.shape[0]
    for i in range(arr.shape[0]):
        x = arr[i]
        if x < 0:
            result[i] = 0.0
        elif x > 1:
            result[i] = 1.0
        else:
            result[i] = x
    return result

def numpy_clip(arr):
    return np.clip(arr, 0, 1)

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
changed = int(np.sum((a < 0) | (a > 1)))
r_loop, t_loop = measure(loop_clip, a)
r_numpy, t_numpy = measure(numpy_clip, a)
print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print(f"элементов изменено: {changed}")

import time

import numpy as np

print("hw-5.05")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_sum_rows(mat):
    n, k = mat.shape
    result = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(k):
            s += mat[i, j]
        result[i] = s
    return result

def numpy_sum_rows(mat):
    return mat.sum(axis=1)

rng = np.random.default_rng(42)
m = rng.normal(size=(10**5, 10))
r_loop, t_loop = measure(loop_sum_rows, m)
r_numpy, t_numpy = measure(numpy_sum_rows, m)
print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

import time

import numpy as np

print("hw-5.06")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_center(mat):
    n, k = mat.shape
    means = [0.0] * k
    for j in range(k):
        s = 0.0
        for i in range(n):
            s += mat[i, j]
        means[j] = s / n
    result = []
    for i in range(n):
        row = []
        for j in range(k):
            row.append(mat[i, j] - means[j])
        result.append(row)
    return result

def numpy_center(mat):
    return mat - mat.mean(axis=0)

rng = np.random.default_rng(42)
m = rng.normal(size=(10**5, 10))
r_loop, t_loop = measure(loop_center, m)
r_numpy, t_numpy = measure(numpy_center, m)
print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

import time

import numpy as np

print("hw-5.07")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_max(arr):
    max_val = arr[0]
    max_idx = 0
    for i in range(arr.shape[0]):
        if arr[i] > max_val:
            max_val = arr[i]
            max_idx = i
    return max_val, max_idx

def numpy_max(arr):
    return arr.max(), arr.argmax()

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
r_loop, t_loop = measure(loop_max, a)
r_numpy, t_numpy = measure(numpy_max, a)
print(f"цикл:   {t_loop*1000:10.2f} мс   результат = {r_loop}")
print(f"NumPy:  {t_numpy*1000:10.2f} мс   результат = {r_numpy}")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
same_val = np.isclose(r_loop[0], r_numpy[0])
same_idx = r_loop[1] == r_numpy[1]
print(f"максимум совпадает: {same_val}")
print(f"индекс совпадает: {same_idx}")

import time
import tracemalloc

import numpy as np

print("hw-5.08")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_filter(arr):
    result = []
    for x in arr:
        if x > 0:
            result.append(x)
    return result

def numpy_filter(arr):
    return arr[arr > 0]

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
r_loop, t_loop = measure(loop_filter, a)
r_numpy, t_numpy = measure(numpy_filter, a)

tracemalloc.start()
loop_filter(a)
_, peak_loop = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
numpy_filter(a)
_, peak_numpy = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"цикл:   {t_loop*1000:10.2f} мс   сколько осталось: {len(r_loop)}")
print(f"NumPy:  {t_numpy*1000:10.2f} мс   сколько осталось: {r_numpy.size}")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print(f"пик памяти цикла:  {peak_loop / 1024 / 1024:.2f} МБ")
print(f"пик памяти NumPy:  {peak_numpy / 1024 / 1024:.2f} МБ")

import time

import numpy as np

print("hw-5.09")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_abs(arr):
    for i in range(arr.shape[0]):
        if arr[i] < 0:
            arr[i] = -arr[i]
    return arr

def numpy_abs(arr):
    arr[arr < 0] *= -1
    return arr

rng = np.random.default_rng(42)
base = rng.normal(size=10**6)
a_loop = base.copy()
a_numpy = base.copy()
r_loop, t_loop = measure(loop_abs, a_loop)
r_numpy, t_numpy = measure(numpy_abs, a_numpy)
print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print(f"отрицательных не осталось: {np.all(r_numpy >= 0)}")

import time

import numpy as np

print("hw-5.10")

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def loop_band(arr):
    result = []
    for x in arr:
        if -1 < x < 1:
            result.append(x)
    return result

def numpy_band(arr):
    return arr[(arr > -1) & (arr < 1)]

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)
r_loop, t_loop = measure(loop_band, a)
r_numpy, t_numpy = measure(numpy_band, a)
print(f"цикл:   {t_loop*1000:10.2f} мс   сколько осталось: {len(r_loop)}")
print(f"NumPy:  {t_numpy*1000:10.2f} мс   сколько осталось: {r_numpy.size}")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

try:
    print(a > -1 and a < 1)
except ValueError:
    print("a > -1 and a < 1 не работает: and не умеет сравнивать целый массив")

import time

import numpy as np

print("hw-5.11")

rng = np.random.default_rng(42)
m = rng.normal(size=(200_000, 5))

def loop_version(mat):
    n, k = mat.shape
    row_sums = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(k):
            s += mat[i, j]
        row_sums[i] = s

    col_max = [0.0] * k
    col_arg = [0] * k
    for j in range(k):
        col_max[j] = mat[0, j]
        col_arg[j] = 0
        for i in range(1, n):
            if mat[i, j] > col_max[j]:
                col_max[j] = mat[i, j]
                col_arg[j] = i
    return row_sums, col_max, col_arg

def numpy_version(mat):
    row_sums = mat.sum(axis=1)
    col_max = mat.max(axis=0)
    col_arg = mat.argmax(axis=0)
    return row_sums, col_max, col_arg

def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

r_loop, t_loop = measure(loop_version, m)
r_numpy, t_numpy = measure(numpy_version, m)

print(f"цикл:   {t_loop*1000:10.2f} мс")
print(f"NumPy:  {t_numpy*1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print()
print("суммы строк совпадают:  ", np.allclose(r_loop[0], r_numpy[0]))
print("максимумы совпадают:    ", np.allclose(r_loop[1], r_numpy[1]))
print("индексы совпадают:      ", np.array_equal(r_loop[2], r_numpy[2]))
print()
print("NumPy, максимумы по столбцам:", np.round(r_numpy[1], 4))
print("NumPy, их индексы:           ", r_numpy[2])

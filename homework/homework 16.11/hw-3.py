import numpy as np

print("hw-3.01")

a = np.arange(60).reshape(3, 4, 5)
print("shape:", a.shape)
print("ndim:", a.ndim)
print("size:", a.size)
print("dtype:", a.dtype)
print("strides:", a.strides)
print("C_CONTIGUOUS:", a.flags["C_CONTIGUOUS"])

import numpy as np

print("hw-3.02")

a = np.array([1, 2, 3, 4])
print("a =", a, "dtype", a.dtype)
print("a / 2 =", a / 2, "dtype", (a / 2).dtype)
print("a // 2 =", a // 2, "dtype", (a // 2).dtype)
print("a / 2.0 =", a / 2.0, "dtype", (a / 2.0).dtype)
print("a после деления всё ещё", a)

b = np.array([1, 2, 3], dtype=np.int8)
print("b + 127 =", b + 127, "dtype", (b + 127).dtype)

import numpy as np

print("hw-3.03")

e32 = float(np.float32(0.1)) - 0.1
e64 = float(np.float64(0.1)) - 0.1
print("float32:", repr(e32), f"{e32:.20e}")
print("float64:", repr(e64), f"{e64:.20e}")
if e64 != 0:
    print("ошибка float32 больше ошибки float64 в", abs(e32) / abs(e64), "раз")

import numpy as np

print("hw-3.04")

arrays = [
    ("zeros float64", np.zeros((2, 3), dtype=np.float64)),
    ("zeros float32", np.zeros((2, 3), dtype=np.float32)),
    ("ones int16", np.ones((2, 3), dtype=np.int16)),
    ("full uint8", np.full((2, 3), 7, dtype=np.uint8)),
]
for name, arr in arrays:
    print(name, "dtype", arr.dtype, "nbytes", arr.nbytes)

a64 = np.zeros((1000, 1000), dtype=np.float64)
a32 = np.zeros((1000, 1000), dtype=np.float32)
print("на (1000, 1000) float32 экономит байт:", a64.nbytes - a32.nbytes)

import numpy as np

print("hw-3.05")

a = np.arange(24)
shapes = [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]
current = a
for shape in shapes:
    current = current.reshape(shape)
    same = np.array_equal(a, current.ravel())
    print("shape", current.shape, "данные на месте", same, "общая память", np.shares_memory(a, current))

b = a.reshape(4, 6).T
flat = b.reshape(24)
print("после транспонирования reshape копирует:", not np.shares_memory(b, flat))

import numpy as np

print("hw-3.06")

M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()
print("flatten это копия, base is None:", f.base is None)
print("ravel.base is not None:", r.base is not None)
print("ravel делит память с M:", np.shares_memory(r, M))
print("M до правок:\n", M)
f[0] = 999
print("после f[0] = 999 M не изменился:\n", M)
r[1] = 888
print("после r[1] = 888 M изменился:\n", M)

import numpy as np

print("hw-3.07")

v = np.arange(5)
col = v[:, None]
row = v[None, :]
print("v[:, None] форма", col.shape)
print("v[None, :] форма", row.shape)
print("squeeze форма", np.squeeze(col).shape)
t = np.arange(6).reshape(2, 3).T
print("транспонирование форма", t.shape)
print(t)
table = v[:, None] + v[None, :]
print("сумма форм", table.shape)
print(table)

import numpy as np

print("hw-3.08")

A = np.arange(6).reshape(2, 3)
B = A.T
print("A\n", A)
print("B = A.T\n", B)
print("B.base is not None:", B.base is not None)
print("B делит память с A:", np.shares_memory(A, B))
print("strides A", A.strides, "strides B", B.strides)
B[0, 1] = 999
print("после B[0, 1] = 999 изменился и A:\n", A)

import numpy as np

print("hw-3.09")

A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)
print("A @ B форма", (A @ B).shape)
print(A @ B)
print("A.T @ B.T форма", (A.T @ B.T).shape)
print(A.T @ B.T)
print("A * A форма", (A * A).shape)
print(A * A)
try:
    print(A * B)
except ValueError as e:
    print("A * B ошибка:", e)

D = np.diag([1.0, 2.0, 3.0])
print("для диагональной матрицы * и @ совпали:", np.array_equal(D * D, D @ D))
print(D * D)

import numpy as np

print("hw-3.10")

M = np.arange(12).reshape(3, 4)
print(M)
print("sum axis=0", M.sum(axis=0))
print("sum axis=1", M.sum(axis=1))
print("mean axis=0", M.mean(axis=0))
print("mean axis=1", M.mean(axis=1))
print("argmax axis=0", M.argmax(axis=0))
print("argmax axis=1", M.argmax(axis=1))

by_hand = []
for j in range(M.shape[1]):
    s = 0
    for i in range(M.shape[0]):
        s = s + M[i, j]
    by_hand.append(s)
print("сумма по столбцам руками", by_hand)
print("совпало с sum(axis=0):", np.array_equal(by_hand, M.sum(axis=0)))

import numpy as np

print("hw-3.11")

rng = np.random.default_rng(42)
X = rng.normal(size=(5, 3))
m0 = X.mean(axis=0)
m0k = X.mean(axis=0, keepdims=True)
print("mean axis=0", m0.shape)
print("mean keepdims", m0k.shape)
a = X - m0
b = X - m0k
print("без keepdims", a.shape, "с keepdims", b.shape)
print("обе формы (5, 3):", a.shape == (5, 3) and b.shape == (5, 3))

s1 = X.std(axis=1)
s1k = X.std(axis=1, keepdims=True)
print("std axis=1", s1.shape, "keepdims", s1k.shape)
rows = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)
print("средние по строкам", np.round(rows.mean(axis=1), 10))
print("std по строкам", np.round(rows.std(axis=1), 10))
print("средние ≈ 0:", np.allclose(rows.mean(axis=1), 0))
print("std ≈ 1:", np.allclose(rows.std(axis=1), 1))
try:
    print((X - X.mean(axis=1)).shape)
except ValueError:
    print("X - X.mean(axis=1) без keepdims не считается: форма (5,) не подходит к (5, 3)")

import numpy as np

print("hw-3.12")

a = np.arange(10)
b = a[2:5]
print("a", a)
b[0] = 999
print("после правки среза a стал", a)
a = np.arange(10)
c = a[2:5].copy()
c[0] = 999
print("после правки копии a остался", a)

import numpy as np

print("hw-3.13")

rng = np.random.default_rng(0)
a = rng.normal(size=20)
pos = a[a > 0]
band = a[(a > -1) & (a < 1)]
picked = a[[0, 5, 10, 15]]
outliers = a[np.abs(a) > 2]
print("a > 0, сколько:", pos.size)
print("-1 < a < 1, сколько:", band.size)
print("элементы 0, 5, 10, 15:", picked)
print("выбросы |a| > 2:", outliers)

try:
    bad = a[a > 0] & (a < 1)
    print(bad)
except (ValueError, TypeError) as e:
    print("a[a > 0] & (a < 1) ошибка:", type(e).__name__)

a[a < 0] = 0
print("после зануления отрицательных:", a)

import numpy as np

print("hw-3.14")

rng = np.random.default_rng(1)
X = rng.normal(size=(100, 3))
X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
print("средние столбцов", X_norm.mean(axis=0))
print("std столбцов", X_norm.std(axis=0))
print("средние ≈ 0:", np.allclose(X_norm.mean(axis=0), 0))
print("std ≈ 1:", np.allclose(X_norm.std(axis=0), 1))

diff = X_norm[:, None, :] - X_norm[None, :, :]
D = np.sqrt((diff ** 2).sum(axis=2))
print("D.shape", D.shape)
print("диагональ ≈ 0:", np.allclose(np.diag(D), 0))
print("симметрична:", np.allclose(D, D.T))

import numpy as np

print("hw-3.15")

rng = np.random.default_rng(42)
raw = rng.normal(loc=20, scale=2, size=(30, 4))
raw[7, 2] = 100

print("1. shape", raw.shape, "dtype", raw.dtype, "size", raw.size)

mask = np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0)
print("2. выбросов:", int(mask.sum()))
print(mask)

cleaned = raw.astype(float).copy()
cleaned[mask] = np.nan
col_mean = np.nanmean(cleaned, axis=0)
cleaned = np.where(np.isnan(cleaned), col_mean, cleaned)
print("3. после замены выброса средними по столбцам:\n", np.round(cleaned, 3))

there = cleaned.T
back = there.T
print("4. туда и обратно .T, данные те же:", np.array_equal(back, cleaned))

flat = cleaned.ravel()
restored = flat.reshape(30, 4)
print("5. ravel и обратно reshape, данные те же:", np.array_equal(restored, cleaned))

print("6. средние датчиков", cleaned.mean(axis=0))
print("6. std датчиков", cleaned.std(axis=0))

norm = (cleaned - cleaned.mean(axis=0)) / cleaned.std(axis=0)
print("7. средние после нормировки", norm.mean(axis=0))
print("7. std после нормировки", norm.std(axis=0))
print("средние ≈ 0:", np.allclose(norm.mean(axis=0), 0))
print("std ≈ 1:", np.allclose(norm.std(axis=0), 1))

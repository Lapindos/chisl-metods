import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("screenshots", exist_ok=True)


def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b


def least_squares_weighted(x, y, w):
    """
    Взвешенный МНК для прямой y = a*x + b.
    Веса w_i = 1 / sigma_i^2.
    """
    sw = np.sum(w)
    swx = np.sum(w * x)
    swy = np.sum(w * y)
    swxx = np.sum(w * x * x)
    swxy = np.sum(w * x * y)
    a = (sw * swxy - swx * swy) / (sw * swxx - swx ** 2)
    b = (swy - a * swx) / sw
    return a, b


def metrics(y, y_pred):
    residuals = y - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y))
    return r2, rmse, residuals


def line_model(x, a, b):
    return a * x + b


print("hw-13")
print("\nЗадача 1")

rng = np.random.default_rng(3)
n = 25
x = rng.uniform(0, 10, n)
eps = np.empty(n)
eps[:10] = rng.normal(0, 0.5, 10)
eps[10:] = rng.normal(0, 3.0, 15)
y = 4 * x - 1 + eps

a_ols, b_ols = least_squares_linear(x, y)
coef = np.polyfit(x, y, deg=1)
popt, _ = curve_fit(line_model, x, y)
print(f"обычный МНК: y = {a_ols:.4f} x + ({b_ols:.4f})")
print(f"numpy.polyfit: y = {coef[0]:.4f} x + ({coef[1]:.4f})")
print(f"curve_fit: y = {popt[0]:.4f} x + ({popt[1]:.4f})")
print(f"совпадает с polyfit: {np.allclose([a_ols, b_ols], coef)}")
print(f"совпадает с curve_fit: {np.allclose([a_ols, b_ols], popt)}")

w = np.empty(n)
w[:10] = 1 / 0.5 ** 2
w[10:] = 1 / 3.0 ** 2
a_w, b_w = least_squares_weighted(x, y, w)
print(f"взвешенный МНК: y = {a_w:.4f} x + ({b_w:.4f})")

y_ols = a_ols * x + b_ols
y_w = a_w * x + b_w
r2_ols, rmse_ols, res_ols = metrics(y, y_ols)
r2_w, rmse_w, res_w = metrics(y, y_w)

print()
print(f"{'метод':<18} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
print("-" * 62)
print(f"{'обычный МНК':<18} | {a_ols:8.4f} | {b_ols:8.4f} | {r2_ols:8.4f} | {rmse_ols:8.4f}")
print(f"{'взвешенный МНК':<18} | {a_w:8.4f} | {b_w:8.4f} | {r2_w:8.4f} | {rmse_w:8.4f}")
print(f"{'истина':<18} | {4.0:8.4f} | {-1.0:8.4f} | {'':>8} | {'':>8}")
print(f"ошибка a обычный {abs(a_ols - 4):.4f}, взвешенный {abs(a_w - 4):.4f}")
print(f"ошибка b обычный {abs(b_ols + 1):.4f}, взвешенный {abs(b_w + 1):.4f}")
print(f"разброс остатков, первые 10 точек: обычный {np.std(res_ols[:10]):.4f}, взвешенный {np.std(res_w[:10]):.4f}")
print(f"разброс остатков, остальные 15: обычный {np.std(res_ols[10:]):.4f}, взвешенный {np.std(res_w[10:]):.4f}")

x_line = np.linspace(0, 10, 200)
plt.figure(figsize=(10, 6))
plt.scatter(x[:10], y[:10], marker="o", color="steelblue", label="точные точки, sigma=0.5")
plt.scatter(x[10:], y[10:], marker="s", color="gray", label="шумные точки, sigma=3")
plt.plot(x_line, a_ols * x_line + b_ols, "r-", lw=2, label="обычный МНК")
plt.plot(x_line, a_w * x_line + b_w, "b-", lw=2, label="взвешенный МНК")
plt.plot(x_line, 4 * x_line - 1, "g--", lw=1.5, label="истина y = 4x - 1")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 1. Обычный и взвешенный МНК")
plt.xlabel("x")
plt.ylabel("y")
plt.tight_layout()
plt.savefig("screenshots/hw-13-wls.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-13-wls.png")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].scatter(y_ols[:10], res_ols[:10], marker="o", color="steelblue", label="sigma=0.5")
axes[0].scatter(y_ols[10:], res_ols[10:], marker="s", color="gray", label="sigma=3")
axes[0].axhline(0, color="black", lw=1, linestyle="--")
axes[0].set_title("Остатки обычного МНК")
axes[0].set_xlabel("прогноз")
axes[0].set_ylabel("остаток")
axes[0].grid(True, alpha=0.3)
axes[0].legend()
axes[1].scatter(y_w[:10], res_w[:10], marker="o", color="steelblue", label="sigma=0.5")
axes[1].scatter(y_w[10:], res_w[10:], marker="s", color="gray", label="sigma=3")
axes[1].axhline(0, color="black", lw=1, linestyle="--")
axes[1].set_title("Остатки взвешенного МНК")
axes[1].set_xlabel("прогноз")
axes[1].set_ylabel("остаток")
axes[1].grid(True, alpha=0.3)
axes[1].legend()
plt.tight_layout()
fig.savefig("screenshots/hw-13-wls-res.png", dpi=120)
plt.close(fig)
print("График сохранён: screenshots/hw-13-wls-res.png")

print(
    f"На этой выборке ближе к истине обычный МНК: a = {a_ols:.4f}, b = {b_ols:.4f}. "
    f"У взвешенного a = {a_w:.4f}, b = {b_w:.4f}. "
    "Так вышло из-за случайного шума на 25 точках. "
    "Взвешенный МНК всё равно разумнее: первые 10 точек измерены точнее и получают больший вес. "
    "Разброс остатков больше у последних 15 точек, где sigma = 3. "
    "Метод предполагает, что шум у точек разный, а дисперсия каждой точки известна."
)

print("\nЗадача 2")

rng = np.random.default_rng(4)
n2 = 50
x2 = rng.uniform(-3, 3, n2)
y2_true = x2 ** 3 - 2 * x2 ** 2 + x2 + 5
y2 = y2_true + rng.normal(0, 2, n2)

print(f"{'степень':>8} | {'R^2':>8} | {'RMSE':>8} | коэффициенты")
print("-" * 78)
poly_rows = []
coefs = {}
for deg in range(1, 6):
    coef_p = np.polyfit(x2, y2, deg)
    y_pred = np.polyval(coef_p, x2)
    r2, rmse, _ = metrics(y2, y_pred)
    coefs[deg] = coef_p
    poly_rows.append((deg, r2, rmse, coef_p))
    coef_txt = ", ".join(f"{c:.3f}" for c in coef_p)
    print(f"{deg:8d} | {r2:8.4f} | {rmse:8.4f} | {coef_txt}")

print("истина для степени 3: 1, -2, 1, 5")
print("коэффициенты степени 3:", np.round(coefs[3], 4))
print("коэффициенты степени 5:", np.round(coefs[5], 4))

x_dense = np.linspace(-3, 3, 300)
plt.figure(figsize=(10, 6))
plt.scatter(x2, y2, color="steelblue", alpha=0.7, label="наблюдения")
colors = ["orange", "green", "red", "purple", "brown"]
for deg, color in zip(range(1, 6), colors):
    plt.plot(x_dense, np.polyval(coefs[deg], x_dense), color=color, lw=1.5, label=f"степень {deg}")
plt.plot(x_dense, x_dense ** 3 - 2 * x_dense ** 2 + x_dense + 5, "k--", lw=1, label="истина")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 2. Полиномы разных степеней")
plt.xlabel("x")
plt.ylabel("y")
plt.tight_layout()
plt.savefig("screenshots/hw-13-poly.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-13-poly.png")

fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))
for ax, deg in zip(axes, (1, 3, 5)):
    y_pred = np.polyval(coefs[deg], x2)
    ax.scatter(y_pred, y2 - y_pred, color="crimson", alpha=0.7)
    ax.axhline(0, color="black", lw=1, linestyle="--")
    ax.set_title(f"остатки, степень {deg}")
    ax.set_xlabel("прогноз")
    ax.set_ylabel("остаток")
    ax.grid(True, alpha=0.3)
plt.tight_layout()
fig.savefig("screenshots/hw-13-poly-res.png", dpi=120)
plt.close(fig)
print("График сохранён: screenshots/hw-13-poly-res.png")

pred5_at_4 = float(np.polyval(coefs[5], 4))
true_at_4 = 4 ** 3 - 2 * 4 ** 2 + 4 + 5
pred3_at_4 = float(np.polyval(coefs[3], 4))
print(f"прогноз в x=4: степень 5 дала {pred5_at_4:.4f}, степень 3 дала {pred3_at_4:.4f}, истина {true_at_4:.4f}")
print(
    "Адекватна степень 3: R^2 и RMSE почти как у степеней 4 и 5, "
    "коэффициенты близки к 1, -2, 1, 5, на графике остатков нет дуги. "
    "У степени 1 на остатках видна систематика. "
    "У степени 5 RMSE чуть меньше, но появляются лишние коэффициенты, это переобучение: "
    "модель начинает ловить шум. Если считать значение в x = 4 полиномом степени 5, "
    f"выйдет {pred5_at_4:.2f} вместо {true_at_4:.0f}, потому что вне отрезка высокая степень быстро уходит в сторону."
)

print("\nЗадача 3")

rng = np.random.default_rng(5)
n3 = 100
x1 = rng.uniform(0, 5, n3)
x2 = rng.uniform(0, 5, n3)
y3 = 2 * x1 + 3 * x2 + 4 + rng.normal(0, 1, n3)

X = np.column_stack([np.ones(n3), x1, x2])
beta = np.linalg.solve(X.T @ X, X.T @ y3)
beta_np = np.linalg.lstsq(X, y3, rcond=None)[0]
print("МНК:", np.round(beta, 6))
print("NumPy lstsq:", np.round(beta_np, 6))
print("совпадает:", np.allclose(beta, beta_np))

truth = np.array([4.0, 2.0, 3.0])
print()
print(f"{'коэфф.':<8} | {'МНК':>10} | {'NumPy':>10} | {'истина':>8} | {'ошибка':>8}")
print("-" * 56)
for name, b_hat, b_np, b_true in zip(("beta0", "beta1", "beta2"), beta, beta_np, truth):
    print(f"{name:<8} | {b_hat:10.4f} | {b_np:10.4f} | {b_true:8.1f} | {abs(b_hat - b_true):8.4f}")

y3_pred = X @ beta
r2_3, rmse_3, res_3 = metrics(y3, y3_pred)
print(f"R^2 = {r2_3:.4f}")
print(f"RMSE = {rmse_3:.4f}")

plt.figure(figsize=(7, 6))
plt.scatter(y3_pred, y3, color="steelblue", alpha=0.7, label="наблюдения")
lims = [min(y3_pred.min(), y3.min()), max(y3_pred.max(), y3.max())]
plt.plot(lims, lims, "k--", lw=1, label="y = прогноз")
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 3. Наблюдение и прогноз")
plt.xlabel("прогноз")
plt.ylabel("наблюдение")
plt.tight_layout()
plt.savefig("screenshots/hw-13-multi.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-13-multi.png")

plt.figure(figsize=(7, 5))
plt.scatter(y3_pred, res_3, color="crimson", alpha=0.7)
plt.axhline(0, color="black", lw=1, linestyle="--")
plt.grid(True, alpha=0.3)
plt.title("Задача 3. Остатки от прогноза")
plt.xlabel("прогноз")
plt.ylabel("остаток")
plt.tight_layout()
plt.savefig("screenshots/hw-13-multi-res.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-13-multi-res.png")

print(
    "МНК с одной переменной здесь тот же: вместо двух чисел a и b ищем три коэффициента. "
    "Формула через матрицу X остаётся той же, просто в X больше столбцов. "
    "Первый столбец из единиц нужен для свободного члена. "
    "Без него плоскость обязана пройти через ноль, и оценка сместилась бы. "
    f"Точки на графике лежат около прямой y = прогноз, R^2 = {r2_3:.4f}, RMSE = {rmse_3:.4f}."
)

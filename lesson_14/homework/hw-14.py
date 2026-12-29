import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("screenshots", exist_ok=True)


def forward_diff(y, h):
    """Правая разность: (y[i+1] - y[i]) / h."""
    res = np.full_like(y, np.nan, dtype=float)
    res[:-1] = (y[1:] - y[:-1]) / h
    return res


def backward_diff(y, h):
    """Левая разность: (y[i] - y[i-1]) / h."""
    res = np.full_like(y, np.nan, dtype=float)
    res[1:] = (y[1:] - y[:-1]) / h
    return res


def central_diff(y, h):
    """Центральная разность: (y[i+1] - y[i-1]) / (2h)."""
    res = np.full_like(y, np.nan, dtype=float)
    res[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    return res


def second_central(y, h):
    """Вторая производная: (y[i+1] - 2y[i] + y[i-1]) / h^2."""
    res = np.full_like(y, np.nan, dtype=float)
    res[1:-1] = (y[2:] - 2 * y[1:-1] + y[:-2]) / h ** 2
    return res


def mean_abs_err(approx, true):
    mask = ~np.isnan(approx)
    return float(np.mean(np.abs(approx[mask] - true[mask])))


def moving_average(y, window=3):
    res = y.copy()
    half = window // 2
    for i in range(half, len(y) - half):
        res[i] = np.mean(y[i - half:i + half + 1])
    return res


def table_for_h(h):
    t = np.arange(0.0, np.pi, h)
    y = np.sin(t)
    true = np.cos(t)
    err_fwd = mean_abs_err(forward_diff(y, h), true)
    err_bwd = mean_abs_err(backward_diff(y, h), true)
    err_cen = mean_abs_err(central_diff(y, h), true)
    return t, y, true, err_fwd, err_bwd, err_cen


print("hw-14")
print("\nЗадача 1")

h = 0.1
t, y, true, err_fwd, err_bwd, err_cen = table_for_h(h)
print(f"узлов: {len(t)}, шаг h = {h}")
print(f"{'схема':<14} | {'средняя ошибка':>16} | порядок")
print("-" * 46)
print(f"{'правая':<14} | {err_fwd:16.6e} | O(h)")
print(f"{'левая':<14} | {err_bwd:16.6e} | O(h)")
print(f"{'центральная':<14} | {err_cen:16.6e} | O(h^2)")

h2 = 0.05
_, _, _, err_fwd2, err_bwd2, err_cen2 = table_for_h(h2)
print(f"\nпри h = {h2}")
print(f"правая {err_fwd2:.6e}, уменьшилась в {err_fwd / err_fwd2:.2f} раза")
print(f"левая {err_bwd2:.6e}, уменьшилась в {err_bwd / err_bwd2:.2f} раза")
print(f"центральная {err_cen2:.6e}, уменьшилась в {err_cen / err_cen2:.2f} раза")

hs = np.array([0.2, 0.1, 0.05, 0.025])
errs_fwd = []
errs_bwd = []
errs_cen = []
print("\nошибка vs h")
print(f"{'h':>8} | {'правая':>12} | {'левая':>12} | {'центральная':>12}")
print("-" * 52)
for h_test in hs:
    _, _, _, e_f, e_b, e_c = table_for_h(h_test)
    errs_fwd.append(e_f)
    errs_bwd.append(e_b)
    errs_cen.append(e_c)
    print(f"{h_test:8.3f} | {e_f:12.6e} | {e_b:12.6e} | {e_c:12.6e}")

slope_fwd = np.polyfit(np.log(hs), np.log(errs_fwd), 1)[0]
slope_bwd = np.polyfit(np.log(hs), np.log(errs_bwd), 1)[0]
slope_cen = np.polyfit(np.log(hs), np.log(errs_cen), 1)[0]
print(f"наклон: правая {slope_fwd:.2f}, левая {slope_bwd:.2f}, центральная {slope_cen:.2f}")

plt.figure(figsize=(8, 6))
plt.loglog(hs, errs_fwd, "o-", label="правая")
plt.loglog(hs, errs_bwd, "s-", label="левая")
plt.loglog(hs, errs_cen, "^-", label="центральная")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.title("Задача 1. Ошибка производной от шага")
plt.xlabel("h")
plt.ylabel("средняя абсолютная ошибка")
plt.tight_layout()
plt.savefig("screenshots/hw-14-sin.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-14-sin.png")

print(
    f"Центральная схема точнее: при h = 0.1 ошибка {err_cen:.3e}, "
    f"у односторонних около {err_fwd:.3e}, это примерно в {err_fwd / err_cen:.0f} раз меньше. "
    "При уменьшении шага вдвое ошибка правой и левой падает примерно в 2 раза, "
    "центральной примерно в 4 раза. "
    f"Наклон на log-log графике около {slope_fwd:.1f} и {slope_cen:.1f}, это совпадает с O(h) и O(h^2). "
    "В центральной разности члены с h сокращаются, поэтому остаётся ошибка второго порядка."
)

print("\nЗадача 2")

t2 = np.arange(0.0, 4.01, 0.25)
h2m = t2[1] - t2[0]
s = 3 * t2 ** 2 - 2 * t2 + 5
v_true = 6 * t2 - 2
a_true = np.full_like(t2, 6.0)
print("таблица положений:")
print("t:", t2)
print("s:", np.round(s, 4))

v_fwd = forward_diff(s, h2m)
v_bwd = backward_diff(s, h2m)
v_cen = central_diff(s, h2m)
a_cen = second_central(s, h2m)

print("\nскорость без шума")
print(f"{'t':>6} | {'истина':>8} | {'правая':>8} | {'левая':>8} | {'центр':>8}")
print("-" * 50)
for i in range(len(t2)):
    def fmt(val):
        return "   -   " if np.isnan(val) else f"{val:8.3f}"
    print(f"{t2[i]:6.2f} | {v_true[i]:8.3f} | {fmt(v_fwd[i])} | {fmt(v_bwd[i])} | {fmt(v_cen[i])}")

print(
    f"средняя ошибка скорости: правая {mean_abs_err(v_fwd, v_true):.4f}, "
    f"левая {mean_abs_err(v_bwd, v_true):.4f}, центральная {mean_abs_err(v_cen, v_true):.4f}"
)
print(f"средняя ошибка ускорения без шума: {mean_abs_err(a_cen, a_true):.4e}")

rng = np.random.default_rng(42)
s_noisy = s + rng.normal(0, 0.05, size=len(s))
v_noisy = central_diff(s_noisy, h2m)
a_noisy = second_central(s_noisy, h2m)
err_v_clean = mean_abs_err(v_cen, v_true)
err_a_clean = mean_abs_err(a_cen, a_true)
err_v_noisy = mean_abs_err(v_noisy, v_true)
err_a_noisy = mean_abs_err(a_noisy, a_true)

print()
print(f"{'величина':<28} | {'без шума':>12} | {'с шумом':>12}")
print("-" * 60)
print(f"{'скорость, центр. разность':<28} | {err_v_clean:12.4e} | {err_v_noisy:12.4e}")
print(f"{'ускорение, вторая разность':<28} | {err_a_clean:12.4e} | {err_a_noisy:12.4e}")

s_smooth = moving_average(s_noisy, window=3)
v_smooth = central_diff(s_smooth, h2m)
a_smooth = second_central(s_smooth, h2m)
err_v_smooth = mean_abs_err(v_smooth, v_true)
err_a_smooth = mean_abs_err(a_smooth, a_true)
print(f"после сглаживания ошибка скорости {err_v_smooth:.4e}, ускорения {err_a_smooth:.4e}")
print(f"оценка шума скорости sigma/h = {0.05 / h2m:.3f}, ускорения sigma/h^2 = {0.05 / h2m ** 2:.3f}")

fig, axes = plt.subplots(3, 1, figsize=(10, 11))
axes[0].plot(t2, s, "o-", color="steelblue", label="чистое")
axes[0].plot(t2, s_noisy, "s", color="gray", label="с шумом")
axes[0].plot(t2, s_smooth, "^-", color="green", label="после сглаживания")
axes[0].set_ylabel("s(t)")
axes[0].set_title("Задача 2. Положение, скорость, ускорение")
axes[0].grid(True, alpha=0.3)
axes[0].legend()
axes[1].plot(t2, v_true, "k--", lw=1, label="истина")
axes[1].plot(t2, v_cen, "o", color="steelblue", label="без шума")
axes[1].plot(t2, v_noisy, "s", color="gray", label="с шумом")
axes[1].plot(t2, v_smooth, "^", color="green", label="после сглаживания")
axes[1].set_ylabel("v(t)")
axes[1].grid(True, alpha=0.3)
axes[1].legend()
axes[2].plot(t2, a_true, "k--", lw=1, label="истина a = 6")
axes[2].plot(t2, a_cen, "o", color="steelblue", label="без шума")
axes[2].plot(t2, a_noisy, "s", color="gray", label="с шумом")
axes[2].plot(t2, a_smooth, "^", color="green", label="после сглаживания")
axes[2].set_xlabel("t")
axes[2].set_ylabel("a(t)")
axes[2].grid(True, alpha=0.3)
axes[2].legend()
plt.tight_layout()
fig.savefig("screenshots/hw-14-motion.png", dpi=120)
plt.close(fig)
print("График сохранён: screenshots/hw-14-motion.png")

print(
    f"Без шума центральная скорость и вторая разность почти точные: ошибка скорости {err_v_clean:.1e}, "
    f"ускорения {err_a_clean:.1e}. После шума ошибка скорости стала {err_v_noisy:.3f}, "
    f"ускорения {err_a_noisy:.3f}. Ускорение страдает сильнее, потому что шум делится на h^2, а не на h. "
    f"Сглаживание окном 3 снизило ошибку ускорения до {err_a_smooth:.3f}. "
    "Шаг 0.25 уже мелкий для такого шума: ошибка ускорения порядка sigma/h^2 около 0.8. "
    "Для ускорения лучше не уменьшать шаг дальше, сначала сгладить данные."
)

print("\nЗадача 3")

hours = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], dtype=float)
temp = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8])
h3 = 2.0
print("час | T")
for hour, value in zip(hours, temp):
    print(f"{hour:3.0f} | {value:4.1f}")

d_fwd = forward_diff(temp, h3)
d_bwd = backward_diff(temp, h3)
d_cen = central_diff(temp, h3)
acc = second_central(temp, h3)

print("\nскорость изменения температуры")
print(f"{'час':>5} | {'правая':>8} | {'левая':>8} | {'центр':>8} | {'ускорение':>10}")
print("-" * 52)
for i in range(len(hours)):
    def fmt(val):
        return "   -   " if np.isnan(val) else f"{val:8.3f}"
    print(f"{hours[i]:5.0f} | {fmt(d_fwd[i])} | {fmt(d_bwd[i])} | {fmt(d_cen[i])} | {fmt(acc[i]):>10}")

# для сравнения берём центральную внутри и одностороннюю на краях
speed = d_cen.copy()
speed[0] = d_fwd[0]
speed[-1] = d_bwd[-1]
i_rise = int(np.argmax(speed))
i_fall = int(np.argmin(speed))
i_max = int(np.argmax(temp))
print(f"быстрее всего растёт в {hours[i_rise]:.0f} ч, скорость {speed[i_rise]:.3f} град/ч")
print(f"быстрее всего падает в {hours[i_fall]:.0f} ч, скорость {speed[i_fall]:.3f} град/ч")
print(f"максимум температуры в {hours[i_max]:.0f} ч, T = {temp[i_max]:.1f}")

sign_change = None
for i in range(1, len(acc) - 2):
    if np.isnan(acc[i]) or np.isnan(acc[i + 1]):
        continue
    if acc[i] == 0 or acc[i] * acc[i + 1] < 0:
        sign_change = (hours[i], hours[i + 1], acc[i], acc[i + 1])
        break
if sign_change:
    print(
        f"ускорение меняет знак между {sign_change[0]:.0f} и {sign_change[1]:.0f} ч: "
        f"{sign_change[2]:.3f} и {sign_change[3]:.3f}"
    )

sigma = 0.2
print(f"оценка погрешности скорости sigma/h = {sigma / h3:.3f}")
print(f"оценка погрешности ускорения sigma/h^2 = {sigma / h3 ** 2:.3f}")
print(f"разброс ускорения по таблице: min {np.nanmin(acc):.3f}, max {np.nanmax(acc):.3f}")

fig, axes = plt.subplots(2, 1, figsize=(10, 8))
axes[0].plot(hours, temp, "ko-", label="T(t)")
axes[0].set_ylabel("T, C")
axes[0].grid(True, alpha=0.3)
axes[0].legend()
axes[1].plot(hours, d_fwd, "g^", label="правая")
axes[1].plot(hours, d_bwd, "bv", label="левая")
axes[1].plot(hours, d_cen, "ro", label="центральная")
axes[1].axhline(0, color="black", lw=1, linestyle="--")
axes[1].set_xlabel("час")
axes[1].set_ylabel("dT/dt")
axes[1].grid(True, alpha=0.3)
axes[1].legend()
plt.tight_layout()
fig.savefig("screenshots/hw-14-temp.png", dpi=120)
plt.close(fig)
print("График сохранён: screenshots/hw-14-temp.png")

plt.figure(figsize=(8, 5))
plt.plot(hours, acc, "o-", color="purple")
plt.axhline(0, color="black", lw=1, linestyle="--")
plt.grid(True, alpha=0.3)
plt.title("Задача 3. Ускорение температуры")
plt.xlabel("час")
plt.ylabel("d2T/dt2")
plt.tight_layout()
plt.savefig("screenshots/hw-14-temp-acc.png", dpi=120)
plt.close()
print("График сохранён: screenshots/hw-14-temp-acc.png")

print(
    "Температура выглядит гладкой, а ускорение прыгает, потому что вторая разность делит на h^2 "
    f"и ошибка измерения 0.2 даёт уже около {sigma / h3 ** 2:.3f} по ускорению. "
    "На шаге 2 часа это сравнимо с самим изменением ускорения. "
    "Чтобы оценка была спокойнее, можно сгладить ряд или считать только первую производную. "
    "Ускорение как метрика для такой редкой таблицы слабое: шум в нём слишком большой."
)

import math
import os
from decimal import Decimal, getcontext

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

print("hw-2")
print("Абсолютная и относительная погрешность. Округление и накопление ошибки")
print()


def absolute_error(approx, exact):
    return abs(approx - exact)


def relative_error(approx, exact):
    if exact == 0:
        return float("inf")
    return abs(approx - exact) / abs(exact)


# ── Задача 1 ───────────────────────────────────────────────
print("Задача 1. Ручной счёт")

pairs = [
    ("π", 3.14, math.pi),
    ("e", 2.718, math.e),
    ("g", 9.8, 9.81),
    ("1/3", 0.333, 1 / 3),
]

rows = []
for name, approx, exact in pairs:
    delta = absolute_error(approx, exact)
    rel = relative_error(approx, exact) * 100
    rows.append((name, approx, exact, delta, rel))
    print(f"  {name}: x={approx}, x*={exact:.10g}")
    print(f"    Δx = {delta:.6e}    δx = {rel:.6f} %")

by_abs = sorted(rows, key=lambda row: row[3])
by_rel = sorted(rows, key=lambda row: row[4])
print("  по качеству Δx (меньше — лучше):", ", ".join(row[0] for row in by_abs))
print("  по качеству δx (меньше — лучше):", ", ".join(row[0] for row in by_rel))
print(
    "  Вывод: порядок по Δx и по δx не совпадает. Абсолютная ошибка измеряется"
    " в единицах величины, поэтому 0.01 у g выглядит крупнее, чем 0.0016 у π."
    " Относительная ошибка делит на само значение, и приближение π оказывается"
    " лучше, чем 0.333 к 1/3, хотя их абсолютные ошибки близки по масштабу."
)
print()


# ── Задача 2 ───────────────────────────────────────────────
print("Задача 2. Сравнение несопоставимых величин")

bridge_x, bridge_exact = 1247, 1250
bolt_x, bolt_exact = 9.7, 10.0
bridge_delta = absolute_error(bridge_x, bridge_exact)
bolt_delta = absolute_error(bolt_x, bolt_exact)
bridge_rel = relative_error(bridge_x, bridge_exact) * 100
bolt_rel = relative_error(bolt_x, bolt_exact) * 100

print(f"  мост:  Δx = {bridge_delta:.0f} м,   δx = {bridge_rel:.4f} %")
print(f"  болт:  Δx = {bolt_delta:.1f} мм,  δx = {bolt_rel:.4f} %")
print(
    "  Вывод: по абсолютной погрешности «сильнее» ошибся тот, кто мерил мост"
    " (3 м против 0.3 мм), но сравнивать метры и миллиметры бессмысленно."
    " По относительной погрешности хуже измерен болт: 3% против 0.24%."
    " Качество измерения показывает δx, а Δx годится только для порога в своих единицах."
)
print()


# ── Задача 3 ───────────────────────────────────────────────
print("Задача 3. Функция relative_error")

print(f"  relative_error(1, 0) = {relative_error(1, 0)}")
for name, approx, exact, _, _ in rows:
    print(f"  {name}: {relative_error(approx, exact):.6e}")
print(
    "  Вывод: функция совпадает с ручным счётом задачи 1. При exact = 0"
    " деление не выполняется, возвращается inf, и программа не падает."
)
print()


# ── Задача 4 ───────────────────────────────────────────────
print("Задача 4. Оценка точного значения")

x = 47.3
rel_max = 0.001
# |x - x*| / |x*| <= 0.001, x* > 0
low = x / (1 + rel_max)
high = x / (1 - rel_max)
print(f"  x = {x}, δx <= 0.1%")
print(f"  x* ∈ [{low:.6f}, {high:.6f}]")
print(f"  с разумными значащими цифрами: [{low:.3f}, {high:.3f}]")
print(
    "  Вывод: точное значение лежит примерно в [47.253, 47.347]."
    " Ширина интервала около 0.09, поэтому сотые и тысячные у границ уже"
    " на грани надёжности: честно оставить три знака после запятой."
)
print()


# ── Задача 5 ───────────────────────────────────────────────
print("Задача 5. Порог по абсолютной и относительной ошибке")

limit = 0.3 / 0.005
print(f"  |T| * 0.005 <= 0.3  =>  |T| <= {limit:.0f} °C")
for temp in (20, 60, 100):
    delta_b = abs(temp) * 0.005
    better = "B точнее" if delta_b < 0.3 else "A не хуже"
    print(f"  T = {temp:3d} °C: ΔB = {delta_b:.3f} °C  ({better})")
print(
    "  Вывод: датчик B точнее в смысле Δ <= 0.3 °C, пока |T| <= 60 °C."
    " Одна и та же относительная ошибка 0.5% при маленькой температуре"
    " даёт доли градуса, а при большой — уже больше фиксированных 0.3 °C датчика A."
    " Поэтому выбор датчика зависит от диапазона, а не от «процента вообще»."
)
print()


# ── Задача 6 ───────────────────────────────────────────────
print("Задача 6. Значащие цифры")

records = [
    ("0.004520", 4, "4.520e-3", "ведущие нули не считаются, нуль справа после запятой — считается"),
    ("1200", None, "1.2e3 … 1.200e3", "нули справа без запятой неоднозначны: от 2 до 4 цифр"),
    ("1.200", 4, "1.200e0", "нули справа после запятой значащие"),
    ("10.03", 4, "1.003e1", "нуль между цифрами значащий"),
    ("0.03050", 4, "3.050e-2", "ведущий нуль не считается, хвостовые после запятой — да"),
    ("250000", None, "2.5e5 … 2.50000e5", "целые хвостовые нули без запятой неоднозначны: от 2 до 6"),
]
for text, count, sci, why in records:
    shown = "неоднозначно" if count is None else str(count)
    print(f"  {text:>10}  цифр: {shown:<13}  {sci:<22}  {why}")
print(
    "  Вывод: без экспоненты неоднозначны 1200 и 250000: нули справа могут быть"
    " и значащими, и просто заполнителями разряда. Запись 1.200e3 сразу говорит,"
    " что значащих цифр четыре, а 1.2e3 — что две."
)
print()


# ── Задача 7 ───────────────────────────────────────────────
print("Задача 7. Честная запись результата")

measured = 4.738291
delta = 0.02
honest = round(measured, 2)
print(f"  измерение {measured}, Δ = {delta}")
print(f"  честная запись: {honest:.2f} ± {delta}")
print("  значащих цифр осталось: 3")
print(
    "  Вывод: погрешность 0.02 живёт в разряде сотых, поэтому цифры после сотых"
    " не несут информации. Запись 4.738291 ± 0.02 притворяется, что известны"
    " миллионные, хотя уже сотые гуляют на ±2. Это ложная точность."
)
print()


# ── Задача 8 ───────────────────────────────────────────────
print("Задача 8. Banker's rounding")

samples = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
print("  round():", [round(value) for value in samples])

rng = np.random.default_rng(42)
ks = rng.integers(0, 10, size=10**6)
bank_shift = np.where(ks % 2 == 0, -0.5, 0.5).sum()
up_shift = 0.5 * ks.size
print(f"  сдвиг banker's rounding на 10^6 чисел: {bank_shift:.1f}")
print(f"  сдвиг «всегда вверх» на 10^6 чисел:    {up_shift:.1f}")
print(
    "  Вывод: round() в Python 3 при ровной половине идёт к чётному, а не «всегда вверх»:"
    " 0.5 → 0, 1.5 → 2, 2.5 → 2. Ошибки +0.5 и −0.5 почти гасят друг друга"
    f" (остаток {bank_shift:.0f} из-за неравного числа чётных и нечётных k)."
    " Правило «0.5 всегда вверх» сдвигает ту же сумму ровно на 500 000."
    " В финансах это уже не шум, а систематическая накрутка."
)
print()


# ── Задача 9 ───────────────────────────────────────────────
print("Задача 9. Промежуточное округление")

terms = [1 / k for k in range(1, 101)]
reference = math.fsum(terms)
plain = 0.0
for term in terms:
    plain += term
rounded = 0.0
for term in terms:
    rounded += round(term, 3)
plain_delta = absolute_error(plain, reference)
rounded_delta = absolute_error(rounded, reference)
plain_rel = relative_error(plain, reference)
rounded_rel = relative_error(rounded, reference)

print(f"  эталон fsum:          {reference:.16f}")
print(f"  (а) без округления:   {plain:.16f}   ΔS = {plain_delta:.3e}   δS = {plain_rel:.3e}")
print(f"  (б) до 3 знаков:      {rounded:.16f}   ΔS = {rounded_delta:.3e}   δS = {rounded_rel:.3e}")
if plain_delta == 0:
    print("  ошибка (а) относительно fsum равна 0, сравнивать «во сколько раз» не с чем")
else:
    print(f"  ошибка (б) больше в {rounded_delta / plain_delta:.3e} раз")
print(
    "  Вывод: на сумме из 100 слагаемых обычный float ещё совпал с math.fsum."
    " Округление каждого слагаемого до тысячных сдвинуло сумму на 1.4·10⁻³:"
    " это вся видимая ошибка, и появилась она не из-за float, а из-за раннего округления."
    " Округлять нужно один раз, в самом конце."
)
print()


# ── Задача 10 ──────────────────────────────────────────────
print("Задача 10. 0.1 + 0.2")

total = 0.1 + 0.2
delta = absolute_error(total, 0.3)
rel = relative_error(total, 0.3)
print(f"  0.1 + 0.2 = {total!r}")
print(f"  == 0.3: {total == 0.3}")
print(f"  math.isclose: {math.isclose(total, 0.3)}")
print(f"  Δ = {delta:.3e}    δ = {rel:.3e}")
print(
    "  Вывод: 0.1 в двоичной системе — бесконечная дробь, как 1/3 в десятичной."
    " В мантиссу float помещается только конечный кусок, поэтому 0.1 и 0.2"
    " хранятся чуть неточно, и их сумма не равна ровно 0.3. isclose это прощает, == — нет."
)
print()


# ── Задача 11 ──────────────────────────────────────────────
print("Задача 11. Катастрофическая потеря точности")

left = 1 + 1e-15
right = 1.0
diff = left - right
expected = 1e-15
diff_rel = relative_error(diff, expected)
print(f"  (1 + 1e-15) - 1 = {diff:.16e}")
print(f"  ожидали           {expected:.16e}")
print(f"  δ результата = {diff_rel:.6f}  ({diff_rel * 100:.2f} %)")

a, b, c = 1.0, 1e8, 1.0
disc = b * b - 4 * a * c
sqrt_disc = math.sqrt(disc)
naive_near = (-b + sqrt_disc) / (2 * a)
naive_far = (-b - sqrt_disc) / (2 * a)
stable_far = naive_far
stable_near = c / (a * stable_far)

getcontext().prec = 50
dec_a, dec_b, dec_c = Decimal(1), Decimal(10) ** 8, Decimal(1)
dec_disc = dec_b * dec_b - 4 * dec_a * dec_c
ref_far = (-dec_b - dec_disc.sqrt()) / (2 * dec_a)
ref_near = dec_c / (dec_a * ref_far)

print(f"  корень около -1e8, наивный:     {naive_far:.16e}")
print(f"  корень около -1e8, эталон:      {float(ref_far):.16e}")
print(f"  меньший по модулю, наивный:     {naive_near:.16e}")
print(f"  меньший по модулю, устойчивый:  {stable_near:.16e}")
print(f"  меньший по модулю, эталон:      {ref_near}")
print(f"  δ наивного:    {relative_error(naive_near, float(ref_near)):.6e}")
print(f"  δ устойчивого: {relative_error(stable_near, float(ref_near)):.6e}")
print(
    "  Вывод: вычитание 1 и 1+1e-15 съедает старшие разряды, относительная ошибка"
    " разности около 11%. В уравнении x² + 10⁸x + 1 = 0 оба корня отрицательные,"
    " и портится меньший по модулю: -b + sqrt(b²-4ac) вычитает два близких числа."
    " Корень через c/(a·x) эту разность не считает: относительная ошибка падает с 25% до нуля в float."
)
print()


# ── Задача 12 ──────────────────────────────────────────────
print("Задача 12. Накопление в цикле")

arr = [0.1] * 1_000_000
exact_sum = 1e5

loop_total = 0.0
for value in arr:
    loop_total += value
builtin_total = sum(arr)
fsum_total = math.fsum(arr)

print(f"  {'способ':<16} {'сумма':<22} {'Δ':<14} {'δ'}")
for name, value in (
    ("цикл", loop_total),
    ("sum", builtin_total),
    ("math.fsum", fsum_total),
):
    delta = absolute_error(value, exact_sum)
    rel = relative_error(value, exact_sum)
    print(f"  {name:<16} {value:<22.16f} {delta:<14.6e} {rel:.6e}")

loop_delta = absolute_error(loop_total, exact_sum)
print(
    f"  Вывод: наивный цикл промахнулся на {loop_delta:.3e}."
    " sum и math.fsum на этом массиве попали в эталон 100000 ровно,"
    " так что их абсолютная ошибка меньше ошибки цикла на всю эту величину."
    " Для одинаковых слагаемых выигрыш даёт аккуратное суммирование, а не формула ряда."
)
print()


# ── Задача 13 ──────────────────────────────────────────────
print("Задача 13. Порядок суммирования")

n_half = 500_000
small = [1e-10] * n_half
large = [1e6] * n_half
small_then_large = 0.0
for value in small + large:
    small_then_large += value
large_then_small = 0.0
for value in large + small:
    large_then_small += value
reference_sum = math.fsum(small + large)

print(f"  эталон fsum:              {reference_sum:.10f}")
print(
    f"  сначала маленькие:         {small_then_large:.10f}"
    f"   Δ = {absolute_error(small_then_large, reference_sum):.6e}"
)
print(
    f"  сначала большие:           {large_then_small:.10f}"
    f"   Δ = {absolute_error(large_then_small, reference_sum):.6e}"
)
print(
    "  Вывод: 5·10⁵ слагаемых по 1e-10 собираются в 5·10⁻⁵. У суммы порядка 5·10¹¹"
    " шаг последнего разряда около 6·10⁻⁵, поэтому эта кучка ещё занимает один бит."
    " Если прибавлять 1e-10 по одному к уже большим числам, каждое меньше половины"
    " этого шага и пропадает: отсюда разница 6·10⁻⁵. Сначала маленькие — точнее."
)
print()


# ── Задача 14 ──────────────────────────────────────────────
print("Задача 14. Детектор накопления погрешности")

getcontext().prec = 50
x = 1.0
exact = Decimal(1)
factor = Decimal("1.0001")
errors = []
marks = {1e-9: None, 1e-6: None, 1e-3: None}
exp_errors = []
for step in range(1, 10_001):
    x *= 1.0001
    exact *= factor
    rel = float(abs(Decimal(x) - exact) / exact)
    exp_ref = math.exp(step * math.log(1.0001))
    exp_rel = abs(x - exp_ref) / exp_ref
    errors.append(rel)
    exp_errors.append(exp_rel)
    for level in marks:
        if marks[level] is None and rel > level:
            marks[level] = step

final_exact = float(exact)
exp_final = math.exp(10000 * math.log(1.0001))
print(f"  x после 10000 шагов: {x:.16f}")
print(f"  Decimal-эталон:      {final_exact:.16f}")
print(f"  math.exp:            {exp_final:.16f}")
print(f"  δx к Decimal = {errors[-1]:.6e}")
print(f"  δx к math.exp = {exp_errors[-1]:.6e}")
for level in (1e-9, 1e-6, 1e-3):
    step_hit = marks[level]
    if step_hit is None:
        print(f"  порог {level:.0e} за 10000 шагов не достигнут")
    else:
        print(f"  δx превысила {level:.0e} на шаге {step_hit}")
per_step = errors[-1] / 10_000
print(f"  если рост линейный, 1e-9 была бы около шага {1e-9 / per_step:.0f}")

here = os.path.dirname(os.path.abspath(__file__))
plot_path = os.path.join(here, "hw-2.14.png")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.semilogy(range(1, 10_001), errors, color="steelblue", linewidth=1.2)
ax.set_xlabel("номер шага")
ax.set_ylabel("относительная погрешность к Decimal")
ax.set_title("δx при повторном умножении на 1.0001")
ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
fig.savefig(plot_path, dpi=140)
plt.close(fig)
print(f"  график: {plot_path}")
print(
    "  Вывод: за 10000 умножений относительная ошибка доходит только до ~10⁻¹³."
    " Пороги 10⁻⁹, 10⁻⁶ и 10⁻³ в этом эксперименте не достигаются: один шаг"
    " портит результат примерно на машинное ε, а не на проценты."
    " Ошибка всё же копится примерно пропорционально числу шагов, поэтому"
    " в процессе на десятки миллионов умножений 10⁻⁹ уже стала бы реальной."
)
print()


# ── Задача 15 ──────────────────────────────────────────────
print("Задача 15. float vs Decimal vs копейки")

float_account = 0.0
for _ in range(10**6):
    float_account += 0.01

getcontext().prec = 28
decimal_account = Decimal(0)
kopeck = Decimal("0.01")
for _ in range(10**6):
    decimal_account += kopeck

kopeck_account = 10**6  # 1 копейка, миллион раз
rubles_from_kopecks = kopeck_account / 100
target = Decimal(10000)

gap = abs(Decimal(str(float_account)) - decimal_account)
# str(float) уже округляет; для честного зазора берём точный Decimal(float)
gap = abs(Decimal(float_account) - target)
percent = float(gap / target * 100)

print(f"  float:    {float_account:.16f} руб.")
print(f"  Decimal:  {decimal_account} руб.")
print(f"  копейки:  {kopeck_account} коп. = {rubles_from_kopecks:.2f} руб.")
print(f"  расхождение float и 10000: {float(gap):.6e} руб.  ({percent:.6e} %)")
print(
    "  Вывод: правильная сумма — ровно 10000 руб., её дают и Decimal, и целые копейки."
    " Float уезжает на 1.7·10⁻⁷ руб. Это меньше копейки, но равенства уже нет:"
    " 0.01 в двоичном виде бесконечная дробь. В финансовых системах берут Decimal"
    " или целые копейки, чтобы такая ошибка не зависела от числа операций."
)
print()


# ── Задача 16 ──────────────────────────────────────────────
print("Задача 16. Среднее случайных float")

sample = np.random.default_rng(1).random(10**5)
eps = float(np.finfo(np.float64).eps)
loop_mean_total = 0.0
for value in sample:
    loop_mean_total += float(value)
loop_mean = loop_mean_total / sample.size
sum_mean = sum(float(value) for value in sample) / sample.size
fsum_mean = math.fsum(float(value) for value in sample) / sample.size
numpy_mean = float(sample.mean())
best = fsum_mean

print(f"  εmachine = {eps:.6e}")
for name, value in (
    ("цикл", loop_mean),
    ("sum", sum_mean),
    ("math.fsum", fsum_mean),
    ("numpy.mean", numpy_mean),
):
    gap = absolute_error(value, best)
    print(f"  {name:<12} {value:.16f}   |Δ| / ε = {gap / eps:.3f}")
print(
    "  Вывод: на этой выборке sum, math.fsum и numpy.mean совпали бит в бит."
    " Наивный цикл отстал примерно на 14 εmachine: ошибка копится в частичной сумме."
    " NumPy здесь не хуже fsum. Совпадение не гарантировано на любом массиве,"
    " потому что внутри у них разные схемы суммирования, но оба устойчивее цикла."
)
print()


# ── Задачник: 17, 18, 27 ───────────────────────────────────
print("Задачник")
print()
print("Задача 17. Верные цифры")

number = 81.359
number_delta = 0.04
# цифра в разряде 10^p верна в узком смысле, если Δ <= 0.5 * 10^p
text = "81359"
places = [1, 0, -1, -2, -3]
correct = []
for digit, place in zip(text, places):
    unit = 10.0**place
    ok = number_delta <= 0.5 * unit
    correct.append(ok)
    state = "верная" if ok else "сомнительная"
    print(f"  цифра {digit} (разряд {unit:g}): {state}")

correct_count = 0
for ok in correct:
    if not ok:
        break
    correct_count += 1
print(f"  a = {number}, Δ = {number_delta}")
print(f"  верных цифр: {correct_count}")
print(
    "  Вывод: погрешность 0.04 не превосходит половины единицы разряда десятых (0.05),"
    " но больше половины сотых (0.005). Верны три цифры: 8, 1 и 3. Сотые и тысячные"
    " уже не гарантированы."
)
print()

print("Задача 18. Сумма и разность")

x_val, dx = 35.49, 0.002
y_val, dy = 1.27, 0.003
sum_d = dx + dy
print(f"  x + y = {x_val + y_val:.2f} ± {sum_d:.3f}")
print(f"  x - y = {x_val - y_val:.2f} ± {sum_d:.3f}")
print(
    "  Вывод: у суммы и разности абсолютные погрешности складываются, знаки ошибок"
    " заранее неизвестны. Оба результата имеют Δ = 0.005:"
    " 36.76 ± 0.005 и 34.22 ± 0.005."
)
print()

print("Задача 27. Интеграл")

approx_integral = 1.2188
exact_integral = (Decimal(2) / Decimal(3)) * (Decimal(2).sqrt() ** 3 - 1)
# 2^{3/2} = 2 * sqrt(2); Decimal(2).sqrt() ** 3 = (2^{1/2})^3 = 2^{3/2}. Верно.
integral_delta = abs(Decimal(str(approx_integral)) - exact_integral)
integral_rel = integral_delta / abs(exact_integral)
print(f"  приближение a ≈ {approx_integral}")
print(f"  точное (2/3)·(2^(3/2) - 1) = {exact_integral}")
print(f"  Δa = {integral_delta}")
print(f"  δa = {integral_rel}  ({float(integral_rel) * 100:.6f} %)")
print(
    "  Вывод: точное значение интеграла около 1.218951. Абсолютная погрешность"
    " приближения 1.2188 — примерно 1.5·10⁻⁴, относительная — около 0.012%."
    " Для четырёх знаков после запятой это согласованная точность: ошибка сидит"
    " в четвёртом знаке."
)

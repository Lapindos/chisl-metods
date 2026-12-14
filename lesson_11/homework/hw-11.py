import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")
    journal = []
    prev_residual = None
    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        if not np.isfinite(residual) or not np.isfinite(step):
            return x, journal, "diverged"
        journal.append({"iter": k, "residual": residual, "step": step})
        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")
        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual
        if step < eps or residual < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def plot_convergence(journal, path):
    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    steps = [r["step"] for r in journal]
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].semilogy(iters, residuals, "o-", color="steelblue", lw=2, ms=3)
    axes[0].set_xlabel("Итерация")
    axes[0].set_ylabel(r"$\|Ax^{(k)} - b\|$")
    axes[0].set_title("Невязка")
    axes[0].grid(True, alpha=0.3)
    axes[1].semilogy(iters, steps, "s-", color="crimson", lw=2, ms=3)
    axes[1].set_xlabel("Итерация")
    axes[1].set_ylabel(r"$\|x^{(k+1)} - x^{(k)}\|$")
    axes[1].set_title("Шаг")
    axes[1].grid(True, alpha=0.3)
    plt.tight_layout()
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("График сохранён:", path)


def dominance(A):
    rows = []
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        rows.append((diag, off, diag > off))
    return rows


def print_dominance(A, title):
    print(title)
    print("строка  |aii|  сумма остальных  доминирует")
    bad = []
    for i, (diag, off, ok) in enumerate(dominance(A), 1):
        print(f"{i:6}  {diag:8.4g}  {off:16.4g}  {ok}")
        if not ok:
            bad.append(i)
    return bad


def poisson(n):
    h = 1.0 / (n + 1)
    A = np.zeros((n, n))
    diag = 2.0 / h**2
    side = -1.0 / h**2
    for i in range(n):
        A[i, i] = diag
        if i > 0:
            A[i, i - 1] = side
        if i < n - 1:
            A[i, i + 1] = side
    b = np.ones(n)
    nodes = np.arange(1, n + 1) * h
    exact = nodes * (1.0 - nodes) / 2.0
    return A, b, nodes, exact


def rho_jacobi(A):
    D = np.diag(A)
    BJ = np.eye(len(A)) - A / D[:, None]
    return float(np.max(np.abs(np.linalg.eigvals(BJ))))


print("hw-11")
print("Задача 1")
rows = []
for n in (20, 50):
    A, b, nodes, exact = poisson(n)
    print(f"\nn = {n}, размер {A.shape}, трёхдиагональная: ", end="")
    off = np.abs(A) > 0
    tri = True
    for i in range(n):
        for j in range(n):
            if abs(i - j) > 1 and off[i, j]:
                tri = False
    print(tri)
    bad = print_dominance(A, f"доминирование, n = {n}")
    x, journal, status = jacobi(A, b, eps=1e-8, max_iter=100000)
    err = float(np.max(np.abs(x - exact)))
    rho = rho_jacobi(A)
    print(f"итераций = {len(journal)}, статус = {status}, max|u - uточн| = {err:.3e}, rho = {rho:.6f}")
    rows.append((n, len(journal), err, status, rho))
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    axes[0].plot(nodes, exact, "k-", lw=2, label="точное")
    axes[0].plot(nodes, x, "o", ms=3, color="steelblue", label="Якоби")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("u")
    axes[0].set_title(f"решение, n = {n}")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    axes[1].semilogy([r["iter"] for r in journal], [r["residual"] for r in journal], color="crimson")
    axes[1].set_xlabel("итерация")
    axes[1].set_ylabel("невязка")
    axes[1].set_title("невязка")
    axes[1].grid(True, alpha=0.3)
    plt.tight_layout()
    path = f"screenshots/hw-11-n{n}.png"
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("График сохранён:", path)
    print("строки без строгого доминирования:", bad if bad else "нет")

print()
print("n   итераций  максимальная ошибка  rho")
for n, it, err, status, rho in rows:
    print(f"{n:<4} {it:<9} {err:.3e}           {rho:.6f}  {status}")
print(
    f"При n = 20 итераций {rows[0][1]}, при n = 50 уже {rows[1][1]}. "
    f"rho выросло с {rows[0][4]:.4f} до {rows[1][4]:.4f}: "
    "чем мельче сетка, тем ближе спектральный радиус матрицы итерации к единице, "
    "и невязка за шаг убывает слабее. "
    "На крайних строках доминирование строгое, внутри |a_ii| равно сумме соседей."
)

print("\nЗадача 2")
A = np.array([
    [1, 2, -3, 1],
    [4, -1, 1, 2],
    [2, 3, 1, -1],
    [1, -2, 3, 5],
], dtype=float)
b = np.array([5, 0, 10, 3], dtype=float)
print("\nДо перестановки")
bad_before = print_dominance(A, "как задано")
x1, j1, st1 = jacobi(A, b, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"эксперимент 1: итераций = {len(j1)}, статус = {st1}, последняя невязка = {j1[-1]['residual']:.3e}")
plot_convergence(j1, "screenshots/hw-11-exp1.png")

order = [1, 0, 3, 2]
Ap = A[order]
bp = b[order]
print("\nПосле перестановки строк 1↔2 и 3↔4")
bad_after = print_dominance(Ap, "после перестановки")
x2, j2, st2 = jacobi(Ap, bp, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"эксперимент 2: итераций = {len(j2)}, статус = {st2}, последняя невязка = {j2[-1]['residual']:.3e}")
print("решение:", np.round(x2, 6))
print("NumPy:  ", np.round(np.linalg.solve(Ap, bp), 6))
plot_convergence(j2, "screenshots/hw-11-exp2.png")

print("\nэксперимент 3")
print("x0            итераций  статус")
starts = {
    "нули": np.zeros(4),
    "единицы": np.ones(4),
    "случайный": np.random.default_rng(0).normal(size=4),
}
iters = []
for name, x0 in starts.items():
    x, journal, status = jacobi(Ap, bp, x0=x0, eps=1e-10, max_iter=500)
    iters.append(len(journal))
    print(f"{name:12}  {len(journal):<8}  {status}")
print(
    f"До перестановки не доминирует ни одна строка {bad_before}, статус {st1}. "
    "Обмен строк 1 с 2 и 3 с 4 ставит на диагональ 4, но |4| лишь равно сумме остальных, "
    f"а остальные строки по-прежнему не доминируют {bad_after}, статус {st2}. "
    f"До расходимости для нулей, единиц и случайного старта прошло {iters[0]}, {iters[1]} и {iters[2]} шагов: "
    "начальный вектор почти не меняет скорость, а сходимость даёт только преобладание, которого здесь нет."
)

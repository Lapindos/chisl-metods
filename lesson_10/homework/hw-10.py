import os

import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def print_augmented(A, b, title=""):
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, verbose=True, eps=1e-12, pivoting=True):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")
    for k in range(n):
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        else:
            pivot = k
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
    return x, swaps


def dominance_rows(A):
    rows = []
    for i in range(len(A)):
        diag = abs(A[i][i])
        off = sum(abs(A[i][j]) for j in range(len(A)) if j != i)
        rows.append((diag, off, diag > off))
    return rows


def report(name, A, b):
    A = [[float(v) for v in row] for row in A]
    b = [float(v) for v in b]
    print(f"\n==== {name} ====")
    print_augmented(A, b, "Расширенная матрица")
    An = np.array(A, dtype=float)
    bn = np.array(b, dtype=float)
    det = float(np.linalg.det(An))
    rank = int(np.linalg.matrix_rank(An))
    cond = float(np.linalg.cond(An))
    print(f"det = {det:.6g}, rank = {rank}, cond = {cond:.6g}")
    print("\nБез pivoting")
    x0, s0 = gauss_solve(A, b, pivoting=False)
    print("\nС pivoting")
    x1, s1 = gauss_solve(A, b, pivoting=True)
    xref = np.linalg.solve(An, bn)
    e0 = float(np.linalg.norm(np.array(x0) - xref))
    e1 = float(np.linalg.norm(np.array(x1) - xref))
    print("\nПодстановка Ax - b")
    print("без pivoting:", An @ np.array(x0) - bn)
    print("с pivoting:  ", An @ np.array(x1) - bn)
    print(f"NumPy: {xref}")
    same0 = bool(np.allclose(x0, xref))
    same1 = bool(np.allclose(x1, xref))
    print(f"без pivoting: x={np.round(x0, 6)}, совпадает={same0}, перестановок={s0}, ошибка={e0:.3e}")
    print(f"с pivoting:   x={np.round(x1, 6)}, совпадает={same1}, перестановок={s1}, ошибка={e1:.3e}")
    return {
        "det": det,
        "cond": cond,
        "dom": all(ok for _, _, ok in dominance_rows(A)),
        "rows": dominance_rows(A),
        "e0": e0,
        "e1": e1,
        "s0": s0,
        "s1": s1,
        "x0": x0,
        "x1": x1,
    }


print("hw-10")
print("Задача 1")
A1 = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3],
]
b1 = [2, 7, 1]
r1 = report("задача 1", A1, b1)
print()
print("Вариант      Решение                         Совпадает  Перестановок")
print(f"Без pivoting  {np.round(r1['x0'], 6)}  {np.allclose(r1['x0'], np.linalg.solve(A1, b1))}          {r1['s0']}")
print(f"С pivoting    {np.round(r1['x1'], 6)}  {np.allclose(r1['x1'], np.linalg.solve(A1, b1))}          {r1['s1']}")
print(
    "На первом шаге в первом столбце максимум по модулю стоит в третьей строке, "
    f"a31 = 3, а не a11 = 2, поэтому pivoting меняет строки сразу. "
    f"Перестановок: {r1['s1']}. Оба решения совпали с NumPy, "
    "потому что числа здесь небольшие и деление на 2 ещё не портит ответ."
)

print("\nЗадача 2")
Aa = [
    [10, 2, 1],
    [1, 8, 2],
    [2, 1, 12],
]
Ab = [
    [1, 2, 10],
    [2, 8, 1],
    [12, 1, 2],
]
bb = [13, 11, 15]
print("\nДиагональное преобладание")
print("система  строка  |aii|  сумма остальных  преобладание")
for label, M in (("A", Aa), ("B", Ab)):
    for i, (diag, off, ok) in enumerate(dominance_rows(M), 1):
        print(f"{label:7}  {i}       {diag:5.1f}  {off:16.1f}  {ok}")
ra = report("система A", Aa, bb)
rb = report("система B", Ab, bb)
print()
print("Система  преобладание  det        cond       ошибка без pivoting  ошибка с pivoting")
for label, r in (("A", ra), ("B", rb)):
    print(
        f"{label:7}  {str(r['dom']):13}  {r['det']:9.4g}  {r['cond']:9.4g}  "
        f"{r['e0']:18.3e}  {r['e1']:16.3e}"
    )
print(
    "У системы A в каждой строке модуль диагонали больше суммы остальных, "
    f"cond = {ra['cond']:.4g}, ошибки без pivoting и с ним одного порядка, {ra['e0']:.1e}. "
    "У системы B преобладания нет: без pivoting на первом шаге делим на 1, "
    f"хотя ниже в столбце стоит 12, и pivoting делает {rb['s1']} перестановку. "
    f"cond(B) = {rb['cond']:.4g}, как и у A, а обе ошибки остаются машинными: "
    "выбор ведущего элемента здесь не меняет обусловленность и почти не меняет точность."
)

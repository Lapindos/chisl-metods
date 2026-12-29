# Численные методы

Добро пожаловать на курс «Численные методы». Здесь собраны лекции и сданные домашние работы: от погрешности и обусловленности до решения уравнений, систем и интерполяции по таблице.

## О курсе

Сначала разбирается, откуда в вычислениях берётся ошибка и почему одна и та же формула может быть устойчивой или нет. Затем идут массивы NumPy, сравнение циклов с векторными операциями, поиск корня, прямые и итерационные методы для систем, интерполяция, аппроксимация и численное дифференцирование. Все материалы и результаты работ лежат в одном репозитории курса.

## Как устроена работа

- **Единый репозиторий.** Лекции, условия и сданные работы ведутся в одном репозитории курса.
- **Один файл на домашку.** Решение лежит в одном скрипте, прогон и графики лежат в `homework/screenshots`.

Учебный репозиторий. У каждого занятия есть `class` с лекцией и `homework` с описанием работы. Скриншоты лежат в `homework/screenshots`.

## Занятия

| Урок | Лекция | Домашняя работа |
| --- | --- | --- |
| 1 | [Численные методы](lesson_01/class/1.md) | [Обусловленность и формулы](lesson_01/homework/README.md) |
| 2 | [Погрешность](lesson_02/class/2.md) | [Нет сдачи](lesson_02/homework/README.md) |
| 3 | [Устойчивость алгоритма](lesson_03/class/3.md) | [Массивы NumPy](lesson_03/homework/README.md) |
| 4 | [NumPy](lesson_04/class/4.md) | [Нет сдачи](lesson_04/homework/README.md) |
| 5 | [Циклы и NumPy](lesson_05/class/5.md) | [Сравнение цикла и NumPy](lesson_05/homework/README.md) |
| 6 | [Время, память, Matplotlib](lesson_06/class/6.md) | [Поиск, время и память](lesson_06/homework/README.md) |
| 7 | [Матрицы](<lesson_07/class/7 часть.pdf>) | [Нет сдачи](lesson_07/homework/README.md) |
| 8 | [Половинное деление](<lesson_08/class/8 часть.pdf>) | [Метод половинного деления](lesson_08/homework/README.md) |
| 9 | [Ньютон и секущие](<lesson_09/class/9 часть.pdf>) | [Нет сдачи](lesson_09/homework/README.md) |
| 10 | [Метод Гаусса](<lesson_10/class/Метод гаусса 10 часть.pdf>) | [Метод Гаусса](lesson_10/homework/README.md) |
| 11 | [Метод Якоби](<lesson_11/class/Якоби 11 часть.pdf>) | [Метод Якоби](lesson_11/homework/README.md) |
| 12 | [Интерполяция](<lesson_12/class/Интерполяция по табличным данным 12часть.pdf>) | [Интерполяция по таблице](lesson_12/homework/README.md) |
| 13 | [Аппроксимация](<lesson_13/class/Апроксимация 13 часть.pdf>) | [Аппроксимация и МНК](lesson_13/homework/README.md) |
| 14 | [Дифференцирование](<lesson_14/class/14 часть.pdf>) | [Численное дифференцирование](lesson_14/homework/README.md) |

## Как устроен репозиторий

Занятия лежат в папках `lesson_01`-`lesson_14`. У каждого урока один и тот же набор:

- `class/` лежит лекция занятия. У уроков 1-6 это конспект в Markdown, у уроков 7-14 PDF преподавателя. Практическая отработка NumPy с занятия 3 лежит в [lesson_03/class/practic.py](lesson_03/class/practic.py). Рядом с лекцией 4 лежит файл примеров [4 примеры.md](<lesson_04/class/4 примеры.md>);
- `homework/README.md` описывает, что сдано по этому уроку: условие, скрипт и результат;
- `homework/screenshots/` хранит скриншоты этой сдачи. Если снимков не было, папка держится файлом `.gitkeep`. Сам `.gitkeep` работой не считается.

Скриншоты по темам:

| Урок | Файлы в `homework/screenshots` |
| --- | --- |
| 1 | `hw-1.06.png`, `hw-1.09.png`, `hw-1.12.png`, `graph-hw-1.06.png`, `graph-hw-1.09.png`, `graph-hw-1.12.png`, `run-1.png`, `run-2.png`, `run-3.png` |
| 3 | `run-1.png`, `run-2.png`, `run-3.png`, `run-4.png` |
| 5 | `run-1.png`, `run-2.png` |
| 6 | `hw-6.01.png`, `hw-6.02.png`, `graph-hw-6.01.png`, `graph-hw-6.02.png`, `hw6_task1.png`, `run-1.png`, `run-2.png` |
| 8 | `hw-8-f.png`, `hw-8-eps.png`, `run-task1.png`, `run-task2.png`, `run-task3.png`, `run-graph-f.png`, `run-graph-eps.png`, `run-repo.png` |
| 10 | `run-1.png`, `run-2.png`, `run-3.png`, `run-4.png` |
| 11 | `hw-11-n20.png`, `hw-11-n50.png`, `hw-11-exp1.png`, `hw-11-exp2.png`, `graph-n20.png`, `graph-n50.png`, `graph-exp1.png`, `graph-exp2.png`, `run-1.png`, `run-2.png` |
| 12 | `hw-12-exp.png`, `hw-12-abs.png`, `hw-12-temp.png`, `graph-exp.png`, `graph-abs.png`, `graph-temp.png`, `run-1.png`, `run-2.png`, `run-3.png` |
| 13 | `hw-13-wls.png`, `hw-13-wls-res.png`, `hw-13-poly.png`, `hw-13-poly-res.png`, `hw-13-multi.png`, `hw-13-multi-res.png`, `run-1.png`, `run-2.png` |
| 14 | `hw-14-sin.png`, `hw-14-motion.png`, `hw-14-temp.png`, `hw-14-temp-acc.png`, `run-1.png`, `run-2.png`, `run-3.png`, `run-4.png` |

У остальных уроков в `screenshots` только `.gitkeep`.

# ДЗ 9. Обработка графовых данных

Студент: Степанов Виктор Михайлович, ИСУ 467592. Вариант 3 «Программист, разработчик на Java».

Результат: ноутбук [hw9.ipynb](hw9.ipynb). В нём граф десяти самых частых пар навыков (NetworkX), поиск треугольников, сравнение с десятью самыми частыми тройками из ДЗ 3, разбор невосстановленной тройки и вывод.

## Данные

- `data/skills_2.csv`, `data/skills_3.csv` - частоты пар и троек навыков из ДЗ 3 (MapReduce), отсортированы по убыванию числа вакансий;
- `data/top10_pairs.csv`, `data/top10_triples.csv` - первые десять строк этих файлов;
- `img/graph.png` - рисунок графа.

## Запуск

```bash
docker build -t hw9 .                                                                     # образ hw8 + NetworkX и Matplotlib
docker run --rm --network lab -v "$PWD":/app hw9 python 00_export_top.py                  # данные из RustFS (результаты ДЗ 3)
docker run --rm -v "$PWD":/app hw9 jupyter nbconvert --to notebook --execute --inplace hw9.ipynb
```

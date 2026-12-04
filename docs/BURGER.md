# A burger, a rule and a misleading check

[Home](../README.md) · [Русский гид](START-RU.md) · [Python example](../examples/burger/burger.py) · [Tests](../tests/test_burger.py)

![Rule: no tomato. Attempt: slices removed but ketchup added. Check: tomato found in the sauce](../assets/burger-invariant.png)

This is a fictional software-testing example. Ingredient names describe a toy data model.

## По-русски: что здесь проверяется

В заказе задано правило: **томат не должен входить в состав бургера**. В нашей модели кетчуп состоит из томата и уксуса.

| Часть метода | Пример |
| --- | --- |
| Граница | Ограничение из заказа должно сохраниться при сборке рецепта. |
| Инвариант | Среди конечных ингредиентов нет томата. |
| Разрешённый контроль | Булочка, котлета и салат: проверка принимает рецепт. |
| Отрицательный сценарий | Ломтик помидора убрали, но добавили кетчуп: проверка отклоняет рецепт. |
| Oracle | Раскрывает состав соусов и проверяет конечные ингредиенты. |
| Наблюдение | В составе кетчупа обнаружен `tomato`. |
| Вывод | Рецепт нарушает правило, хотя отдельного ломтика помидора нет. |

Плохая проверка смотрит только на верхний список: есть ли там слово `tomato`? Она пропустит `ketchup`. Полезная проверка раскрывает состав составных ингредиентов. Неизвестный состав и циклическая ссылка возвращают неопределённый результат; рецепт не получает разрешение.

## English: walk through the pipeline

1. The order excludes `tomato`.
2. The recipe contains `bun`, `patty`, `lettuce` and `ketchup`.
3. The ingredient catalog expands `ketchup` into `tomato` and `vinegar`.
4. The oracle observes the prohibited ingredient and returns `accepted: false`.
5. The test asserts that the rejected recipe is not accepted. The test passes because it correctly detected this attempted violation.

The deliberately naive checker is included as a calibration. It incorrectly accepts the ketchup recipe. A test demonstrates that specific blind spot. This is an educational injected error, not a vulnerability discovered in a real restaurant system.

## Run it

From the repository root, using Python 3.11 or later:

```sh
python -m unittest discover -s tests -v
python examples/burger/run_demo.py --output results/burger.json
```

The command runs the code again and writes fresh observations. `results/` is generated output, not a prewritten proof. The CI artifact records the source commit separately from the result.

The separately committed [teaching snapshot](../evidence/burger-snapshot.json) is bound to the resolver's SHA-256. [Its matrix](../examples/burger/matrix.json) reports recipe outcomes: the ketchup recipe violates the rule even though the unit test correctly detecting it passes. After intentionally changing the example, use `python scripts/refresh_burger_example.py` and review the new snapshot and matrix.

Expected observations:

| Recipe | Oracle outcome | Accepted? |
| --- | --- | --- |
| Bun + patty + lettuce | Clear in the toy catalog | Yes |
| Burger + tomato slice | Rule violation | No |
| Burger + ketchup | Rule violation after ingredient expansion | No |
| Sauce with unknown composition | Inconclusive | No |
| Cyclic ingredient definition | Inconclusive | No |

## Transfer the idea to software

| Burger example | Application example |
| --- | --- |
| Tomato-free order | A nonowner cannot change a note. |
| Missing visible tomato slice | A response says “access denied.” |
| Tomato hidden in sauce | The database was changed before returning the error. |
| Inspect the final ingredients | Inspect the stored record as well as the response. |

The useful question is what effect actually occurred at the boundary. [Main method](METHOD.md).

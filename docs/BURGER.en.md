# A burger, a rule and a misleading check

[Русский](BURGER.md) · **English**

[Home](../README.en.md) · [Beginner guide (Russian)](START-RU.md) · [Python example](../examples/burger/burger.py) · [Tests](../tests/test_burger.py)

![Rule: no tomato. Attempt: slices removed but ketchup added. Check: tomato found in the sauce](../assets/burger-invariant.png)

This is a fictional software-testing example. Ingredient names describe a toy data model.

## What is being checked

The order states a rule: **the final burger must contain no tomato**. In the toy catalog, ketchup contains tomato and vinegar.

| Part of the method | Example |
| --- | --- |
| Boundary | An order constraint must survive recipe assembly. |
| Invariant | The final leaf ingredients contain no tomato. |
| Permitted control | Bun, patty and lettuce: the recipe is accepted. |
| Negative scenario | Remove the tomato slice but add ketchup: the recipe is rejected. |
| Oracle | Expand sauce components and inspect the leaf ingredients. |
| Observation | Ketchup contains `tomato`. |
| Conclusion | The recipe violates the rule even without a visible tomato slice. |

A naive checker inspects only whether the top-level list contains `tomato`; it misses `ketchup`. The useful checker expands composite ingredients. Unknown composition and cycles produce an inconclusive outcome; the recipe is not approved.

## Walk through the failure

The naive top-level checker accepts the ketchup recipe. A test demonstrates that specific blind spot. This is an educational injected error, not a vulnerability discovered in a real restaurant system.

## Run it

From the repository root, using Python 3.11 or later:

```sh
python -m unittest discover -s tests -v
python examples/burger/run_demo.py --output results/burger.json
```

The command runs the code again and writes fresh observations. `results/` is generated output, not a prewritten proof. The CI artifact records the source commit separately from the result.

The separately committed [teaching snapshot](../evidence/burger-snapshot.json) is bound to the resolver's SHA-256. [Its matrix](../examples/burger/matrix.json) reports recipe outcomes: the ketchup recipe violates the rule even though the unit test correctly detecting it passes. After intentionally changing the example, use `python scripts/refresh_burger_example.py` and review the new snapshot and matrix.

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

The useful question is what effect actually occurred at the boundary. [Main method](METHOD.en.md).

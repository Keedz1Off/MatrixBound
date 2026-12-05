# MatrixBound

[Русский](README.md) · **English**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matrixbound-inverse.svg">
  <img src="assets/matrixbound.svg" alt="MatrixBound" width="640">
</picture>

**Turn an application's rules into tests of what actually happened.**

MatrixBound is Stefan Somin's documented workflow for reviewing application and AI-agent boundaries. Start with a rule, propose ways it could fail, run a controlled scenario, and compare independent observations with the rule. Keep the evidence and repeat the check after changes.

**[Начать по-русски](docs/START-RU.md)** · [English walkthrough](docs/METHOD.en.md) · [AI context](AI_CONTEXT.en.md)

## Choose where to go

| I want to… | Open |
| --- | --- |
| Understand the main pipeline | [The method, step by step](docs/METHOD.en.md) · [По-русски](docs/START-RU.md) |
| See one simple, executable example | [The burger and the hidden ingredient](docs/BURGER.en.md) |
| Understand graphs, boundaries, SSE and evidence | [Reading guide](docs/READING-GUIDE.md) |
| See the actual findings and their limits | [Case studies and results](docs/CASES.en.md) |
| Understand AppSec and AI-agent security | [How the areas fit together](docs/AREAS.en.md) |
| Find infrastructure / DevSecOps work | [Learning plan — implementation planned](docs/INFRASTRUCTURE.en.md) |
| Follow the code Stefan writes himself | [Programming Practice](https://github.com/Keedz1Off/programming-practice) |
| Continue this work with an AI assistant | [AI_CONTEXT.md](AI_CONTEXT.en.md) · [PROJECTS.json](PROJECTS.json) |

## The main pipeline

```mermaid
flowchart LR
    Code["Read the relevant code"] --> Boundary["Map the trust boundary"]
    Boundary --> Rule["Write the invariant"]
    Rule --> Cases["Choose normal and negative scenarios"]
    Cases --> Run["Run the scoped experiment"]
    Run --> Observe["Observe response and actual state"]
    Observe --> Oracle["Compare with the rule"]
    Oracle --> Evidence["Record evidence, version and limits"]
    Evidence --> CI["Repeat the applicable checks in CI"]
```

AI can help trace code and suggest scenarios. A test oracle judges the measurements. A model's statement that a request was blocked is not itself proof that no side effect occurred.

## Start with a burger

![A tomato-free rule, a burger containing ketchup, and a check of the sauce ingredients](assets/burger-invariant.png)

A fictional order excludes tomato. Removing tomato slices still violates the rule if the added sauce contains tomato. The useful test checks the final ingredients, including components of the sauce. [Walk through the example and run it](docs/BURGER.en.md).

## What this repository runs

The burger example and documentation checks execute locally and in this repository's CI. They use fictional data and no model API. The project catalog also links existing case studies; each entry states whether its own CI runs the target, checks saved results, or exercises a synthetic local policy. Read [current state](AI_CONTEXT.en.md) before making a coverage claim.

```sh
python -m unittest discover -s tests -v
python examples/burger/run_demo.py --output results/burger.json
python scripts/check_docs.py
```

## Why use this alongside scanners?

The workflow makes an application's own promises testable: who may access a record, whether a denied action changed state, and whether resources were released. A scanner can supply candidate faults or attack inputs. The matrix connects those inputs to the target's rule, the oracle and reproducible evidence. [Comparison and limits](docs/METHOD.en.md#scanners-and-matrixbound).

Method version: **0.1**. The underlying ideas include invariant-based testing, trust-boundary analysis, controls and regression testing. [Specification](spec/README.en.md) · [Credits and influences](CREDITS.en.md).

By [Stefan Somin / Keedz1Off](https://github.com/Keedz1Off) · [Portfolio](https://github.com/Keedz1Off/AboutMe)

<!-- scenario-graph-guide -->
## Graph legend

Green branches are normal scenarios; pink branches are negative scenarios. Colors encode scenario kind, not pass/fail. Dashed / PLANNED branches have no confirmed execution. Outcomes and evidence states are written separately. Sections remain labeled; edges show membership, not runtime calls.

[Reading guide and Obsidian instructions](docs/READING-GUIDE.md).
<!-- /scenario-graph-guide -->

# MatrixBound

[Русский](README.md) · **English**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matrixbound-inverse.svg">
  <img src="assets/matrixbound.svg" alt="MatrixBound" width="520">
</picture>

**One security-testing method, adapted to the target.**

Boundary → rule → normal and negative scenarios → observed effects → evidence → regression checks.

## 1. Programming Practice

My practice writing **Python tests**: turn a rule into inputs, assertions and a repeatable check.

[Practice repository](https://github.com/Keedz1Off/programming-practice) · [How I use the method](docs/AREAS.en.md#programming-practice)

## 2. Cloud Security / DevSecOps

**Planned.** Infrastructure config / Terraform plan → IAM, network and secret rules → configuration checks and sandbox tests → CI gate.

Includes **Network Security**: permitted routes, blocked destinations and workload isolation.

[Adapted workflow](docs/AREAS.en.md#cloud-security-devsecops) · [Lab status](docs/INFRASTRUCTURE.en.md)

## 3. Azure Security

**Planned.** Identity + resource + effective permissions → allowed and denied access tests → actual resource response → regression after changes.

Focus: Azure RBAC, managed identities, Key Vault and network access.

[Adapted workflow](docs/AREAS.en.md#azure-security)

## 4. AppSec / AI-agent Security

Application or tool boundary → authorization / state rule → normal and negative scenarios → response and side effects → regression.

Published cases cover API and tool permissions, client error handling, shared state and resource cleanup. Each case states what its CI actually runs.

[Adapted workflow](docs/AREAS.en.md#appsec-ai-agent-security) · [Cases and results](docs/CASES.en.md) · [FastAPI reference](docs/REFERENCE-IMPLEMENTATION.en.md)

---

[Method](docs/METHOD.en.md) · [Simple burger example](docs/BURGER.en.md) · [Graph legend](docs/READING-GUIDE.md) · [AI context](AI_CONTEXT.en.md) · [Credits](CREDITS.en.md)

AI assists with source review and scenario design; I verify suggestions against code and observations.

<details>
<summary>Run this repository's example and documentation checks</summary>

```sh
python -m unittest discover -s tests -v
python examples/burger/run_demo.py --output results/burger.json
python scripts/check_docs.py
```

These commands run the fictional burger example and documentation checks. Cloud and Azure implementations are not included.

</details>

# MatrixBound

**Русский** · [English](README.en.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matrixbound-inverse.svg">
  <img src="assets/matrixbound.svg" alt="MatrixBound" width="520">
</picture>

**Один метод проверки безопасности — разные адаптации под цель.**

Граница → правило → обычные и отрицательные сценарии → фактические эффекты → подтверждающие данные → регрессия.

## 1. Programming Practice

Моя практика написания **Python-тестов**: превратить правило во входные данные, assertions и повторяемую проверку.

[Репозиторий практики](https://github.com/Keedz1Off/programming-practice) · [Как применяется метод](docs/AREAS.md#programming-practice)

## 2. Cloud Security / DevSecOps

**В планах.** Конфигурация / Terraform plan → правила IAM, сетей и секретов → проверки конфигурации и тестовой среды → проверки в CI.

Сюда входит **Network Security**: разрешённые маршруты, блокировка запрещённых адресов и изоляция сред выполнения.

[Адаптированный пайплайн](docs/AREAS.md#cloud-security-devsecops) · [Состояние lab](docs/INFRASTRUCTURE.md)

## 3. Azure Security

**В планах.** Удостоверение + ресурс + фактические права → разрешённые и запрещённые обращения → фактический ответ ресурса → регрессия после изменений.

Направления: Azure RBAC, managed identities, Key Vault и сетевой доступ.

[Адаптированный пайплайн](docs/AREAS.md#azure-security)

## 4. AppSec / AI-agent Security

Граница приложения или инструмента → правило доступа / состояния → обычные и отрицательные сценарии → ответ и побочные эффекты → регрессия.

В опубликованных кейсах: права API и инструментов, обработка ошибок клиента, общее состояние и освобождение ресурсов. В каждом указано, что именно запускает его CI.

[Адаптированный пайплайн](docs/AREAS.md#appsec-ai-agent-security) · [Кейсы и результаты](docs/CASES.md) · [Референс на FastAPI](docs/REFERENCE-IMPLEMENTATION.md)

---

[Метод](docs/METHOD.md) · [Простой пример с бургером](docs/BURGER.md) · [Легенда графов](docs/READING-GUIDE.md) · [Контекст для ИИ](AI_CONTEXT.md) · [Источники](CREDITS.md)

ИИ помогает разбирать код и предлагать сценарии; я проверяю предложения по исходникам и наблюдениям.

<details>
<summary>Запустить пример и проверки документации</summary>

```sh
python -m unittest discover -s tests -v
python examples/burger/run_demo.py --output results/burger.json
python scripts/check_docs.py
```

Эти команды запускают вымышленный пример с бургером и проверки документации. Реализаций для Cloud и Azure здесь пока нет.

</details>

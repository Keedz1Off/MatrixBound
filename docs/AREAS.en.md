# AppSec, AI agents and infrastructure

[Русский](AREAS.md) · **English**

[Home](../README.en.md) · [Cases](CASES.en.md) · [Infrastructure plan](INFRASTRUCTURE.en.md)

## AppSec / безопасность приложений

AppSec concerns application behavior: authentication, authorization, input and output handling, state changes and resource ownership. Examples in this portfolio include a notes API, JWT-related seeded faults, and SQLite resource cleanup.

## AI-agent security / безопасность ИИ-агентов

An AI agent adds a model that proposes actions and tools that create effects. Untrusted pages, documents, tool results and memory may influence those proposals. Checks still belong at the application and tool boundaries: permission, owner, tenant, destination and action scope.

AI-agent security therefore shares many AppSec concerns while adding model-mediated paths and prompt-injection scenarios. A tool-permission test alone does not establish a model's resistance to every jailbreak.

## Infrastructure / DevSecOps

Infrastructure provides the execution environment: containers, networks, storage, identities, secrets and resource limits. DevSecOps is the practice of integrating security into development and delivery; in this portfolio its infrastructure work has a separate navigation section.

The existing FastAPI reference has CI checks. The infrastructure lab remains a learning plan. Terraform, Kubernetes isolation and a deployed AI-agent platform are not claimed as completed projects. [What is planned](INFRASTRUCTURE.en.md).

## Programming practice

[Programming Practice](https://github.com/Keedz1Off/programming-practice) is Stefan's separate workspace for learning to implement programs. A small API client, a recipe resolver or a file reader can belong there even if it is not a security audit. An empty exercise is marked as an exercise, not a completed case study.

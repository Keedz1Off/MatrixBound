# AI context: MatrixBound

[Русский](AI_CONTEXT.md) · **English**

Reviewed snapshot: **2026-12-04**. This file is a handoff, not a live status feed.

## Read these first

1. `README.en.md`: navigation and one-paragraph method.
2. `PROJECTS.json`: canonical project classifications, source revisions and CI modes.
3. `docs/START-RU.md` (Russian) and `docs/METHOD.en.md`: the pipeline.
4. `docs/READING-GUIDE.md` (Russian): graph legends, matrices, SSE and evidence.
5. `docs/CASES.en.md`: actual observations and limits.
6. `CURRENT_STATE.json`: machine-readable state of this reviewed snapshot.

## Purpose

MatrixBound is Stefan Somin / Keedz1Off's documented workflow: inspect relevant code, map a boundary, state an invariant, design controls and negative scenarios, run the scoped experiment, compare independent observations, preserve evidence and repeat applicable checks in CI. It uses established testing ideas; influences are in `CREDITS.en.md`.

AI helps with source analysis and scenario proposals. An oracle evaluates actual observations. Do not equate an LLM's claim of safety with a measured absence of side effects.

## Method applications

Navigation updated: 2026-12-06. Cloud and Azure are documented adaptations, not implemented cloud labs.

- **Programming Practice**: My practice writing Python tests for security rules. [Workflow](docs/AREAS.en.md#programming-practice).
- **Cloud Security / DevSecOps**: Apply the method to infrastructure configuration, IAM, networks, secrets and delivery checks; implementation is planned. [Workflow](docs/AREAS.en.md#cloud-security-devsecops).
- **Azure Security**: Apply the method to Azure identities, effective permissions and resource access; implementation is planned. [Workflow](docs/AREAS.en.md#azure-security).
- **AppSec / AI-agent Security**: Apply the method to APIs, tool permissions, state changes and resource lifecycles; case studies are available. [Workflow](docs/AREAS.en.md#appsec-ai-agent-security).

## Current implementation

- This repository has an executable fictional burger example with 12 unit tests. It uses no LLM/API key. The committed snapshot identifies the resolver's source hash; CI writes fresh observations and the run's source commit as artifacts.
- The catalog links 6 public case studies. Most verify retained historical evidence. The LangGraph integration also includes separate local runtime suites.
- The private FastAPI reference has a documented change-review gate and runtime scenarios. Its prior documented counts are not new execution results from this repository.
- Infrastructure Lab was cleared on 2026-12-06. The private repository contains only a README placeholder, with no graph or implemented exercises. Infrastructure / DevSecOps remains a future practice area.
- Programming Practice is a new scaffold for Stefan's own Python security tests.
- The proposed `agent_boundary` library was stopped before implementation. Stefan wants to write it himself with explanations and small exercises. Do not silently implement it as a side task.

## Evidence distinctions

- FastMCP: known client/dependency error-handling bug reproduced and a proposed fix checked. No authorization bypass demonstrated.
- Browser Use: a directly tested navigation-policy mismatch; no proven malicious-page-to-real-model SSRF chain.
- Learn with GenAI: an application resource-lifecycle defect with a checked local patch, not a LangGraph library vulnerability.
- LangGraph integration: three consistency failures in a synthetic host, not three upstream library vulnerabilities.
- FastAPI benchmark: five deliberately seeded faults; static identification is not exploit-level HTTP validation.
- Voxel Bench SR-01: publicly acknowledged Web3 finding with an upstream fix; current deployment was not revalidated here.

## Reading the graphics and files

Green branches are normal scenarios; pink branches are negative scenarios. Colors encode scenario kind, not pass/fail. Dashed / PLANNED branches have no confirmed execution. Outcomes and evidence states are written separately. Sections remain labeled; edges show membership, not runtime calls. Each case's GRAPH.md contains the diagram and short legend; details remain in MATRICES.md, Canvas and docs/graph-scenarios.json. No new target execution is implied.

`boundaries.json` indexes rows. A specific matrix describes obligations/scenarios. `SSE` means Server-Sent Events; FastMCP's `SSE.json` documents error-delivery/deadline/recovery checks. Evidence is the supporting measurement or source record. A CI log describes what that particular configured workflow executed.

## Updating context

Edit `PROJECTS.json` only after checking a project's actual source/evidence. Run `python scripts/render_context.py`, then `python scripts/check_docs.py`. A documentation refresh cannot turn a historical observation into a fresh runtime result. Inspect the repository's current HEAD and Actions before answering a request about today's live execution.

The new docs, teaching example and visual assets were made with AI assistance. Keep authorship and fix provenance accurate.

# AI context: MatrixBound

Reviewed snapshot: **2026-12-04**. This file is a handoff, not a live status feed.

## Read these first

1. `README.md`: navigation and one-paragraph method.
2. `PROJECTS.json`: canonical project classifications, source revisions and CI modes.
3. `docs/START-RU.md` and `docs/METHOD.md`: the pipeline.
4. `docs/READING-GUIDE.md`: graph legends, matrices, SSE and evidence.
5. `docs/CASES.md`: actual observations and limits.
6. `CURRENT_STATE.json`: machine-readable state of this reviewed snapshot.

## Purpose

MatrixBound is Stefan Somin / Keedz1Off's documented workflow: inspect relevant code, map a boundary, state an invariant, design controls and negative scenarios, run the scoped experiment, compare independent observations, preserve evidence and repeat applicable checks in CI. It uses established testing ideas; influences are in `CREDITS.md`.

AI helps with source analysis and scenario proposals. An oracle evaluates actual observations. Do not equate an LLM's claim of safety with a measured absence of side effects.

## Current implementation

- This repository has an executable fictional burger example with 12 unit tests. It uses no LLM/API key. The committed snapshot identifies the resolver's source hash; CI writes fresh observations and the run's source commit as artifacts.
- The catalog links 7 public case studies. Their CI modes differ. Most verify retained historical evidence; the policy lab runs its synthetic implementation. The LangGraph integration also includes separate local runtime suites.
- The private FastAPI reference has a documented change-review gate and runtime scenarios. Its prior documented counts are not new execution results from this repository.
- Infrastructure / DevSecOps remains a separately marked learning plan. No completed Terraform/Kubernetes agent platform is claimed.
- Programming Practice is a new scaffold for Stefan's own implementation exercises.
- The proposed `agent_boundary` library was stopped before implementation. Stefan wants to write it himself with explanations and small exercises. Do not silently implement it as a side task.

## Evidence distinctions

- FastMCP: known client/dependency error-handling bug reproduced and a proposed fix checked. No authorization bypass demonstrated.
- Browser Use: a directly tested navigation-policy mismatch; no proven malicious-page-to-real-model SSRF chain.
- Learn with GenAI: an application resource-lifecycle defect with a checked local patch, not a LangGraph library vulnerability.
- LangGraph integration: three consistency failures in a synthetic host, not three upstream library vulnerabilities.
- FastAPI benchmark: five deliberately seeded faults; static identification is not exploit-level HTTP validation.
- AI Agent Security Lab: synthetic policy tests, not a real-model jailbreak benchmark.
- Voxel Bench SR-01: publicly acknowledged Web3 finding with an upstream fix; current deployment was not revalidated here.

## Reading the graphics and files

The existing portfolio graphs use group colors and index membership links. The referenced Sera5imSec Browser Use graph uses green normal controls and pink negative scenarios. Neither palette is a pass/fail report.

`boundaries.json` indexes rows. A specific matrix describes obligations/scenarios. `SSE` means Server-Sent Events; FastMCP's `SSE.json` documents error-delivery/deadline/recovery checks. Evidence is the supporting measurement or source record. A CI log describes what that particular configured workflow executed.

## Updating context

Edit `PROJECTS.json` only after checking a project's actual source/evidence. Run `python scripts/render_context.py`, then `python scripts/check_docs.py`. A documentation refresh cannot turn a historical observation into a fresh runtime result. Inspect the repository's current HEAD and Actions before answering a request about today's live execution.

The new docs, teaching example and visual assets were made with AI assistance. Keep authorship and fix provenance accurate.

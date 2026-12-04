"""Render the AI handoff and case index from PROJECTS.json; no network access."""
import argparse
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def render() -> dict[str,str]:
    project=json.loads((ROOT/'PROJECTS.json').read_text(encoding='utf-8'))
    cases=project['cases']
    summary=['# Case studies and recorded results','','[Home](../README.md) · [Reading guide](READING-GUIDE.md) · [Machine-readable catalog](../PROJECTS.json)','',
             'The labels distinguish original findings, known-bug reproductions, synthetic integration failures and educational faults. Counts belong to the stated experiment, not to the method as a whole.','',
             '| Project | Work classification | Current CI |','| --- | --- | --- |']
    for c in cases:
        summary.append(f"| [{c['name']}]({c['guide']}) | {c['classification']} | {c['ci']} |")
    for c in cases:
        summary += ['',f"## {c['name']}",'',f"**{c['classification_ru']}.** {c['finding_ru']}",'',c['limits_ru'],'',
                    f"**Что запускает CI:** {c['ci_ru']}",'',
                    f"[Читать кейс]({c['guide']}) · [Короткие строки]({c['readable_matrices']}) · [Доказательства]({c['evidence']})"]
    summary += ['', '## Reference, infrastructure and practice','',
                'The [FastAPI reference](REFERENCE-IMPLEMENTATION.md) is a private synthetic implementation with a public explanation. The [infrastructure plan](INFRASTRUCTURE.md) is separate. [Programming Practice]('+project['practice']['url']+') contains a new exercise scaffold, not completed security findings.','',
                'No result here assigns the author another researcher\'s findings. See [credits](../CREDITS.md).','']
    state={'schema_version':'0.1','method':'MatrixBound','method_version':'0.1','reviewed_date':project['reviewed_date'],
           'status_type':'Reviewed documentation snapshot; inspect live Actions for a new run',
           'source_catalog':'PROJECTS.json','case_count':len(cases),
           'runtime_in_this_repo':project['teaching_example'],
           'linked_project_modes':{c['repo']:c['ci'] for c in cases},
           'infrastructure':project['infrastructure'], 'practice':project['practice'],
           'agent_boundary_library':project['stopped_work']['agent_boundary_library'],
           'actions_url':'https://github.com/Keedz1Off/MatrixBound/actions/workflows/checks.yml'}
    ai=f'''# AI context: MatrixBound

Reviewed snapshot: **{project['reviewed_date']}**. This file is a handoff, not a live status feed.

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

- This repository has an executable fictional burger example with {project['teaching_example']['unit_tests']} unit tests. It uses no LLM/API key. The committed snapshot identifies the resolver's source hash; CI writes fresh observations and the run's source commit as artifacts.
- The catalog links {len(cases)} public case studies. Their CI modes differ. Most verify retained historical evidence; the policy lab runs its synthetic implementation. The LangGraph integration also includes separate local runtime suites.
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
'''
    return {'docs/CASES.md':'\n'.join(summary),'AI_CONTEXT.md':ai,'CURRENT_STATE.json':json.dumps(state,ensure_ascii=False,indent=2)+'\n'}


def main() -> None:
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    for relative,text in render().items():
        path=ROOT/relative
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8')!=text:
                raise SystemExit(f'Stale generated file: {relative}. Run python scripts/render_context.py')
        else:
            path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8')
    print('Context and case catalog are consistent.' if args.check else 'Context and case catalog refreshed.')


if __name__=='__main__':main()

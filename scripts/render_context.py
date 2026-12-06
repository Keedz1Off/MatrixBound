"""Render the AI handoff and case index from PROJECTS.json; no network access."""
import argparse
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def english_cases(project):
    lines=['# Case studies and recorded results','','[Русский](CASES.md) · **English**','',
           '[Home](../README.en.md) · [Reading guide (Russian)](READING-GUIDE.md) · [Machine-readable catalog](../PROJECTS.json)','',
           'The labels distinguish original findings, known-bug reproductions, synthetic integration failures and educational faults. Counts belong to the stated experiment, not to the method as a whole.','',
           '| Project | Work classification | Current CI |','| --- | --- | --- |']
    for case in project['cases']:
        lines.append(f"| [{case['name']}]({case['guide']}) | {case['classification']} | {case['ci']} |")
    for case in project['cases']:
        lines += ['',f"## {case['name']}",'',f"**{case['classification']}.** {case['finding']}",'',case['limits'],'',
                  f"**What CI runs:** {case['ci_details']}",'',
                  f"[Read the case]({case['guide']}) · [Readable rows]({case['readable_matrices']}) · [Evidence]({case['evidence']})"]
    lines += ['','## Reference, infrastructure and practice','',
              'The [FastAPI reference](REFERENCE-IMPLEMENTATION.en.md) is a private synthetic implementation with a public explanation. The [infrastructure section](INFRASTRUCTURE.en.md) is a WIP placeholder. [Programming Practice]('+project['practice']['url']+') contains a new exercise scaffold, not completed security findings.','',
              "No result here assigns the author another researcher's findings. See [credits](../CREDITS.en.md).",'']
    return '\n'.join(lines)


def render() -> dict[str,str]:
    project=json.loads((ROOT/'PROJECTS.json').read_text(encoding='utf-8'))
    cases=project['cases']
    summary=['# Кейсы и сохранённые результаты','','**Русский** · [English](CASES.en.md)','',
             '[Главная](../README.md) · [Как читать материалы](READING-GUIDE.md) · [Каталог для программ](../PROJECTS.json)','',
             'Здесь отдельно обозначены собственные находки, воспроизведения известных багов, нарушения в синтетических приложениях и учебные ошибки. Числа относятся к конкретному эксперименту, а не ко всему методу.','',
             '| Проект | Вид работы | Что запускает CI |','| --- | --- | --- |']
    for c in cases:
        summary.append(f"| [{c.get('name_ru',c['name'])}]({c['guide']}) | {c['classification_ru']} | {c['ci_ru']} |")
    for c in cases:
        summary += ['',f"## {c.get('name_ru',c['name'])}",'',f"**{c['classification_ru']}.** {c['finding_ru']}",'',c['limits_ru'],'',
                    f"**Что запускает CI:** {c['ci_ru']}",'',
                    f"[Читать кейс]({c['guide']}) · [Краткие строки матриц]({c['readable_matrices']}) · [Подтверждающие данные]({c['evidence']})"]
    summary += ['', '## Референсная реализация, инфраструктура и практика','',
                '[Референсный пример на FastAPI](REFERENCE-IMPLEMENTATION.md) — закрытая синтетическая реализация с публичным описанием. [Инфраструктурный раздел](INFRASTRUCTURE.md) пока содержит WIP-заглушку. В [Programming Practice]('+project['practice']['url']+') находится новая структура упражнений, а не завершённые исследования безопасности.','',
                'Результаты не приписывают автору находки других исследователей. Смотри [источники и влияния](../CREDITS.md).','']
    state={'schema_version':'0.1','method':'MatrixBound','method_version':'0.1','reviewed_date':project['reviewed_date'],
           'status_type':'Reviewed documentation snapshot; inspect live Actions for a new run',
           'source_catalog':'PROJECTS.json','case_count':len(cases),
           'runtime_in_this_repo':project['teaching_example'], 'graph_view':project.get('graph_view',{}),
           'linked_project_modes':{c['repo']:c['ci'] for c in cases},
           'infrastructure':project['infrastructure'], 'practice':project['practice'],
           'workflow_areas':project.get('workflow_areas',[]), 'navigation_updated':project.get('navigation_updated'),
           'agent_boundary_library':project['stopped_work']['agent_boundary_library'],
           'actions_url':'https://github.com/Keedz1Off/MatrixBound/actions/workflows/checks.yml'}
    areas_en='\n'.join('- **'+a['name']+'**: '+a['summary']+' [Workflow]('+a['guide']+').' for a in project['workflow_areas'])
    areas_ru='\n'.join('- **'+a['name']+'**: '+a['summary_ru']+' [Пайплайн]('+a['guide'].replace('AREAS.en.md','AREAS.md')+').' for a in project['workflow_areas'])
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

## Method applications

Navigation updated: {project["navigation_updated"]}. Cloud and Azure are documented adaptations, not implemented cloud labs.

{areas_en}

## Current implementation

- This repository has an executable fictional burger example with {project['teaching_example']['unit_tests']} unit tests. It uses no LLM/API key. The committed snapshot identifies the resolver's source hash; CI writes fresh observations and the run's source commit as artifacts.
- The catalog links {len(cases)} public case studies. Most verify retained historical evidence. The LangGraph integration also includes separate local runtime suites.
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
'''
    ai_en=ai.replace('# AI context: MatrixBound\n', '# AI context: MatrixBound\n\n[Русский](AI_CONTEXT.md) · **English**\n',1)
    for name in ['README','docs/METHOD','docs/CASES','CREDITS']:
        ai_en=ai_en.replace(f'`{name}.md`',f'`{name}.en.md`')
    ai_en=ai_en.replace('`docs/START-RU.md` and', '`docs/START-RU.md` (Russian) and')
    ai_en=ai_en.replace('`docs/READING-GUIDE.md`:','`docs/READING-GUIDE.md` (Russian):')
    ai_ru=(ROOT/'templates/AI_CONTEXT.ru.md.in').read_text(encoding='utf-8').format(
        reviewed_date=project['reviewed_date'],unit_tests=project['teaching_example']['unit_tests'],case_count=len(cases),areas_ru=areas_ru,navigation_updated=project['navigation_updated'])
    return {'docs/CASES.md':'\n'.join(summary),'docs/CASES.en.md':english_cases(project),
            'AI_CONTEXT.md':ai_ru,'AI_CONTEXT.en.md':ai_en,'CURRENT_STATE.json':json.dumps(state,ensure_ascii=False,indent=2)+'\n'}


def main() -> None:
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    for relative,text in render().items():
        path=ROOT/relative
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8')!=text:
                raise SystemExit(f'Stale generated file: {relative}. Run python scripts/render_context.py')
        else:
            path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8',newline='\n')
    print('Context and case catalog are consistent in both languages.' if args.check else 'Context and case catalog refreshed in both languages.')


if __name__=='__main__':main()

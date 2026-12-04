"""Check internal documentation and the example's recorded source binding.

This is not a target vulnerability scan or a complete JSON Schema validator.
Remote links are verified separately when publishing; this command is offline.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parents[1]


def main():
    errors=[]
    subprocess.run([sys.executable,str(ROOT/'scripts/render_context.py'),'--check'],check=True)
    projects=json.loads((ROOT/'PROJECTS.json').read_text(encoding='utf-8'))
    repos=[c['repo'] for c in projects['cases']]
    if len(repos)!=len(set(repos)):errors.append('Duplicate project catalog entry.')
    for c in projects['cases']:
        if not re.fullmatch('[a-f0-9]{40}',c['reviewed_repository_revision']):errors.append('Invalid reviewed revision: '+c['repo'])
    snapshot=json.loads((ROOT/'evidence/burger-snapshot.json').read_text(encoding='utf-8'))
    digest=hashlib.sha256((ROOT/'examples/burger/burger.py').read_bytes()).hexdigest()
    if snapshot['source_sha256']!=digest:errors.append('Burger snapshot is stale: run python scripts/refresh_burger_example.py and review the changes.')
    matrix=json.loads((ROOT/'examples/burger/matrix.json').read_text(encoding='utf-8'))
    schema=json.loads((ROOT/'spec/matrix.schema.json').read_text(encoding='utf-8'))
    expected={r['id']:r for r in snapshot['rows']}
    ids=[]
    required=set(schema['properties']['rows']['items']['required'])
    for row in matrix['rows']:
        ids.append(row['id'])
        if not required<=set(row):errors.append('Missing matrix fields: '+row['id'])
        observed=expected.get(row['id'])
        if observed is None:errors.append('Unknown example row: '+row['id']);continue
        outcome={'clear':'pass','violation':'fail','inconclusive':'inconclusive'}[observed['outcome']]
        if row['result']!=outcome:errors.append('Matrix/snapshot result disagreement: '+row['id'])
        if row['evidence_kind']!='runtime':errors.append('Wrong example evidence kind.')
        if row['observed']['accepted']!=observed['accepted']:errors.append('Acceptance disagreement: '+row['id'])
        for reference in row['evidence']:
            if not (ROOT/'examples/burger'/reference).resolve().is_file():errors.append('Missing example evidence: '+reference)
    if len(ids)!=len(set(ids)) or set(ids)!=set(expected):errors.append('Example row IDs disagree.')
    if matrix['revision']!='sha256:'+digest:errors.append('Example matrix source binding disagrees.')
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts:continue
        content=path.read_text(encoding='utf-8')
        content=re.sub(r'```.*?```','',content,flags=re.S)
        refs=re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)',content)
        refs+=re.findall(r'(?:src|srcset)="([^"]+)"',content)
        for ref in refs:
            if ref.startswith(('http:','https:','mailto:','#','data:')):continue
            target=unquote(ref.split('#',1)[0].split('?',1)[0])
            if target and not (path.parent/target).resolve().exists():errors.append(f'{path.relative_to(ROOT)}: missing {ref}')
    if errors:raise SystemExit('\n'.join(errors))
    print(f'Documentation paths, {len(repos)} case entries, generated context and {len(ids)} example rows are consistent.')


if __name__=='__main__':main()

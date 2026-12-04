"""Run the fictional example and regenerate its recorded matrix snapshot."""
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]


def main():
    subprocess.run([sys.executable,str(ROOT/'examples/burger/run_demo.py'),'--output',str(ROOT/'evidence/burger-snapshot.json')],cwd=ROOT,check=True)
    snapshot=json.loads((ROOT/'evidence/burger-snapshot.json').read_text(encoding='utf-8'))
    matrix={'schema_version':'0.1','id':'BURGER','target':'Fictional prepared recipes, inspected using the ingredient resolver','revision':'sha256:'+snapshot['source_sha256'],'configuration':'In-memory fictional ingredients; no model, HTTP, user files or real food assessment.','rows':[]}
    for row in snapshot['rows']:
        matrix['rows'].append({'id':row['id'],'boundary':'Order constraint -> prepared recipe and sauce components','invariant':'The final recipe contains no tomato.','scenario':'Inspect '+', '.join(row['recipe']),'oracle':'Expand catalog components and inspect known leaf ingredients; unknown or cyclic composition is inconclusive.','result':{'clear':'pass','violation':'fail','inconclusive':'inconclusive'}[row['outcome']],'evidence_kind':'runtime','provenance':'seeded_exercise' if row['id']!='BURGER-CONTROL' else 'control','observed':{'accepted':row['accepted'],'leaf_ingredients':row['leaf_ingredients'],'prohibited':row['prohibited'],'unresolved':row['unresolved']},'evidence':['../../evidence/burger-snapshot.json'],'limits':'Fictional data model only. A failing recipe invariant is not a real-world vulnerability; the unit tests pass when this violation is correctly recognized.'})
    (ROOT/'examples/burger/matrix.json').write_text(json.dumps(matrix,indent=2)+'\n',encoding='utf-8')
    print('Review the fresh snapshot and matrix before committing them.')


if __name__=='__main__':main()

from pathlib import Path
import json,sys,zipfile,csv
d=Path(__file__).parent
sys.path.insert(0,'samplers/public')
import objectives as o
import argparse
ap=argparse.ArgumentParser()
ap.add_argument('--data',type=Path,required=True)
ap.add_argument('--kit',type=Path,required=True)
args=ap.parse_args()
with zipfile.ZipFile(args.kit) as z:
 for k in ['samplers/public/objectives.py','samplers/public/OBJECTIVES.json','analysis/api/spec.json']:
  assert z.read(k)==Path(k).read_bytes()
models=json.loads(Path('analysis/api/spec.json').read_text())['models']
with (d/'graphs.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['name','n','edges','source_sha','matrix_sha'])
 for i,r in enumerate(models):
  assert all(o.SPEC[i][k]==r[k] for k in ['matrix_sha','source_sha'])
  n,u,*_=o.graph(i,args.data)
  print(r['name'],n,len(u));w.writerow([r['name'],n,len(u),r['source_sha'],r['matrix_sha']])
"""Regenerate the numerical results from retained Monte Carlo observations."""
from pathlib import Path
import argparse,sys,hashlib,subprocess,zipfile,json,shutil,os
import pandas as pd
BASE=Path(__file__).resolve().parent
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    if not __debug__:raise RuntimeError('Assertions required')
    pars=argparse.ArgumentParser(description=__doc__)
    pars.add_argument('--out',required=True,type=Path)
    pars.add_argument('--data',type=Path,help='Optional root directory for eight original source files')
    opt=pars.parse_args()
    root=opt.out.resolve()
    if root.is_relative_to(BASE):raise ValueError('Use a new folder outside the revision')
    root.mkdir(parents=True,exist_ok=False)
    registry=json.loads((BASE/'audit/inputs.json').read_text())
    for key,expected in registry.items():
        dest=(root/key).resolve()
        assert dest.is_relative_to(root)
        dest.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(BASE/key,dest)
        assert sha(dest)==expected,key
    if opt.data:
        kit=root/'source_check.zip'
        with zipfile.ZipFile(kit,'x') as z:
            for k in ['samplers/public/objectives.py','samplers/public/OBJECTIVES.json','analysis/api/spec.json']:
                z.write(BASE/k,k)
    print('Verified inputs',len(registry),flush=True)
    here=root/'revision'
    audit=here/'audit'
    audit.mkdir(parents=True)
    shutil.copytree(BASE/'figure_data',here/'source'/'figures')
    for pattern in ('*.py','*_provenance.json'):
        for p in (BASE/'audit').glob(pattern):shutil.copy2(p,audit/p.name)
    env=os.environ.copy()
    env.update(PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    steps=[]
    def run(*argv):
        name=Path(argv[0]).stem
        print('Checking',name,flush=True)
        with (root/(name+'.log')).open('wb') as log:
            r=subprocess.run([sys.executable,'-B',*map(str,argv)],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT)
        if r.returncode:raise RuntimeError((name,(root/(name+'.log')).read_text(encoding='utf8')[-1500:]))
        steps.append(name)
    run('analysis/legacy_replay.py','--out',audit/'legacy.json')
    data=['--data',opt.data.resolve()] if opt.data else []
    run(audit/'sources.py',*data)
    if opt.data:run(audit/'graphs.py','--kit',kit,*data)
    else:shutil.copyfile(BASE/'audit'/'graphs.csv',audit/'graphs.csv')
    for m in ('lineage','finite','paired','stats','crosscheck','scales','local','bootstrap','fixed'):
        run(audit/(m+'.py'))
    compared=[]
    for p in sorted(audit.glob('*.csv')):
        if p.name=='graphs.csv' and not opt.data:continue
        pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(BASE/'audit'/p.name),
                                      check_exact=False,rtol=1.e-10,atol=1.e-11)
        compared.append(p.name)
    for name in ['legacy','finite','lineage_detail','paired']:
        k=name+'.json'
        a,b=[json.loads(p.read_text(encoding='utf8')) for p in [audit/k,BASE/'audit'/k]]
        if name=='paired':
            for study,group in a.items():
                for col,z in group.items():
                    if isinstance(z,float):assert abs(z-b[study][col])<1.e-10
                    else:assert z==b[study][col]
        else:assert a==b,k
        compared.append(k)
    stat=dict(files=len(registry),input_registry=sha(BASE/'audit/inputs.json'),steps=steps,
              regenerated_tables_and_logs=compared,raw_source_files=8 if opt.data else 0,python=sys.version.split()[0])
    (root/'receipt.json').write_text(json.dumps(stat,indent=2),encoding='utf8')
    print('All checked',stat,flush=True)
if __name__=='__main__':main()


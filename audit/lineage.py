"""Reconcile training and evaluation units using archived data and the original fit map.
Run from the analysis kit root. Does not regenerate simulations or rewrite the source.
"""
from pathlib import Path
import sys, numpy as np, json, pandas as pd
sys.path.insert(0,str(Path('analysis').resolve()))
from legacy_replay import C, archived_fit, key, reg
from legacy_generate import panels, training, evaluation
A=Path('analysis/archive')
out=Path(__file__).resolve().parent
raw=pd.read_csv(A/'paths.csv',dtype=str).fillna('')
# Every call to archived_fit returns the exact reference of the archived dictionary.
# Distinct fits are counted by their paths in the JSON, not by numerical equality.
def objects(d,p=()):
    if not isinstance(d,dict):return
    if {'mu','sd','beta'}<=d.keys():
        yield id(d),'/'.join(p)
    else:
        for k,c in d.items():yield from objects(c,p+(k,))
lookup=dict(objects(C))
assert len(lookup)==73
plan=[
(30122401,'Initial CPU',[30122400]),(30122521,'Expanded CPU',[30122520]),
(30122501,'Expanded GPU',[30122500]),(30122502,'CPU to GPU',[]),(30122624,'GPU to CPU',[]),
(30122600,'Rate study',[]),(30122621,'Permuted and null labels',[30122610,30122612]),
(30122625,'Exploratory centering',[]),(30122622,'Feature comparison',[]),
(30122623,'Training sizes',[30122630,30122631,30122632]),
(30122701,'Fresh centering',[0]),(30122711,'Additional graphs',[0]),(30122801,'New seeds',[])]
def label(t):return '_'.join(map(str,t))
fits_seen={};in_seen=set();rows=[];details=[];qset=training()
obs=evaluation()
with np.load(A/'regenerated.npz',allow_pickle=False) as z:
    for tag,title,inputs in plan:
        subset=raw[raw.tag==str(tag)].to_dict(orient='records')
        keys={key(d) for d in subset}
        assert keys=={k for k in obs if k[0]==tag}
        assert all(len(z[label(k)])==128 for k in keys)
        refs={lookup[id(archived_fit(tag,r['model'],r['arm']))] for r in subset}
        new=refs-set(fits_seen)
        sources=sorted({fits_seen[k] for k in refs-new})
        fits_seen.update({k:title for k in new})
        # Tag 0 denotes serialized aliases for the fresh and extension fits.
        train={label((t,i,0,0,0)) for t in inputs for i in panels[tag]}
        assert not train.intersection(in_seen)
        in_seen.update(train)
        n=sum(len(z[t]) for t in train)
        rows.append((tag,title,len(train),n,len(new),len(keys),len(subset),' | '.join(sources)))
        details.append(dict(study=title,new_fit_paths=sorted(new),reused_fit_paths=sorted(refs-new),new_training_keys=sorted(train)))
    assert set(z.files)==in_seen|{label(k) for k in obs}
    assert {label(k) for k in qset}=={k for k in in_seen if not k.startswith('0_')}
assert set(lookup.values())==set(fits_seen)
tab=pd.DataFrame(rows,columns='tag study samples quartets fits streams records reused_fits_from'.split())
totals=tab.iloc[:,2:7].sum().tolist()
assert totals==[53,18048,73,1712,2012],totals
tab.to_csv(out/'lineage.csv',index=False)
(out/'lineage_detail.json').write_text(json.dumps(details,indent=2),encoding='utf8')
print(tab.to_string(index=False))
print(totals)
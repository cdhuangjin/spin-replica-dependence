"""Map the eight recorded source digests to stable source locations.
Reconstruct without downloading. Set --data for independent raw-file verification.
"""
from pathlib import Path
import argparse,csv,hashlib,json
out=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--data',type=Path)
args=ap.parse_args()
rows=json.loads(Path('samplers/public/OBJECTIVES.json').read_text())
src={
'Z8':('https://doi.org/10.5281/zenodo.7250436','7250436','couplings.tar.gz','couplings/484-z8.txt',''),
'Glass678':('https://doi.org/10.5281/zenodo.16547191','16547191','SpinGlassData.zip','SpinGlassData/N_678_realization_1/J.npz',''),
'G11':('https://web.stanford.edu/~yyye/yyye/Gset/G11','Gset, SHA-256 pinned','G11','','')}
for ref in ('8.1','d1639b4e'):
    r=json.loads((out/(ref+'_provenance.json')).read_text())
    for item in r['files']:
        name,=[x['name'] for x in rows if x['file'].endswith('/'+Path(item['path']).name)]
        assert item['match']
        src[name]=(r['url'].replace('api.github.com/repos','github.com')+'/blob/'+r['sha']+'/'+item['path'],
                   r['sha'],item['path'],'',item['blob'])
assert len(rows)==len(src)==8
content=[]
for i,z in enumerate(rows):
    url,version,path,member,blob=src[z['name']]
    if args.data:
        f=args.data/z['file']
        assert f.is_file()
        with f.open('rb') as handle:
            assert hashlib.file_digest(handle,'sha256').hexdigest()==z['source_sha']
        if blob:
            raw=f.read_bytes()
            assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
    content.append([i,z['name'],url,version,path,member,z['file'],z['source_sha'],z['matrix_sha'],blob])
with (out/'sources.csv').open('w',encoding='utf8',newline='') as handle:
    writer=csv.writer(handle)
    writer.writerow('index system url revision upstream_path archive_member kit_relative_file source_sha matrix_sha git_blob'.split())
    writer.writerows(content)
print('Mapped sources',len(src),'Checked against local files',bool(args.data))
"""Restore only catalogued audio from an existing free GitHub Release."""
from pathlib import Path
import argparse,hashlib,json,tempfile,urllib.request,zipfile,shutil

ROOT=Path(__file__).resolve().parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('project',help='slug from catalog.json');a=ap.parse_args()
    projects=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    p=next((p for p in projects if p['slug']==a.project),None)
    if p is None:raise SystemExit('Unknown project: '+a.project)
    files=p['audio_files']
    if not files:print('This public project has no downloadable audio.');return
    dest=ROOT/'projects'/p['slug']
    pending=[f for f in files if not (dest/f['path']).exists() or sha(dest/f['path'])!=f['sha256']]
    if not pending:print('All audio already present and verified.');return
    manifest=json.loads((ROOT/'release-manifest.json').read_text(encoding='utf-8'))
    package=next(f for f in manifest['assets'] if f['asset']==p['package_asset'])
    url=manifest['repository']+'/releases/download/'+manifest['tag']+'/'+package['asset']
    with tempfile.TemporaryDirectory(prefix='code-video-media-') as td:
        archive=Path(td)/'project.zip'
        req=urllib.request.Request(url,headers={'User-Agent':'CodeAnimationFilms/1.0'})
        with urllib.request.urlopen(req,timeout=120) as response,archive.open('wb') as out:shutil.copyfileobj(response,out)
        if archive.stat().st_size!=package['bytes'] or sha(archive)!=package['sha256']:raise RuntimeError('Archive integrity check failed')
        with zipfile.ZipFile(archive) as z:
            for f in pending:
                target=(dest/f['path']).resolve()
                if not target.is_relative_to(dest.resolve()):raise ValueError('Invalid catalog path')
                member='projects/'+p['slug']+'/'+f['path']
                info=z.getinfo(member)
                if info.file_size!=f['bytes']:raise RuntimeError('Unexpected audio size')
                target.parent.mkdir(parents=True,exist_ok=True)
                with z.open(info) as src,target.open('wb') as out:shutil.copyfileobj(src,out)
                if sha(target)!=f['sha256']:target.unlink();raise RuntimeError('Audio integrity check failed')
                print('Restored:',f['path'])
    print('Audio restored and verified.')

if __name__=='__main__':main()

"""Check and render one archived HyperFrames project with one headless worker."""
from pathlib import Path
import argparse,json,os,shutil,subprocess

ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('project');ap.add_argument('--version',type=int);ap.add_argument('--output');a=ap.parse_args()
    rows=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    p=next((p for p in rows if p['slug']==a.project),None)
    if not p or not p['source_dirs']:raise SystemExit('Choose an individual project from catalog.json')
    if a.project=='anime-study':raise SystemExit('Anime.js study uses studyTimeline.seek; see the project notes.')
    n=(a.version-1) if a.version else len(p['source_dirs'])-1
    if not 0<=n<len(p['source_dirs']):raise SystemExit('Unknown source version')
    project=ROOT/'projects'/p['slug']/p['source_dirs'][n]
    browser=os.environ.get('HYPERFRAMES_BROWSER_PATH')
    if not browser and os.name=='nt':
        candidates=list((Path(os.environ.get('LOCALAPPDATA',''))/'ms-playwright').glob('chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe'))
        if candidates:browser=str(sorted(candidates)[-1])
    if not browser or not Path(browser).is_file() or 'headless' not in Path(browser).name.lower():raise SystemExit('Set HYPERFRAMES_BROWSER_PATH to an installed dedicated chrome-headless-shell executable. No visible browser is launched.')
    if not shutil.which('ffmpeg') or not shutil.which('node'):raise SystemExit('Install the free Node.js 22+ and FFmpeg tools first.')
    required=[f for f in p['audio_files'] if f['path'].startswith(p['source_dirs'][n]+'/')]
    if any(not (ROOT/'projects'/p['slug']/f['path']).is_file() for f in required):raise SystemExit('Restore audio first: python tools/restore_media.py '+p['slug'])
    pkg=json.loads((project/'package.json').read_text(encoding='utf-8'));cmd=pkg['scripts']['check'];import re
    pin=re.search(r'hyperframes@([0-9.]+)',cmd)
    if not pin:raise SystemExit('No pinned HyperFrames version in this archive.')
    npx=shutil.which('npx.cmd' if os.name=='nt' else 'npx')
    if not npx:raise SystemExit('npx is required.')
    env=os.environ.copy();env['HYPERFRAMES_BROWSER_PATH']=browser
    base=[npx,'--yes','hyperframes@'+pin.group(1)]
    subprocess.run(base+['check'],cwd=project,env=env,check=True)
    output=Path(a.output).resolve() if a.output else ROOT/'local-renders'/(p['slug']+'.mp4')
    output.parent.mkdir(parents=True,exist_ok=True)
    fps='24' if p['public_videos'][-1]['meta']['fps']=='24/1' else '30'
    subprocess.run(base+['render','--fps',fps,'--quality','delivery','--workers','1','--output',str(output)],cwd=project,env=env,check=True)
    print(output)

if __name__=='__main__':main()

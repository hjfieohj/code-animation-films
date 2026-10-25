"""Offline render of the attributed Anime.js study; no visible browser."""
from pathlib import Path
import argparse,functools,http.server,math,os,subprocess,threading
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default=str(ROOT/'local-renders/anime-study.mp4'));a=ap.parse_args()
    browser_path=os.environ.get('HYPERFRAMES_BROWSER_PATH')
    if not browser_path and os.name=='nt':
        found=sorted((Path(os.environ.get('LOCALAPPDATA',''))/'ms-playwright').glob('chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe'))
        if found:browser_path=str(found[-1])
    if not browser_path or 'headless' not in Path(browser_path).name.lower():raise SystemExit('Set HYPERFRAMES_BROWSER_PATH to a dedicated chrome-headless-shell executable.')
    project=ROOT/'projects/anime-study/source';output=Path(a.output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(project)))
    th=threading.Thread(target=server.serve_forever,daemon=True);th.start();encoder=None
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True,executable_path=browser_path)
            try:
                page=browser.new_page(viewport={'width':1280,'height':720},device_scale_factor=1)
                page.goto(f'http://127.0.0.1:{server.server_port}/',wait_until='networkidle')
                page.wait_for_function('window.studyTimeline && window.studyTimeline.duration>0');page.evaluate('document.fonts.ready')
                duration=page.evaluate('studyTimeline.duration');fps=30
                encoder=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-vcodec','png','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart',str(output)],stdin=subprocess.PIPE)
                for i in range(math.ceil(duration/1000*fps)):
                    page.evaluate('(t)=>studyTimeline.seek(t)',min(i*1000/fps,duration))
                    encoder.stdin.write(page.screenshot())
                encoder.stdin.close()
                if encoder.wait():raise RuntimeError('FFmpeg failed')
            finally:browser.close()
    finally:
        if encoder and encoder.poll() is None:encoder.terminate();encoder.wait()
        server.shutdown();server.server_close();th.join(timeout=5)
    print(output)

if __name__=='__main__':main()

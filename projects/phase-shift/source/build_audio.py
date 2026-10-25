from pathlib import Path
import json,subprocess
import numpy as np
from scipy import signal
P=Path(__file__).resolve().parent;TL=json.loads((P/'timeline.json').read_text(encoding='utf-8'));SR=48000;D=TL['duration'];B=TL['beat'];n=int(SR*D);rng=np.random.default_rng(261026)
music=np.zeros((n,2));drums=np.zeros((n,2));fx=np.zeros((n,2))
def add(bus,a,t,g=1,pan=0):
 i=round(t*SR);a=np.asarray(a)
 if i<0:a=a[-i:];i=0
 k=min(len(a),n-i)
 if k<=0:return
 if a.ndim==1:a=a[:k,None]*np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)])
 bus[i:i+k]+=a[:k]*g
def tt(d):return np.arange(round(d*SR))/SR
def hz(m):return 440*2**((m-69)/12)
def filt(x,f=2400):return signal.sosfilt(signal.butter(2,f,fs=SR,output='sos'),x)
def bass(m,d=.32):
 t=tt(d);f=hz(m);a=np.sin(2*np.pi*f*t)+.18*np.sin(4*np.pi*f*t)+.08*np.sin(6*np.pi*f*t);return np.tanh(a*1.4)*np.minimum(t/.008,1)*np.exp(-t*6)
def key(m,d=.42):
 t=tt(d);f=hz(m);a=np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*f*2*t)*np.exp(-t*8));return filt(a*np.minimum(t/.009,1)*np.exp(-t*7),3500)
def kick():
 t=tt(.45);ph=2*np.pi*(45*t+90*.022*(1-np.exp(-t/.022)));return np.sin(ph)*np.exp(-t*11)+rng.normal(0,.12,len(t))*np.exp(-t*130)
def clap():
 t=tt(.18);a=rng.normal(0,1,len(t));a=a-filt(a,850);env=np.exp(-t*31)+.4*np.exp(-np.maximum(0,t-.018)*80)*(t>.018);return a*env*.28
def hat(open_=False):
 t=tt(.13 if open_ else .055);a=rng.normal(0,1,len(t));a=a-filt(a,6500);return a*np.exp(-t*(32 if open_ else 95))*.12
chords=[[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]]
for bar in range(16):
 start=bar*B*4;section=bar//2;ch=chords[(bar//2)%4]
 # Warm stereo pad; no perpetual metallic high arpeggio.
 t=tt(B*4+.45);pad=np.zeros((len(t),2))
 for j,m in enumerate(ch):
  f=hz(m);env=np.minimum(t/.16,1)*np.minimum(np.maximum(0,(B*4+.45-t)/.38),1)
  for c,det in enumerate([.9985,1.0015]):pad[:,c]+=(np.sin(2*np.pi*f*det*t)+.10*np.sin(2*np.pi*f*2*t))*env*.11
 for c in range(2):pad[:,c]=filt(pad[:,c],1600)
 add(music,pad,start,.48 if section in [0,4,7] else .32)
 for j in range(4):
  at=start+j*B
  if section>0 or j in [0,2]:add(drums,kick(),at,.70 if section in [2,5,6] else .52)
  if j in [1,3] and section not in [0,4,7]:add(drums,clap(),at,.53)
  if section not in [0,4]:
   add(drums,hat(),at+B*.5,.30,(-1 if j%2 else 1)*.35)
   if section in [2,3,5]:add(drums,hat(),at+B*.75,.12,.4)
  root=ch[0]-12;add(music,bass(root if j%2==0 else root+7),at,.34 if section>0 else .18)
  if section in [1,2,3,6,7]:
   motif=[0,2,1,3,2,1,3,1];idx=(bar%2)*4+j;m=ch[motif[idx]]+12
   add(music,key(m),at+B*.5,.12 if section<6 else .17,(-1 if j%2 else 1)*.46)
   if section==3:add(music,key(ch[(j+1)%4]+12,.25),at+B*.75,.055,.55)
for i,a in enumerate(TL['hits']):
 if i:
  t=tt(.7);boom=np.sin(2*np.pi*(34*t+38*.06*(1-np.exp(-t/.06))))*np.exp(-t*7);add(fx,boom,a,.45)
  t=tt(.25);aNoise=filt(rng.normal(0,1,len(t)),4800)*np.exp(-t*22);add(fx,aNoise,a,.065)
 if i>0:
  t=tt(.65);rise=filt(rng.normal(0,1,len(t)),4000)*(t/.65)**2;add(fx,rise,a-.65,.045,(-1 if i%2 else 1)*.6)
# One spectral crystal chime and one resolving lower tone, not repeated per statistic/beat.
add(fx,key(86,1.0),15,.11,-.3);add(fx,key(74,1.0),26.25,.085,.3)
sc=np.ones(n)
for i in range(64):
 idx=round(i*B*SR);k=min(round(.16*SR),n-idx);sc[idx:idx+k]*=1-.34*np.exp(-np.arange(k)/(SR*.052))
mix=music*sc[:,None]+drums+fx
# Small cross-channel delays create width without smearing drum hits.
delay=int(.1875*SR);mix[delay:,0]+=music[:-delay,1]*.10;mix[delay:,1]+=music[:-delay,0]*.10
for a,b in TL['silences']:
 i,j=round(a*SR),round(b*SR);edge=round(.008*SR);mix[max(0,i-edge):i]*=np.linspace(1,0,edge)[:,None];mix[i:j]=0
mix*=np.minimum(np.arange(n)/(SR*.012),1)[:,None];mix*=np.minimum((n-1-np.arange(n))/(SR*.28),1)[:,None]
mix=np.tanh(mix*1.1)
out=P/'assets/score.wav';r=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),'-c:a','pcm_s16le',str(out)],input=mix.astype(np.float32).tobytes(),check=True)
(P/'references/audio-ledger.json').write_text(json.dumps({'type':'original local procedural electronic score','bpm':128,'duration':D,'source':'build_audio.py','seed':261026,'paid_api_calls':0,'vocals':False,'same_timeline':'timeline.json','silences':TL['silences']},indent=2),encoding='utf-8');print('Original 30s/128BPM stereo score built',flush=True)

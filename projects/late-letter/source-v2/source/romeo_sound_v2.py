"""Deterministic, original chamber score and physical-model foley for R&J v2.

Only replaces music.wav, ambience.wav and mix-reference.wav. All voice bytes,
dialogue alignment, subtitle timing and lip envelopes are preserved.
No external recordings, generated-provider audio or copied music are used.
"""
from pathlib import Path
import hashlib, json, math, re, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import maximum_filter1d, gaussian_filter1d

P = Path(__file__).resolve().parent
R = P.parent
A = R / 'assets'
T = json.loads((R / 'TIMELINE.json').read_text(encoding='utf-8'))
D = float(T['duration'])
FS = 24000
OUT_FS = 48000
N = round(D * FS)
rng = np.random.default_rng(20261021)
music = np.zeros((N, 2), np.float32)
amb = np.zeros((N, 2), np.float32)
events = []

def fingerprint(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

preserved = {p.relative_to(R).as_posix(): fingerprint(p) for p in [
    A/'dialogue.wav', R/'TIMELINE.json', R/'LIP-ENVELOPES.json',
    R/'SCRIPT.json', R/'中文字幕.srt']}

def freq(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

def envelope(n, attack=.02, release=.15):
    e = np.ones(n, np.float32)
    a = min(n, max(1, round(attack * FS)))
    b = min(n, max(1, round(release * FS)))
    e[:a] *= np.sin(np.linspace(0, np.pi/2, a)) ** 2
    e[-b:] *= np.sin(np.linspace(np.pi/2, 0, b)) ** 2
    return e

def add(track, when, mono, level=1., pan=0.):
    i = round(when * FS)
    if i < 0:
        mono = mono[-i:]; i = 0
    end = min(N, i + len(mono))
    if end <= i: return
    mono = mono[:end-i] * level
    pan = min(.95, max(-.95, pan))
    track[i:end, 0] += mono * math.sqrt((1-pan)/2)
    track[i:end, 1] += mono * math.sqrt((1+pan)/2)

def piano(midi, dur=4., velocity=1., felt=True):
    """Damped, inharmonic double-string model with a softened hammer transient."""
    n = round(dur*FS); tt = np.arange(n, dtype=np.float64)/FS
    f = freq(midi)
    z = np.zeros(n, np.float64)
    # Slightly inharmonic partials decay faster as their order rises. Detuning
    # is subtle and constant, unlike an electronic vibrato over every note.
    inharm = .000075 if midi >= 48 else .000045
    for h in range(1, 9):
        hf = f*h*math.sqrt(1+inharm*h*h)
        decay = (.55 + .15*h) * (1 + max(midi-58,0)/90)
        amp = (1/h**1.65) * math.exp(-h*(.16 if felt else .09))
        phase = .13*h
        z += amp * (.64*np.sin(2*np.pi*hf*tt+phase)
                     + .36*np.sin(2*np.pi*hf*1.0009*tt+phase+.035)) * np.exp(-tt*decay)
    z *= envelope(n,.008,.28)
    return (z * velocity).astype(np.float32)

def bowed(midi, dur, velocity=1., register='viola'):
    """Three slightly separated harmonic voices, slow bow and vibrato onset."""
    n = round(dur*FS); tt = np.arange(n,dtype=np.float64)/FS
    f = freq(midi); z = np.zeros(n,np.float64)
    for vi, cents in enumerate([-3.2,.3,3.8]):
        vib = .0015*np.sin(2*np.pi*(4.8+.17*vi)*tt+vi)*np.minimum(tt/.9,1)
        phase = 2*np.pi*f*(2**(cents/1200))*tt + vib*f/4.8
        tone = np.zeros(n,np.float64)
        for h in range(1,9):
            # Dark, rounded bow spectrum; no high sawtooth buzz.
            a = (1/h**1.3)*math.exp(-h*.19)
            tone += a*np.sin(h*phase+vi*.18)
        z += tone/3
    e = envelope(n, min(.62,dur*.2), min(.85,dur*.32))
    e *= .90 + .10*np.sin(np.pi*np.minimum(tt/dur,1))
    return (z*e*velocity).astype(np.float32)

def flute(midi,dur,velocity=1.):
    n=round(dur*FS); tt=np.arange(n,dtype=np.float64)/FS; f=freq(midi)
    ph=2*np.pi*f*tt + .002*f/5*np.sin(2*np.pi*5*tt)*np.minimum(tt/.5,1)
    z=np.sin(ph)+.12*np.sin(ph*2)+.035*np.sin(ph*3)
    return (z*envelope(n,.17,min(.35,dur*.25))*velocity).astype(np.float32)

def pizz(midi,dur=1.2):
    n=round(dur*FS);tt=np.arange(n,dtype=np.float64)/FS;f=freq(midi)
    z=sum(np.sin(2*np.pi*f*h*tt)*np.exp(-tt*(3.6+h*.8))/h**1.7 for h in range(1,7))
    return (z*envelope(n,.006,.10)).astype(np.float32)

def struck(midi,dur=3.5):
    n=round(dur*FS);tt=np.arange(n,dtype=np.float64)/FS;f=freq(midi)
    ratios=[1,2.01,2.76,4.04,5.43]
    z=sum(np.sin(2*np.pi*f*ratio*tt)*math.exp(-k*.8)*np.exp(-tt*(.7+k*.22)) for k,ratio in enumerate(ratios))
    return (z*envelope(n,.01,.5)).astype(np.float32)

def phrase(start,notes,beat,level=.035,inst='piano',pan=.15):
    """notes = (MIDI or None, length in beats), articulated legato as specified."""
    cursor=start
    for j,(midi,length) in enumerate(notes):
        duration=beat*length
        if midi is not None:
            human=.006*math.sin(j*1.77)
            if inst=='flute': sig=flute(midi,max(.3,duration*.91))
            elif inst=='bowed': sig=bowed(midi,max(.4,duration*1.06))
            else: sig=piano(midi,max(2.1,duration+1.6))
            add(music,cursor+human,sig,level*(1+.055*math.sin(j*2.2)),pan)
        cursor+=duration

def pad(start,notes,duration,level=.018):
    for j,note in enumerate(notes):
        add(music,start+.018*j,bowed(note,duration),level,[ -.48,.24,.52,-.23][j%4])

def chord(start,notes,level=.022,duration=4.2):
    for j,note in enumerate(notes):
        add(music,start+j*.022,piano(note,duration),level*(1-j*.08),-.35+j*.25)

def cue(t,label,kind='foley',duration=0):
    events.append(dict(time=round(t,3),duration=round(duration,3),kind=kind,label=label))

# The recurring motif is written from scratch: a rising second, minor third,
# held fifth, then a descending response. It returns incomplete at the crypt.
THEME=[(62,1),(64,1),(65,2),(69,2),(67,1),(65,1),(64,2),(62,2)]

# I. City: suspended fifths and sparse piano, leaving the opening narration room.
pad(.25,[38,45,53],7.8,.018)
phrase(.6,[(62,2),(None,2),(64,1),(65,3)],.86,.026,pan=.22)
pad(6.6,[34,41,53],6.5,.014)
chord(9.1,[53,57,62],.016)

# II. Ball: a real 3/4 arrangement with bass on one, harp-like piano on two/three.
# Each 4-bar phrase has a destination and hand-voiced contrary-motion chords.
ball=12.932; beat=60/104; bar=beat*3
ball_chords=[(50,[57,62,65]),(46,[58,62,65]),(53,[57,60,65]),(48,[55,60,64]),
             (50,[57,62,65]),(46,[58,62,65]),(43,[58,62,67]),(45,[57,61,64]),
             (50,[57,62,65]),(53,[57,60,65]),(46,[58,62,65]),(45,[57,61,64])]
for j,(bass,upper) in enumerate(ball_chords):
    st=ball+j*bar
    add(music,st,pizz(bass-12,1.6),.039,-.24)
    chord(st+beat,upper,.021,2.8);chord(st+2*beat,upper,.014,2.3)
    if j%2==0: pad(st,[upper[0],upper[-1]],bar*2+.25,.010)
phrase(ball+.12,[(69,1),(67,1),(65,1),(64,1),(65,2),(62,2),(None,1),
                (65,1),(67,1),(69,1),(70,2),(69,1),(67,2),(65,1),
                (64,1),(65,1),(67,1),(69,2),(65,1),(62,3)],beat,.025,'flute',.34)
phrase(ball+14.0,[(65,1),(67,1),(69,2),(67,1),(65,1),(64,2),(62,2)],beat,.025,pan=-.26)
cue(ball,'舞会三拍开始','music')

# III. Surnames: the dance stops, the air changes. One low harmony appears later.
pad(38.1,[38,45,52],5.0,.012)
add(music,40.35,piano(61,3.4),.017,.12)
cue(34.392,'舞曲撤下，姓氏揭晓留白','music')

# IV. Balcony: unhurried 6/8-feeling lines; no metronomic ostinato throughout.
moon_ch=[(43.15,[38,53,57,62]),(49.2,[34,53,58,62]),(55.3,[41,53,57,60]),
         (61.4,[45,52,57,61]),(66.3,[38,53,57,62])]
for st,notes in moon_ch:
    pad(st,notes,6.6,.012)
    chord(st+.32,notes[1:],.019,5.0)
    add(music,st+2.55,piano(notes[2]+12,4),.016,.4)
phrase(44.2,THEME,.79,.027,'piano',-.22)
phrase(56.15,[(69,1.5),(67,.5),(65,2),(64,2),(62,2),(None,2),(65,2),(64,2)],.83,.018,'flute',.34)
phrase(65.4,[(62,1),(64,1),(65,2),(69,3)],.66,.023,'piano',.15)

# V. Wedding: an open, warming voicing answers the promise; church bell in foley.
for st,notes in [(70.4,[41,53,57,60]),(75.3,[46,53,58,62]),(80.2,[48,55,60,64])]:
    pad(st,notes,5.6,.015)
    chord(st+.42,notes[1:],.025,4.3)
phrase(72.05,[(65,2),(67,1),(69,3),(72,2),(69,1),(67,3)],.72,.027,'flute',.28)
chord(83.9,[45,57,61,64],.013,2.0)

# VI. Duel: low short bowed pulses, uneven groupings and a sharp loss of momentum.
for j,tt in enumerate([85.252,85.79,86.33,86.87,87.68,88.22,88.76,89.3,90.11,90.65,91.19,91.73,92.54]):
    midi=[38,38,45,38,41,38,45][j%7]
    add(music,tt,bowed(midi,.63),.032,(-.25 if j%2 else .25))
    if j%3==0:add(music,tt,piano(midi-12,2),.029,-.1)
pad(88.0,[50,53,61],4.3,.015)
chord(93.1,[38,45,53],.033,4.2)
cue(85.252,'决斗短脉冲开始','music')

# VII. Exile and the arranged marriage: theme stretched, low counterline.
for st,notes in [(95.25,[34,46,53,62]),(101.8,[38,50,57,60]),
                 (108.3,[43,50,58,62]),(114.6,[45,52,57,61])]:
    pad(st,notes,7.1,.013)
    chord(st+.5,notes[1:],.018,5)
phrase(96.4,[(65,2),(64,2),(62,3),(None,1),(60,2),(62,3)],.90,.024,'bowed',-.25)
phrase(109.2,[(69,1),(67,2),(65,2),(64,3),(None,1),(61,2)],.91,.021,'piano',.28)

# VIII. Friar's plan: hesitant bright notes against unresolved bass.
for st,notes in [(119.4,[43,50,58,62]),(126.5,[45,52,57,61])]:
    pad(st,notes,7.2,.011)
    chord(st+.7,notes[1:],.019,5.0)
phrase(120.5,[(62,2),(65,2),(64,2),(None,1),(62,2),(61,2),(64,2)],.85,.022,'piano',.15)
add(music,131.1,flute(69,2.0),.013,.35)

# IX. The letter: quiet low strings punctuated by tense pizzicato, carried by rain.
pad(133.60,[38,45,52],7.6,.012)
for j,tt in enumerate([134.05,135.22,136.39,138.03,139.2,140.37]):
    add(music,tt,pizz([38,45,41,38,45,37][j],1.6),.025,-.15+j*.04)
chord(141.5,[37,49,57],.024,4.1)
pad(143.5,[38,45,53],5.2,.008)
add(music,146.1,piano(62,4),.019,.18)

# X. Crypt: isolated pairs and almost no pulse. Silence is part of the score.
pad(148.9,[38,45],8.7,.010)
add(music,151.0,piano(65,5),.018,-.20)
add(music,154.8,piano(64,5),.017,.22)
pad(158.55,[34,46,53],7.3,.008)
add(music,161.8,piano(62,4.5),.015,.15)
add(music,166.55,piano(61,5.3),.019,-.12)
pad(167.4,[38,45],3.8,.007)
cue(172.092,'朱丽叶醒来：音乐近乎撤空','music',4.116)

# XI. Recognition: motif played as isolated incomplete fragments, not a climax.
add(music,176.45,piano(65,4.9),.016,.22)
add(music,179.2,piano(64,4.9),.017,-.20)
pad(182.15,[34,46,53,62],7.8,.009)
phrase(184.2,[(65,2),(64,2),(62,3)],1.03,.019,'bowed',-.25)
add(music,189.4,piano(57,3),.012,.22)
cue(191.620,'最后呼唤：配乐完全静默','music',3.140)

# XII. Dawn: unfulfilled cadence. The final F-major colour does not erase D-minor.
for st,notes in [(194.92,[34,46,53,62]),(200.1,[41,53,57,60]),(205.4,[48,55,62,64]),(210.2,[38,50,57,65])]:
    pad(st,notes,min(6.2,D-st),.018)
    chord(st+.18,notes[1:],.023,5.5)
phrase(195.9,[(62,1),(64,1),(65,2),(69,2),(67,1),(65,1),(64,2),(62,2)],.83,.027,'piano',-.22)
phrase(206.3,[(65,2),(64,2),(62,4)],1.0,.021,'flute',.3)
chord(211.4,[50,57,62,65],.028,3.8)

# A room with short, diffuse stereo reflections (not a ping-pong echo).
def room(track,amount=.16):
    dry=track.copy()
    for delay,weight in [(.047,.21),(.073,.18),(.109,.15),(.163,.12),(.229,.10),(.317,.08),(.433,.06),(.587,.04)]:
        dd=round(delay*FS)
        low=sosfilt(butter(1,2600,fs=FS,output='sos'),dry[:-dd,::-1],axis=0)
        track[dd:] += (low*amount*weight).astype(np.float32)
    return track

room(music,.55)

def bandnoise(dur,lo,hi):
    n=round(dur*FS)
    y=sosfilt(butter(2,[lo,hi],btype='bandpass',fs=FS,output='sos'),rng.normal(0,1,n))
    y=y/max(.05,float(np.std(y)))
    return y.astype(np.float32)

def wash(st,end,level,lo,hi,pan=0):
    dur=end-st;z=bandnoise(dur,lo,hi);tt=np.arange(len(z))/FS
    z*=envelope(len(z),min(1.2,dur*.2),min(1.5,dur*.25))
    z*=.7+.17*np.sin(tt*1.37)+.13*np.sin(tt*.43+.8)
    add(amb,st,z,level,pan)

def step(t,pan=0,level=.021):
    tt=np.arange(round(.23*FS))/FS
    low=np.sin(2*np.pi*(84-30*tt)*tt)*np.exp(-tt*27)
    grit=bandnoise(.23,400,1900)*np.exp(-tt*29)*.13
    add(amb,t,(low+grit)*envelope(len(tt),.003,.04),level,pan)
    cue(t,'石路脚步')

def knock(t,pan=-.2,level=.046):
    tt=np.arange(round(.31*FS))/FS
    z=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d)*a for f,d,a in [(145,18,1),(327,30,.38),(612,46,.12)])
    z*=envelope(len(z),.002,.05)
    add(amb,t,z,level,pan);cue(t,'木门敲击')

def metal(t,pan,level=.026):
    tt=np.arange(round(.9*FS))/FS
    z=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d)*a for f,d,a in [(713,9,1),(1081,12,.58),(1597,15,.31),(2347,18,.12)])
    z*=envelope(len(z),.003,.12)
    add(amb,t,z,level,pan);cue(t,'刀剑相接')

def smallglass(t,level=.016):
    tt=np.arange(round(.56*FS))/FS
    z=(np.sin(2*np.pi*1213*tt)+.28*np.sin(2*np.pi*2036*tt)) * np.exp(-tt*14)
    z*=envelope(len(z),.002,.08)
    add(amb,t,z,level,.13);cue(t,'小瓶轻触石面')

# Exterior depth and stage-specific room texture, each layer fades naturally.
wash(0,12.9,.0032,90,830,-.2)
wash(0,12.9,.0017,260,1500,.35)
wash(12.94,34.0,.0010,190,1050,-.1)
wash(42.8,70.5,.0023,110,730,-.25)
wash(42.8,70.5,.0014,300,1600,.4)
wash(94.9,102.5,.0031,90,880,-.2)
wash(102.6,119.4,.0007,120,570,.25)
wash(148.75,191.35,.00065,80,520,-.3)
wash(194.8,D,.0020,160,1000,.3)

# Ballroom shoes are low and irregular so their rhythm supports, not crowds, 3/4.
for j,tt in enumerate([14.42,15.55,17.86,20.19,23.64,27.1,30.56,32.88]):
    step(tt,(-.3 if j%2 else .32),.007)

# Distant church bells: low-gain modal partials, no piercing high-register chime.
for tt,note,lev in [(1.6,50,.014),(70.55,65,.016),(75.15,60,.012),(195.10,50,.017)]:
    add(amb,tt,struck(note,5.4),lev,.4);cue(tt,'远处钟声')

for tt,pan in [(86.70,-.32),(88.55,.3),(90.42,-.12)]:metal(tt,pan)
for j,tt in enumerate([95.35,96.12,96.92,97.78]):step(tt,-.15-j*.1,.023-j*.003)

# Letter sequence: separate near and distant rain, with explicit knocks/bolt.
wash(133.604,143.15,.0050,550,4900,-.35)
wash(133.604,143.15,.0038,900,6400,.35)
cue(133.604,'城门外雨声','ambience',9.546)
for tt in [135.45,135.72,136.08]:knock(tt)
tt=np.arange(round(.42*FS))/FS
bolt=(np.sin(2*np.pi*273*tt)*np.exp(-tt*15)+bandnoise(.42,600,2400)*np.exp(-tt*18)*.15)*envelope(len(tt),.004,.08)
add(amb,136.78,bolt,.031,-.25);cue(136.78,'城门门闩/锁响')
paper=bandnoise(.65,1050,5400)*envelope(round(.65*FS),.06,.20)
paper*=.4+.6*np.sin(np.linspace(0,4*np.pi,len(paper)))**2
add(amb,138.25,paper,.008,.25);cue(138.25,'信纸被风掀动')
for j,tt in enumerate([148.98,149.60,150.26]):step(tt,-.28+j*.18,.019-j*.003)
for tt,lev in [(169.42,.018),(169.83,.010),(170.12,.006)]:smallglass(tt,lev)
room(amb,.35)

# True, measured sidechain: analyse the actual frozen voice PCM, not line boxes.
with wave.open(str(A/'dialogue.wav'),'rb') as w:
    assert w.getframerate()==OUT_FS and w.getnchannels()==2 and w.getsampwidth()==2
    voice48=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(np.float32)/32768
assert len(voice48)==round(D*OUT_FS)
voice=resample_poly(voice48.mean(axis=1),1,2).astype(np.float32)
hop=round(.01*FS)
blocks=np.pad(voice,(0,(-len(voice))%hop)).reshape(-1,hop)
energy=np.sqrt(np.mean(blocks*blocks,axis=1))
# Gate keyed by signal energy, 100ms lookahead, 350ms hold/release. This avoids
# pumping on every syllable and also gives quiet final words their own space.
activity=np.clip((energy-.004)/.020,0,1)
activity=maximum_filter1d(activity,size=19,mode='nearest')
activity=gaussian_filter1d(activity,sigma=8)
act=np.interp(np.arange(N)/FS,np.arange(len(activity))*.01,activity).astype(np.float32)
# Speech gets 1–4kHz. Keep lows and musical fundamentals intact while attenuating
# only this measured overlap when the voice is active. No EQ applied to voice.
presence=sosfilt(butter(2,[1000,4000],btype='bandpass',fs=FS,output='sos'),music,axis=0)
music-=presence.astype(np.float32)*(.76*act[:,None])
music*=(1-.66*act[:,None])
amb*=(1-.46*act[:,None])

def fade_region(track,start,end,fade=.25):
    """Set a bounded silent interval with gentle edges, after reverb and duck."""
    a=round(start*FS);b=round(end*FS);f=round(fade*FS)
    if a-f>=0:track[a-f:a]*=np.linspace(1,0,f)[:,None]
    track[a:b]=0
    if b+f<=N:track[b:b+f]*=np.linspace(0,1,f)[:,None]

# The music actually stops when narration says it stops; reverb cannot bleed in.
fade_region(music,34.392,37.9,.10)
fade_region(music,172.092,176.208,.30)
fade_region(music,191.620,194.760,.50)
fade_region(amb,191.620,194.760,.35)
startfade=np.minimum(np.arange(N)/(FS*1.1),1).astype(np.float32)
endfade=np.clip((N-np.arange(N))/(FS*2.3),0,1).astype(np.float32)
music*=startfade[:,None]*endfade[:,None]
amb*=startfade[:,None]*endfade[:,None]

# A final 7k rolloff is for the synthetic instrument/foley texture only.
music=sosfilt(butter(2,7000,fs=FS,output='sos'),music,axis=0).astype(np.float32)
amb=sosfilt(butter(2,7000,fs=FS,output='sos'),amb,axis=0).astype(np.float32)
music48=resample_poly(music,2,1,axis=0)[:len(voice48)].astype(np.float32)
amb48=resample_poly(amb,2,1,axis=0)[:len(voice48)].astype(np.float32)

def write(path,samples):
    peak=float(np.max(np.abs(samples)));assert peak<.95,(path,peak)
    pcm=np.rint(samples*32767).astype('<i2')
    with wave.open(str(path),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(OUT_FS);w.writeframes(pcm.tobytes())
    return pcm.astype(np.float32)/32768

# Quantize stems first; the reference equals exactly the sum the renderer gets.
music48=write(A/'music.wav',music48)
amb48=write(A/'ambience.wav',amb48)
mixed=voice48+music48+amb48
write(A/'mix-reference.wav',mixed)
assert preserved=={p:fingerprint(R/p) for p in preserved},'Protected timeline/audio file changed'

def db(rms):return round(20*np.log10(max(float(rms),1e-12)),2)
def stats(x):
    return dict(peak=round(float(np.max(np.abs(x))),6),
                peak_dbfs=db(np.max(np.abs(x))),rms_dbfs=db(np.sqrt(np.mean(x*x))),
                dc=round(float(np.mean(x)),8),clip_samples=int(np.sum(np.abs(x)>=1)))

active=np.repeat(act,2)>.5
voice_rms=np.sqrt(np.mean(voice48[active]**2))
bed_rms=np.sqrt(np.mean((music48[active]+amb48[active])**2))
qc=dict(duration=D,sample_rate=OUT_FS,channels=2,frames=len(voice48),
        dialogue=stats(voice48),music=stats(music48),ambience=stats(amb48),mix=stats(mixed),
        speech_active_voice_to_bed_db=round(float(20*np.log10(voice_rms/bed_rms)),2),
        sidechain='actual voice RMS, 10 ms hop; 190 ms maximum hold + 80 ms Gaussian smoothing',
        carve='1–4 kHz, up to 76% of this band during speech; overall music duck up to 9.37 dB',
        original_dialogue_sha256=preserved['assets/dialogue.wav'],
        unchanged_protected_files=preserved,
        human_listening='Not performed. Verified structurally and numerically; no claim of listening.',
        provenance='Original deterministic synthesis; no source recording or existing melody sampled.')
meter=subprocess.run(['ffmpeg','-hide_banner','-i',str(A/'mix-reference.wav'),
                      '-af','ebur128=peak=true:framelog=quiet','-f','null','-'],
                     text=True,capture_output=True,check=True).stderr
for key,pattern in [('integrated_lufs',r'I:\s+(-?[\d.]+) LUFS'),
                    ('loudness_range_lu',r'LRA:\s+([\d.]+) LU'),
                    ('true_peak_dbfs',r'Peak:\s+(-?[\d.]+) dBFS')]:
    found=re.findall(pattern,meter)
    if found:qc['mix'][key]=float(found[-1])
(R/'SOUND-QC.json').write_text(json.dumps(qc,ensure_ascii=False,indent=2),encoding='utf-8')
(R/'SOUND-EVENTS.json').write_text(json.dumps(sorted(events,key=lambda x:x['time']),ensure_ascii=False,indent=2),encoding='utf-8')

def stamp(t):return f'{int(t//60):02d}:{t%60:06.3f}'
lines=['# 声音重制说明','',
       '全片 215.392 秒，48 kHz、16-bit、立体声。29 段配音、所有台词与唇形包络未改动。',
       '',
       '## 原创配乐',
       '',
       '重新编写六种场景音乐关系：舞会使用三拍低音与分解和弦；月夜以留白的钢琴、木管和弦乐呼应；决斗使用短脉冲；信件段依靠雨声和未解决和声；墓室削减乐器、保留停顿；结尾让相遇主题以不完整的终止式回返。',
       '',
       '乐器为本地确定性合成的室内乐音色，不是实录乐团。旋律与伴奏为本项目原创，未采样其他音乐。',
       '',
       '## 混音',
       '',
       '从实际语音采样计算 10 毫秒音量包络，平滑避让；讲话时对配乐的 1–4 kHz 区域定向削减，并降低配乐与环境声。配音本身不加工、不挪动。最后一次呼唤前后撤去音乐，防止尾音与情绪被盖住。',
       '',
       f"合成峰值 {qc['mix']['peak_dbfs']} dBFS，无削波。对白活动期的总体语音/伴奏能量差 {qc['speech_active_voice_to_bed_db']} dB。此读数不是主观听感保证。",'',
       '已核查时长、采样率、声道、峰值、真实语音避让和文件完整性；未进行人工听音，不声称完成主观试听。',
       '',
       '## 声画事件表','', '| 时间 | 事件 |','|---|---|']
lines += [f"| {stamp(e['time'])} | {e['label']} |" for e in sorted(events,key=lambda x:x['time'])]
lines += ['', '## 文件', '',
          '- `assets/music.wav`：重制原创配乐。',
          '- `assets/ambience.wav`：重制场景音和动作音。',
          '- `assets/dialogue.wav`：沿用原始四种合成声音。',
          '- `assets/mix-reference.wav`：三轨相加的校验参考。',
          '- `SOUND-EVENTS.json`：可直接据此对齐动画。',
          '- `SOUND-QC.json`：数值检查与保留文件哈希。',
          '', '制作脚本：`../romeo_sound_v2.py`。', '']
(R/'SOUND-DESIGN.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps(qc,ensure_ascii=False,indent=2))

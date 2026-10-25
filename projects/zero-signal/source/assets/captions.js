/* Seekable, vocal-aligned paper-word acting. Pure frame state, no running clock.
 * Readability/grouping study: official caption-pill-karaoke.
 * Motion: asr-keyword-glow envelopes + playful spring-pop, audio-data modulation.
 */
(function(){
'use strict';
const clamp=x=>Math.max(0,Math.min(1,x));
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const color=(a,b,p)=>'#'+a.map((v,i)=>Math.round(v+(b[i]-v)*p).toString(16).padStart(2,'0')).join('');
const PAPER=[255,242,216],GOLD=[243,186,91],CALM=[208,224,207];const THEME=window.TrioTheme;
function create(root){
 const DATA=window.StarCaptionData;
 root.id='captions';root.dataset.theme=THEME;root.innerHTML='';
 const rows=DATA.lines.map((row,li)=>{
  const line=document.createElement('div');line.id='sing-line-'+li;line.className='sing-line';root.appendChild(line);
  const words=row.words.map((word,wi)=>{
   const slot=document.createElement('div');slot.className='word-slot';
   const width=word.text.length*46+22;slot.style.width=(Math.ceil(width*1.22)+10)+'px';
   const el=document.createElement('div');el.className='paper-word';el.dataset.word=word.text;el.dataset.sungStart=word.start;el.dataset.sungEnd=word.end;
   el.style.width=width+'px';el.style.left=(Math.ceil(width*1.22)+10-width)/2+'px';
   const chars=Array.from(word.text).map(ch=>{const node=document.createElement('span');node.className='sing-char';node.textContent=ch;el.appendChild(node);return node});
   const underline=document.createElement('i');underline.className='word-progress';el.appendChild(underline);
   const accent=document.createElement('i');accent.className='accent-mark';el.appendChild(accent);
   slot.appendChild(el);line.appendChild(slot);return{...word,el,chars,underline,accent,index:wi};
  });
  return{...row,el:line,words,index:li};
 });
 function draw(t){
  const f=DATA.audio[Math.min(DATA.audio.length-1,Math.max(0,Math.round(t*30)))]||[0,0];
  for(const row of rows){
   const on=t>=row.displayStart&&t<row.displayEnd;
   row.el.style.opacity=on?'1':'0';
   // The held line responds only by 1.2%; individual words carry the readable movement.
   row.el.style.transform=`scale(${1+f[0]*.012})`;
   for(const w of row.words){
    const dt=t-w.start,active=t>=w.start&&t<w.end;
    const intensity=(row.mood==='calm'?.58:row.mood==='joy'?1.13:1)*(THEME==='clay'?.78:1);
    const accent=w.emphasis?1.18:1;
    const hopDur=Math.min(.42,Math.max(.24,w.end-w.start));
    const hop=dt>=0&&dt<hopDur?Math.sin(Math.PI*dt/hopDur):0;
    const rebound=dt>=hopDur&&dt<hopDur+.19?Math.sin(Math.PI*(dt-hopDur)/.19)*.18:0;
    const pop=hop+rebound;
    const spoken=smooth(dt/.055)*(1-smooth((t-w.end)/.16));
    const lift=(20+f[0]*8)*pop*intensity*accent;
    const scale=1+(.095+f[0]*.04)*pop*intensity*accent;
    const turn=(w.index%2?1:-1)*3.0*hop*intensity;
    w.el.style.transform=`translateY(${-lift}px) rotate(${turn}deg) scale(${scale})`;
    const accentColor=THEME==='hud'?'#5FF6FF':'#FF60C4';
    w.el.style.backgroundColor=spoken>.25?accentColor:(THEME==='hud'?'#061A25':'#220D32');
    w.el.style.color=spoken>.25?'#061420':'#F4F6FF';w.el.style.borderColor=accentColor;
    w.el.style.opacity=t<w.start?'.86':'1';
    w.el.style.boxShadow=`0 0 ${6+spoken*16}px ${accentColor}66,0 4px 0 #04101D`;
    w.underline.style.backgroundColor=accentColor;w.accent.style.backgroundColor=accentColor;
    for(let i=0;i<w.chars.length;i++){
     const ch=w.charTimes[i],u=(t-ch.start)/Math.min(.28,Math.max(.12,ch.end-ch.start+.06));
     const bounce=u>=0&&u<1?Math.sin(Math.PI*u):0;
     w.chars[i].style.transform=`translateY(${-bounce*7*intensity}px) rotate(${bounce*(i%2?1.3:-1.3)}deg)`;
    }
    const progress=clamp((t-w.start)/Math.max(.06,w.end-w.start));
    w.underline.style.transform=`scaleX(${progress})`;
    w.underline.style.opacity=dt>=0?'1':'0';
    const burst=w.emphasis&&hop>.12?hop:0;
    w.accent.style.opacity=String(burst*.9);
    w.accent.style.transform=`translate(${-7+10*hop}px,${-6*hop}px) rotate(${30*hop}deg) scale(${.7+hop*.4})`;
   }
  }
 }
 draw(0);return{draw,rows};
}
async function mount(){
 await document.fonts.load('46px Body');
 const runtime=create(document.getElementById('captions')||document.querySelector('[data-composition-id="captions"]')),state={t:0},tl=gsap.timeline({paused:true});
 tl.fromTo(state,{t:0},{t:StarCaptionData.duration,duration:StarCaptionData.duration,ease:'none',onUpdate:()=>runtime.draw(state.t)},0);
 window.__captionRuntime=runtime;window.__timelines.captions=tl;
}
window.StarCaptions={create,mount};
})();

window.Reel.scene=function(def){
 window.__sceneReady=(async()=>{
  await Promise.all([document.fonts.load('900 84px Print'),document.fonts.load('500 46px Body'),document.fonts.load('900 170px Inter'),document.fonts.load('500 30px Mono'),document.fonts.load('500 120px Hand')]);
  if(def.setup)await def.setup();document.querySelectorAll('canvas').forEach(c=>c.dataset.layoutAllowOverflow='true');
  const caps=StarCaptions.create(document.getElementById('captions')),state={t:0};
  function frame(t){def.render(.9+9.1*t/17);caps.draw(t);let e=document.getElementById('opening-title');e.style.opacity=String(1-Reel.E.inOutSine(Reel.inv(2.5,3.5,t)));}
  window.renderAt=frame;window.__sceneCues=(def.cues||[]).map(c=>({...c,t:(c.t-.9)*17/9.1})).filter(c=>c.t>=0&&c.t<17);
  frame(0);const tl=gsap.timeline({paused:true});tl.fromTo(state,{t:0},{t:17,duration:17,ease:'none',onUpdate:()=>frame(state.t)},0);window.__timelines['main']=tl;return true;
 })();
};
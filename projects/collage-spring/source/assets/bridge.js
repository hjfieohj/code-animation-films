window.__timelines = window.__timelines || {};
/* Bridge a deterministic upstream scene into one paused HyperFrames timeline. */
window.Reel.scene=function(def){
 window.__sceneDefinition=def;
 window.__sceneReady=(async()=>{
  await Promise.all([document.fonts.load('900 100px Print'),document.fonts.load('900 100px Title'),document.fonts.load('500 46px Body'),document.fonts.load('500 36px Hand'),document.fonts.load('500 24px Mono')]);
  if(def.setup)await def.setup();
  document.querySelectorAll('canvas').forEach(c=>c.dataset.layoutAllowOverflow='true');
  const captions=StarCaptions.create(document.getElementById('captions'));
  const state={t:0};
  function frame(t){def.render(1.1+8.9*t/17);captions.draw(t);const card=document.getElementById('opening-title');if(card)card.style.opacity=String(1-Reel.E.inOutSine(Reel.inv(1.0,2.0,t)));}
  window.renderAt=frame;window.__sceneCues=(def.cues||[]).map(c=>({...c,t:Math.max(0,(c.t-1.1)*17/8.9)}));
  frame(0);
  const tl=gsap.timeline({paused:true});
  tl.fromTo(state,{t:0},{t:17,duration:17,ease:'none',onUpdate:()=>frame(state.t)},0);
  window.__timelines['main']=tl;
  return true;
 })();
};

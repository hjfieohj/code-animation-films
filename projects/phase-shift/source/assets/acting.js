// Adapted from ClaudeAnimationBase/src/core.js (MIT, John Heibel 2026).
// Pure performance functions; original robot drawing is in film.js.
import {clamp,lerp,seg,ss as ease} from './lemo-lib.js';
export const onTwos=t=>Math.floor(t*12+1e-6)/12;
export const spring=(t,t0,k=6,w=18)=>t<t0?0:Math.exp(-k*(t-t0))*Math.sin(w*(t-t0));
export const arcPt=(p0,p1,h,k)=>[lerp(p0[0],p1[0],k),lerp(p0[1],p1[1],k)-h*4*k*(1-k)];
export function jump(t,t0,t1,h=3){
 if(t<t0-.12)return{dy:0,sq:0};
 if(t<t0)return{dy:0,sq:.18*ease(seg(t,t0-.12,t0))};
 if(t<t1){const k=(t-t0)/(t1-t0);return{dy:-h*4*k*(1-k),sq:-.16*Math.abs(1-2*k)};}
 const a=t-t1;return{dy:0,sq:.22*Math.exp(-8*a)*Math.cos(20*a)};
}
export function take(t,t0,amt=1){
 if(t<t0-.1)return{sq:0,dy:0};
 if(t<t0)return{sq:.12*amt*ease(seg(t,t0-.1,t0)),dy:0};
 const a=t-t0;return{sq:-.26*amt*Math.exp(-6*a)*Math.cos(16*a),dy:-1.2*amt*Math.exp(-7*a)*Math.max(0,Math.cos(9*a))};
}
export function stroll(t,t0,t1,x0,x1,u){
 const x=lerp(x0,x1,ease(seg(t,t0,t1))),d=Math.abs(x-x0)/(4*u),moving=t>t0&&t<t1;
 return{x,walk:d,view:moving?'q':'front',flip:x1<x0,dy:moving?-Math.abs(Math.sin(d*Math.PI))*.5:0};
}

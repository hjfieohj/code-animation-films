/* Original Star Post paper theatre. All stage state is a pure function of time.
 * Material study: sy-styles-20/09-collage; time-law study: stop-motion-cadence.
 * No third-party scene artwork is used. */
(function(){
'use strict';
const W=1920,H=1080,TAU=Math.PI*2;
const C={ink:'#273448',paper:'#F3E7D0',cream:'#FFF2D8',gold:'#F3BA5B',red:'#CE6152',green:'#537F78',blue:'#70929A',navy:'#26384D',muted:'#A9B8B0'};
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,u)=>a+(b-a)*u;
const smooth=u=>{u=clamp(u);return u*u*(3-2*u)},prog=(t,a,b)=>smooth((t-a)/(b-a));
const hash=n=>{let x=Math.sin(n*127.1+91.7)*43758.5453;return x-Math.floor(x)};
const qt=t=>Math.floor(t*12+1e-6)/12;
const cache=new Map(),patterns=new WeakMap();
const grain=document.createElement('canvas');grain.width=256;grain.height=256;
const gc=grain.getContext('2d'),gd=gc.createImageData(256,256);
for(let i=0;i<65536;i++){let r=hash(i*3.7);gd.data[i*4]=55;gd.data[i*4+1]=42;gd.data[i*4+2]=30;gd.data[i*4+3]=r>.98?38:r>.80?12:0;}gc.putImageData(gd,0,0);
gc.strokeStyle='rgba(80,61,40,.09)';gc.lineWidth=.6;for(let i=0;i<180;i++){let x=hash(i+8)*256,y=hash(i+94)*256;gc.beginPath();gc.moveTo(x,y);gc.lineTo(x+hash(i+49)*14,y+hash(i+71)*3);gc.stroke();}
function material(g,fn,col,h=3,edge=true){
 g.save();g.beginPath();fn(g);
 if(h){g.shadowColor='rgba(18,24,32,.25)';g.shadowBlur=h*2.1;g.shadowOffsetX=h*.7;g.shadowOffsetY=h*1.6;}
 g.fillStyle=col;g.fill();g.shadowColor='transparent';
 if(!patterns.has(g))patterns.set(g,g.createPattern(grain,'repeat'));
 g.fillStyle=patterns.get(g);g.fill();
 if(edge){g.strokeStyle='rgba(255,248,224,.60)';g.lineWidth=1.7;g.stroke();}g.restore();
}
function poly(g,ps,col,h=3){material(g,c=>{ps.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath()},col,h)}
function rect(g,x,y,w,h,col,r=0,d=3){material(g,c=>c.roundRect(x,y,w,h,r),col,d)}
function ellipse(g,x,y,rx,ry,col,d=3){material(g,c=>c.ellipse(x,y,rx,ry,0,0,TAU),col,d)}
function line(g,ps,col,width=3){g.save();g.beginPath();ps.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.strokeStyle=col;g.lineWidth=width;g.lineCap='round';g.lineJoin='round';g.stroke();g.restore()}
function curve(g,col,width,fn){g.save();g.beginPath();fn(g);g.strokeStyle=col;g.lineWidth=width;g.lineCap='round';g.stroke();g.restore()}
function text(g,str,x,y,size=30,col=C.ink,f='Body',align='left'){g.save();g.font=`${size}px ${f}`;g.textAlign=align;g.textBaseline='middle';g.fillStyle=col;g.fillText(str,x,y);g.restore()}
function tr(g,x,y,s,a,fn){g.save();g.translate(x,y);g.scale(s,s);g.rotate(a);fn();g.restore()}
function stamp(g,x,y,w,h,str,a=0){tr(g,x,y,1,a,()=>{rect(g,-w/2,-h/2,w,h,C.cream,2,4);g.strokeStyle=C.red;g.lineWidth=2;g.strokeRect(-w/2+7,-h/2+7,w-14,h-14);text(g,str,0,0,h*.43,C.red,'Title','center')})}
function cloud(g,x,y,s=1,col=C.paper,a=0){tr(g,x,y,s,a,()=>material(g,c=>{c.moveTo(-150,30);c.bezierCurveTo(-190,-10,-153,-65,-105,-50);c.bezierCurveTo(-110,-113,-8,-135,25,-74);c.bezierCurveTo(73,-105,139,-62,125,-18);c.bezierCurveTo(184,-7,180,55,126,61);c.lineTo(-119,61);c.quadraticCurveTo(-160,60,-150,30)},col,5))}
function starPoints(r){return Array.from({length:10},(_,i)=>{let a=i*Math.PI/5-Math.PI/2,d=i%2?r*.48:r;return[Math.cos(a)*d,Math.sin(a)*d]})}
function star(g,x,y,r,t,face='smile',a=0){tr(g,x,y,r/65,a,()=>{
 poly(g,starPoints(65),C.gold,5);poly(g,[[0,-65],[0,3],[-38,51],[-31,-8]],'#FFD48B',0);
 line(g,[[0,-65],[0,3],[38,51]],'rgba(157,100,42,.22)',1.3);
 const b=((t+2.17)%3.75)<.13;ellipse(g,-15,1,3.8,b?1:5,C.ink,0);ellipse(g,15,1,3.8,b?1:5,C.ink,0);
 ellipse(g,-28,14,7,3.4,'#E99467',0);ellipse(g,28,14,7,3.4,'#E99467',0);
 curve(g,C.ink,2.7,c=>{c.moveTo(-8,17);c.quadraticCurveTo(0,face==='sad'?10:27,8,17)});
})}
function sparkle(g,x,y,r,a=0){tr(g,x,y,1,a,()=>poly(g,[[0,-r],[r*.22,-r*.22],[r,0],[r*.22,r*.22],[0,r],[-r*.22,r*.22],[-r,0],[-r*.22,-r*.22]],C.cream,0))}
function envelope(g,x,y,w,h,a=0,col=C.paper){tr(g,x,y,1,a,()=>{rect(g,-w/2,-h/2,w,h,col,2,3);line(g,[[-w/2,-h/2],[0,h*.12],[w/2,-h/2]],'#C8B99C',2);line(g,[[-w/2,h/2],[-w*.08,0],[w/2,h/2]],'#D3C1A2',2);rect(g,w*.24,-h*.25,w*.15,h*.24,C.red,0,0)})}
function house(g,x,y,w,h,col,seed=0,roof=true){
 rect(g,x,y-h,w,h,col,2,5);
 if(roof)poly(g,[[x-18,y-h],[x+w*.48,y-h-70],[x+w+18,y-h]],C.navy,5);
 for(let r=0;r<Math.floor((h-30)/76);r++)for(let j=0;j<Math.floor((w-16)/52);j++){
  let xx=x+18+j*52,yy=y-h+28+r*76;rect(g,xx,yy,28,44,hash(seed+r*9+j)>.3?C.gold:'#3E5264',2,1);
  line(g,[[xx+14,yy],[xx+14,yy+44]],col,2);line(g,[[xx,yy+22],[xx+28,yy+22]],col,2);
 }
 rect(g,x+w*.38,y-72,w*.25,72,C.ink,5,1);line(g,[[x,y-10],[x+w,y-10]],'#E6D2AE',3);
}
function city(g,t,off=0,base=840,far=false){
 for(let i=-2;i<16;i++){let w=112+hash(i+18)*95,h=110+hash(i+39)*(far?180:230);let x=i*175-off;house(g,x,base,w,h,[C.blue,C.green,'#C49179','#8C8F80'][((i%4)+4)%4],i+4,!far)}
}
function moon(g,x,y,r){ellipse(g,x,y,r,r,C.gold,2);ellipse(g,x-17,y-12,r-18,r-18,'#F3D099',0);for(let i=0;i<7;i++)ellipse(g,x+(hash(i+3)-.5)*r*1.2,y+(hash(i+33)-.5)*r*1.2,4+hash(i+90)*9,4+hash(i+90)*9,'#E6BA77',0)}
function skies(g,t,col='#34465B'){
 rect(g,-800,-500,3600,2300,col,0,0);
 for(let i=0;i<48;i++){let x=hash(i+13)*2050-65,y=hash(i+71)*650+18;let a=.45+.55*Math.sin(t*1.4+i)**2;g.save();g.globalAlpha=a;sparkle(g,x,y,2+hash(i+40)*4);g.restore()}
}
function fern(g,x,y,s=1,col=C.ink,a=0){tr(g,x,y,s,a,()=>{curve(g,col,7,c=>{c.moveTo(0,0);c.quadraticCurveTo(-20,-130,25,-240)});for(let i=0;i<7;i++){let yy=-28-i*29;material(g,c=>{c.moveTo(0,yy);c.quadraticCurveTo(-95,yy-15,-75+i*4,yy-50);c.quadraticCurveTo(-12,yy-47,0,yy)},col,1);material(g,c=>{c.moveTo(0,yy-5);c.quadraticCurveTo(85,yy-30,66,yy-67);c.quadraticCurveTo(10,yy-48,0,yy-5)},col,1)}})}
function bunny(g,x,y,s,t,pose='hold',lean=0,dir=1){
 t=qt(t);const run=pose==='run',sit=pose==='sit',reach=pose==='reach',wave=pose==='wave';
 const cyc=t*12.7,step=run?Math.sin(cyc):0,bob=run?-Math.abs(Math.cos(cyc))*12:Math.sin(t*2.5)*1.5;
 tr(g,x,y+bob,s,lean,()=>{
 g.scale(dir,1);
 ellipse(g,5,8,62,11,'rgba(23,32,38,.14)',0);
 // Separate lower legs, planted feet and body make the walk read at small scale.
 for(let j of [-1,1]){if(sit){curve(g,'#D5C5AA',28,c=>{c.moveTo(j*24,-44);c.lineTo(j*38,0);c.lineTo(j*39,55)});curve(g,C.paper,23,c=>{c.moveTo(j*24,-44);c.lineTo(j*38,0);c.lineTo(j*39,55)});ellipse(g,j*46,67,27,13,C.cream,2)}else{tr(g,j*25,-21,1,run?j*step*.55:0,()=>{rect(g,-14,-30,28,48,C.paper,12,2);ellipse(g,j*6,11,27,12,C.cream,2)})}}
 // Shoulder bag and strap.
 tr(g,-47,-104,1,-.12,()=>{rect(g,-22,-39,50,81,C.green,8,4);line(g,[[-21,-16],[27,-16]],'#CAD4B5',2);ellipse(g,5,-5,4,4,C.gold,0)});
 material(g,c=>{c.moveTo(-44,-149);c.quadraticCurveTo(0,-169,47,-146);c.lineTo(57,-39);c.quadraticCurveTo(1,-19,-55,-42);c.closePath()},C.paper,4);
 poly(g,[[-43,-146],[0,-110],[47,-146],[29,-164],[-28,-164]],C.green,2);
 line(g,[[-49,-100],[0,-59],[50,-98]],'#D3BFA0',2);
 // Scarf tail has its own follow-through, never drives body rotation.
 material(g,c=>{c.moveTo(-8,-161);c.bezierCurveTo(-57,-175,-82-Math.sin(t*9)*12,-149,-123,-177);c.lineTo(-139,-143);c.bezierCurveTo(-98,-126,-48,-145,-4,-146);c.closePath()},C.red,3);
 // ears are pivoted at the head; slight asymmetry avoids a logo-like pose.
 const earBase=-215;
 for(let j of [-1,1])tr(g,j*25,earBase,1,j*.14+Math.sin(t*5+j)*.045+(sit?j*.18:0),()=>{
  material(g,c=>{c.moveTo(-16,12);c.quadraticCurveTo(-31,-47,-15,-91);c.quadraticCurveTo(-1,-111,13,-86);c.quadraticCurveTo(31,-39,18,15);c.closePath()},C.cream,3);
  material(g,c=>{c.moveTo(-6,-7);c.quadraticCurveTo(-15,-54,-6,-76);c.quadraticCurveTo(7,-81,9,-41);c.lineTo(7,-5);c.closePath()},'#E9B7A3',0);
 });
 poly(g,[[-54,-203],[-35,-244],[29,-248],[62,-212],[57,-163],[12,-142],[-40,-157]],C.cream,5);
 line(g,[[-35,-244],[-6,-213],[29,-248]],'#E0CDB1',1.3);
 const blink=(t%3.83<.13)||((t+1.6)%6.2<.1);for(let j of [-1,1]){
  ellipse(g,j*22+5,-195,4.5,blink?1.1:6.2,C.ink,0);ellipse(g,j*36+3,-181,9,4,'#E9B7A3',0)
 }
 poly(g,[[1,-183],[10,-183],[5,-177]],C.red,0);
 curve(g,C.ink,2,c=>{c.moveTo(-5,-169);c.quadraticCurveTo(5,sit?-176:-161,15,-169)});
 rect(g,-37,-156,84,20,C.red,7,2);
 // Articulated arms: a short upper arm and an independent forearm.
 for(let j of [-1,1]){
  let shoulder=[j*46,-131],elbow,hand;
  if(run){elbow=[j*65,-105+j*step*24];hand=[j*62+step*j*18,-72+j*step*40]}
  else if(reach){elbow=[j*66,-172];hand=[j*70,-214]}
  else if(wave&&j===1){elbow=[74,-170];hand=[83+Math.sin(t*11)*13,-210]}
  else if(sit){elbow=[j*60,-89];hand=[j*38,-62]}
  else{elbow=[j*62,-104];hand=[j*48+23,-117]}
  curve(g,'#D5C5AA',25,c=>{c.moveTo(...shoulder);c.lineTo(...elbow);c.lineTo(...hand)});
  curve(g,C.paper,20,c=>{c.moveTo(...shoulder);c.lineTo(...elbow);c.lineTo(...hand)});ellipse(g,...hand,13,12,C.cream,1);
 }
 });
}
function umbrella(g,x,y,s,t,a=0,open=1){tr(g,x,y,s,a,()=>{
 curve(g,C.ink,6,c=>{c.moveTo(0,0);c.lineTo(0,160);c.bezierCurveTo(0,190,34,190,34,169)});
 tr(g,0,0,1,0,()=>{g.scale(Math.max(.15,open),1);material(g,c=>{c.moveTo(-145,16);c.quadraticCurveTo(-86,-99,0,-111);c.quadraticCurveTo(91,-96,145,16);c.quadraticCurveTo(99,-8,75,20);c.quadraticCurveTo(35,-6,0,21);c.quadraticCurveTo(-41,-7,-75,20);c.quadraticCurveTo(-111,-8,-145,16)},C.red,6);
 for(let xx of [-75,0,75])curve(g,'#EDAA83',2,c=>{c.moveTo(0,-110);c.quadraticCurveTo(xx*.7,-59,xx,18)});});
 ellipse(g,0,-112,5,8,C.ink,1)
})}
function lantern(g,x,y,s,t){tr(g,x,y,s,Math.sin(t*2)*.08,()=>{line(g,[[0,-85],[0,-48]],C.ink,3);ellipse(g,0,0,33,47,C.red,4);for(let i=-1;i<=1;i++)curve(g,'#F6B873',2,c=>{c.moveTo(i*9,-43);c.quadraticCurveTo(i*30,0,i*9,43)});rect(g,-19,-49,38,8,C.ink,2,1);rect(g,-19,43,38,7,C.ink,2,1);line(g,[[0,50],[0,79]],C.gold,3)})}
function gull(g,x,y,s,t,a=0){tr(g,x,y,s,a,()=>{let d=Math.sin(qt(t)*9)*13;poly(g,[[-43,-d],[-8,2],[0,10],[12,0],[43,-d],[17,14],[0,21],[-20,12]],C.paper,1)})}
function boat(g,x,y,s,t,actors=true){tr(g,x,y,s,Math.sin(t*2.7)*.045,()=>{
 if(actors){bunny(g,-48,2,.66,t,'hold',-.05);star(g,62,-87,39,t);umbrella(g,65,-210,.80,t,Math.sin(t*2)*.07)}
 poly(g,[[-235,-37],[-113,55],[151,55],[242,-39],[0,9]],C.paper,8);
 poly(g,[[-235,-37],[-31,-4],[0,-118],[50,-4],[242,-39],[0,9]],'#FFF4D8',3);
 line(g,[[0,-118],[0,9],[150,55]],'#BFAF91',2);line(g,[[-113,55],[0,9]],'#C9B69A',2);stamp(g,112,2,56,38,'邮',-.12);
})}
function makeLayer(fn){let cv=document.createElement('canvas');cv.width=W;cv.height=H;fn(cv.getContext('2d'));return cv}
function layer(key,fn){if(!cache.has(key))cache.set(key,makeLayer(fn));return cache.get(key)}
function drawLayer(g,key,fn,x=0,y=0,s=1){const cv=layer(key,fn);g.save();g.translate(x,y);g.scale(s,s);g.drawImage(cv,0,0);g.restore()}
function camera(g,s,x=960,y=540){g.translate(960,540);g.scale(s,s);g.translate(-x,-y)}
function waves(g,t,front=false){
 const y0=front?848:704;const cols=front?['#5A9291','#4C7C80','#355F6D']:['#8CB8AB','#75A39D','#638C8B'];
 cols.forEach((col,k)=>{material(g,c=>{let yy=y0+k*55;c.moveTo(-100,yy);for(let x=-100;x<=2050;x+=40)c.lineTo(x,yy+Math.sin(x*.008+t*(1+k*.13)+k)*19);c.lineTo(2050,1200);c.lineTo(-100,1200);c.closePath()},col,4);for(let j=0;j<8;j++){let x=((j*280+t*(front?31:-18))%2250)-150,y=y0+k*55+26;curve(g,'rgba(242,235,209,.52)',2,c=>{c.moveTo(x,y);c.quadraticCurveTo(x+34,y-9,x+77,y)})}})
}
function stage0(g,t){
 skies(g,t);moon(g,1510,192,105);
 drawLayer(g,'post-far',c=>{city(c,0,70,786,true);cloud(c,380,252,.78,'#657886');cloud(c,1620,424,.68,'#78868A')},-t*2);
 const reveal=prog(t,.25,3.25);g.save();camera(g,mix(1.68,1.10,reveal),mix(1135,980,reveal),mix(612,530,reveal));
 drawLayer(g,'post-main',c=>{
  house(c,195,952,470,414,'#C7997B',31,false);poly(c,[[129,555],[413,369],[737,555]],'#557C7C',8);poly(c,[[139,555],[413,382],[727,555],[720,578],[153,578]],C.navy,4);
  rect(c,257,636,346,173,'#344956',5,4);rect(c,275,654,310,134,C.gold,3,0);line(c,[[430,655],[430,786]],'#547676',9);line(c,[[277,721],[584,721]],'#547676',9);
  stamp(c,433,580,300,75,'夜班邮局',-.025);rect(c,180,881,650,50,C.green,4,5);for(let i=0;i<6;i++)envelope(c,252+i*83,870,68,41,(i%3-1)*.07);
  rect(c,780,855,980,86,'#78958B',2,7);line(c,[[780,859],[1770,859]],'#E7D3B0',8);
  rect(c,1490,675,55,178,C.red,8,5);rect(c,1479,649,78,47,C.red,10,5);rect(c,1503,703,31,10,C.ink,2,0);text(c,'邮',1519,751,28,C.paper,'Title','center');
 });
 lantern(g,211,692,.8,t);lantern(g,666,692,.8,t+1);
 const fall=prog(t,.12,1.74),sx=mix(1460,1174,fall),sy=mix(300,628,fall)-Math.sin(fall*Math.PI)*30;
 for(let j=0;j<7;j++){let f=clamp(fall-j*.026);g.save();g.globalAlpha=(1-fall)*(.4-j*.04);sparkle(g,mix(1460,1174,f),mix(300,628,f),8-j*.5,.2);g.restore()}
 let hx=1070+prog(t,2.8,4.5)*180;let pose=t<1.45?'reach':t>3?'run':'hold';let hop=t>1.55&&t<1.92?Math.sin((t-1.55)/.37*Math.PI)*17:0;
 bunny(g,hx,847-hop,1.04,t,pose,t>3?.12:0);
 if(t<1.74)star(g,sx,sy,54,t,'sad',fall*2);else star(g,hx+82,700-Math.sin(t*3)*5,53,t,t<2.7?'sad':'smile',Math.sin(t*3)*.08);
 if(t>2.15&&t<3.15){let a=prog(t,2.15,2.4)*(1-prog(t,2.85,3.15));g.save();g.globalAlpha=a;stamp(g,1295,467,190,63,'你掉下来啦？',-.09);g.restore()}
 g.restore();fern(g,20,1110,1.2,C.ink,.1);fern(g,1850,1100,1.32,C.ink,-.2);
 if(t<1.4){g.save();g.globalAlpha=1-prog(t,.75,1.4);text(g,'星星失物招领',95,104,61,C.paper,'Title');text(g,'一封寄往天空的信',100,169,27,'#D7C9AA');g.restore()}
}
function stage1(g,t){
 skies(g,t+4.62,'#3B4E5F');moon(g,1560,220,90);
 drawLayer(g,'chase-far',c=>{city(c,0,30,760,true)},-t*9);
 const scroll=t*265;
 for(let i=-1;i<7;i++){let x=i*395-scroll;house(g,x,935,345,340+hash(i+3)*170,[C.green,'#B2816A','#7B9290'][((i%3)+3)%3],i*11);}
 curve(g,C.paper,5,c=>{c.moveTo(-200,408);c.quadraticCurveTo(920,520,2170,380)});
 for(let i=0;i<10;i++){let x=i*265-scroll*.38;lantern(g,x,484-((x-960)/960)**2*52,.6,t+i*.4)}
 rect(g,-200,837,2400,64,'#648276',3,6);for(let i=-1;i<20;i++)line(g,[[i*150-scroll%150,844],[i*150+59-scroll%150,891]],'#D2C3A2',2);
 const jump=prog(t,.65,.9)*(1-prog(t,1.18,1.5));const jumpY=Math.sin(jump*Math.PI/2)*125;
 bunny(g,782,829-jumpY,1.11,t+4.62,'run',.13);star(g,1020,673-Math.abs(Math.sin(t*5))*65,53,t+4.62,'smile',t*2);
 for(let i=0;i<4;i++){g.save();g.globalAlpha=.32-i*.06;line(g,[[592-i*27,716+i*30],[650-i*23,713+i*30]],C.paper,4);g.restore()}
 // The umbrella opens late and takes over the foreground: the next shot rides it.
 const o=prog(t,2.20,2.85);umbrella(g,1120,750,1.02,t,-.19,o);
 stamp(g,1550-scroll*.13,300,221,71,'借一阵风',-.1);
 fern(g,40-scroll*.15,1090,1.4,C.ink,.3);fern(g,1910-scroll*.2,1110,1.2,C.ink,-.3);
}
function stage2(g,t){
 skies(g,t+7.96,'#718E96');
 drawLayer(g,'harbor-far',c=>{
  moon(c,1510,191,91);cloud(c,370,221,1.1,'#AFC0B5');cloud(c,1600,370,.65,'#BDC5B3');
  city(c,0,0,697,true);poly(c,[[72,698],[151,698],[143,243],[93,243]],C.cream,4);rect(c,69,221,97,57,C.red,6,5);poly(c,[[53,221],[119,177],[183,221]],C.red,3);rect(c,96,249,46,48,C.gold,0,0);
  for(let i=0;i<4;i++)rect(c,98,347+i*73,42,20,C.blue,0,0);
 });
 const zoom=mix(1.57,1,prog(t,1.1,3.5));g.save();camera(g,zoom,880,593);
 waves(g,t,false);
 for(let i=0;i<5;i++){let x=(i*480+150-t*18)%2200-160;boat(g,x,718+Math.sin(t*1.4+i)*7,.28,t+i,false)}
 const xx=810+Math.sin(t*.7)*70,yy=820+Math.sin(t*2.3)*15;
 boat(g,xx,yy,1.18,t+7.96,true);
 gull(g,1310-t*43,355+Math.sin(t)*14,.9,t);gull(g,1428-t*39,400, .57,t+.7);
 waves(g,t,true);g.restore();
 // A harbour foreground with distinct near-plane motion.
 rect(g,1660,734,44,346,'#9A8166',4,6);rect(g,1810,693,44,390,'#9A8166',4,6);
 curve(g,'#CEB99A',9,c=>{c.moveTo(1680,789);c.quadraticCurveTo(1743,845,1831,742)});
 tr(g,1818,793,1,Math.sin(t)*.03,()=>{ellipse(g,0,0,76,76,C.paper,7);ellipse(g,0,0,44,44,C.red,0);ellipse(g,0,0,31,31,'#507C82',0);for(let k=0;k<4;k++)tr(g,0,0,1,k*Math.PI/2,()=>rect(g,-19,-74,38,31,C.red,0,0))});
 if(t>3.4&&t<5.0){g.save();g.globalAlpha=prog(t,3.4,3.7)*(1-prog(t,4.7,5));stamp(g,515,280,264,66,'海也可以借一点',-.07);g.restore()}
}
function tram(g,x,y,s,t){tr(g,x,y,s,0,()=>{rect(g,-410,-215,820,211,C.green,23,8);rect(g,-420,-225,840,28,C.paper,8,4);for(let i=0;i<7;i++)rect(g,-378+i*113,-183,88,104,C.gold,9,2);rect(g,-408,-55,817,20,C.red,0,1);for(let j of[-1,1]){ellipse(g,j*274,8,31,31,C.ink,3);ellipse(g,j*274,8,12,12,C.paper,1)}text(g,'开往天空',0,-26,27,C.paper,'Body','center');line(g,[[-180,-227],[-139,-281],[139,-281],[178,-227]],C.ink,5)})}
function stage3(g,t){
 skies(g,t+15.34,'#5B7181');
 const intimate=prog(t,2.8,4.6);g.save();camera(g,mix(1,1.42,intimate),mix(960,1200,intimate),mix(540,625,intimate));
 drawLayer(g,'station-back',c=>{
  city(c,0,33,790,true);rect(c,-50,826,2100,30,C.ink,0,0);line(c,[[-50,868],[1980,868]],C.paper,4);
  rect(c,103,237,52,700,C.green,1,5);rect(c,1746,237,52,700,C.green,1,5);rect(c,84,242,1740,58,'#8D9E90',3,5);poly(c,[[33,240],[225,136],[1642,136],[1870,240]],C.green,6);
  for(let i=0;i<8;i++)line(c,[[225+i*205,139],[127+i*231,239]],'#CAD0AF',3);
  rect(c,-40,910,2050,170,'#A1A28C',0,6);line(c,[[0,922],[1920,922]],C.gold,8);
  for(let i=0;i<3;i++)rect(c,1081,688+i*33,547,24,C.red,3,4);rect(c,1065,794,577,27,C.paper,4,5);rect(c,1120,819,22,91,C.ink,1,2);rect(c,1570,819,22,91,C.ink,1,2);
  stamp(c,818,420,432,115,'下一站：天空',-.025);text(c,'末班车  00:00',818,510,30,C.paper,'Body','center');
  ellipse(c,375,433,100,100,C.paper,6);ellipse(c,375,433,88,88,'#D8C9AB',1);for(let k=0;k<12;k++){let a=k*Math.PI/6;line(c,[[375+Math.sin(a)*74,433-Math.cos(a)*74],[375+Math.sin(a)*82,433-Math.cos(a)*82]],C.ink,3)}line(c,[[375,381],[375,433],[418,452]],C.ink,7);
 });
 // The train leaves. Its departure is causally earlier than the sad bench beat.
 const depart=prog(t,1.2,3.1);if(t<3.2)tram(g,780+depart*1990,828, .8,t);
 let sit=prog(t,2.7,3.65);let bx=mix(580,1235,prog(t,.0,2.8));let by=mix(908,833,sit);
 bunny(g,bx,by,1.03,t+15.34,sit>.8?'sit':'run',sit>.8?-.05:.13);
 star(g,mix(bx+102,1420,sit),mix(765,735,sit)+Math.sin(t*2)*3,55,t+15.34,t>2?'sad':'smile',-.09);
 if(t>1.65&&t<3.7){g.save();g.globalAlpha=prog(t,1.65,1.9)*(1-prog(t,3.35,3.7));stamp(g,1248,420,250,70,'又晚了一点点',-.09);g.restore()}
 const rain=prog(t,2.9,3.7)*(1-prog(t,5.85,6.65));
 cloud(g,1335,340,1.25,'#7C9198',Math.sin(t*.7)*.02);
 g.save();g.globalAlpha=rain;for(let i=0;i<37;i++){let xx=1000+hash(i+31)*610,yy=390+((t*250+hash(i+83)*600)%480);line(g,[[xx,yy],[xx-5,yy+17]],'#D1D7C4',2)}g.restore();
 if(t>3.3)umbrella(g,1341,565,1.03,t,-.05);
 // A small companion gesture changes the mood; no new explanatory title is needed.
 if(t>5.0){let f=prog(t,5.0,5.8);g.save();g.globalAlpha=f;sparkle(g,1355,612,17+Math.sin(t*7)*4);g.restore()}
 g.restore();fern(g,40,1120,1.1,'#354D55',.1);
}
function stage4(g,t){
 skies(g,t+22.12,'#5D8190');moon(g,1555,188,87);
 const release=prog(t,0,3.7);g.save();camera(g,mix(1.2,1,release),mix(910,960,release),mix(650,540,release));
 const opening=prog(t,.05,2.9);
 drawLayer(g,'return-city',c=>{city(c,0,-40,1070,true);cloud(c,227,555,.85,'#AAB7AA');cloud(c,1550,610,1.02,'#C4CFB4')});
 // An ascending staircase made from real folded letters grounds the climb.
 for(let i=0;i<7;i++){let x=400+i*115,y=1000-i*80;envelope(g,x,y,201,115,(i%2?.04:-.03),i%2?C.cream:'#D9CBB0')}
 const climb=prog(t,0,1.9),bx=mix(550,1001,climb),by=mix(960,656,climb);
 bunny(g,bx,by,.98,t+22.12,t<1.9?'run':t>3.6?'wave':'reach',t<1.9?.12:0);
 // Pull apart two thick cloud curtains, opening the actual sky rather than a colour filter.
 cloud(g,639-opening*860,256,3.05,'#748D95',-.03);cloud(g,1554+opening*730,261,3.1,'#81969A',.03);
 const ropeX=1080;curve(g,C.paper,4,c=>{c.moveTo(ropeX,150+opening*270);c.quadraticCurveTo(ropeX+30,454,1054,490)});
 envelope(g,1054,507,68,49,.13,C.gold);
 const fly=prog(t,1.8,4.1),sx=mix(1105,1310,fly),sy=mix(496,260,fly)-Math.sin(fly*Math.PI)*110;
 star(g,sx,sy,mix(61,43,fly),t+22.12,'smile',Math.sin(t*2)*.13);
 if(t>2.5)for(let i=0;i<16;i++){
  let f=prog(t,2.5+i*.045,3.35+i*.045),xx=mix(1090,185+hash(i+11)*1570,f),yy=mix(485,100+hash(i+81)*390,f);g.save();g.globalAlpha=f;sparkle(g,xx,yy,9+hash(i+31)*13,t*.3+i);g.restore();
 }
 for(let i=0;i<5;i++)gull(g,110+t*70+i*240,518+Math.sin(t*1.5+i)*27,.5,t+i);
 // The unwanted cloud becomes a paper boat and drifts away on the final sung phrase.
 if(t>4.35){let f=prog(t,4.35,5.75);g.save();g.globalAlpha=1-f*.72;boat(g,mix(1565,1930,f),mix(749,928,f),.25, t,false);g.restore()}
 fern(g,16,1118,1.35,C.ink,.2);fern(g,1913,1114,1.1,C.ink,-.22);
 if(t>3.9){let f=prog(t,3.9,4.65);g.save();g.globalAlpha=f;tr(g,1435,742+(1-f)*35,1,-.035,()=>{rect(g,-330,-105,660,190,C.paper,4,8);text(g,'星星失物招领',0,-31,68,C.ink,'Title','center');text(g,'送你回家，也照亮了我。',0,49,31,C.green,'Body','center');for(let i=0;i<11;i++)ellipse(g,-307+i*61,-105,6,6,'#5D8190',0)});g.restore()}g.restore();
}
const ACTS=[{id:'act0',start:0,end:4.62,title:'夜班邮局',fn:stage0},{id:'act1',start:4.62,end:7.96,title:'屋顶追逐',fn:stage1},{id:'act2',start:7.96,end:15.34,title:'纸船借风',fn:stage2},{id:'act3',start:15.34,end:22.12,title:'错过末班车',fn:stage3},{id:'act4',start:22.12,end:28.5,title:'把夜空拉开',fn:stage4}];
function tear(g,x){material(g,c=>{c.moveTo(x,-10);for(let i=0;i<=55;i++)c.lineTo(x+(hash(i+41)-.5)*30,i*20);c.lineTo(2100,1100);c.lineTo(2100,-10);c.closePath()},C.paper,7);line(g,Array.from({length:56},(_,i)=>[x+(hash(i+41)-.5)*30-3,i*20]),'#FFF4DA',7)}
function draw(g,i,t,transitions=true){
 g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);g.globalAlpha=1;ACTS[i].fn(g,t);
 if(transitions){let dur=ACTS[i].end-ACTS[i].start;if(i>0&&t<.3)tear(g,mix(-60,2050,prog(t,0,.3)));if(i<4&&t>dur-.3)tear(g,mix(2050,-60,prog(t,dur-.3,dur)));}
}
async function mount(i){await Promise.all([document.fonts.load('40px Body'),document.fonts.load('70px Title')]);const act=ACTS[i],cv=document.getElementById(act.id+'-canvas'),g=cv.getContext('2d'),proxy={t:0};
 const dur=act.end-act.start,tl=gsap.timeline({paused:true});
 tl.fromTo(proxy,{t:0},{t:dur,duration:dur,ease:'none',onUpdate:()=>draw(g,i,proxy.t)},0);
 draw(g,i,0);window.__timelines[act.id]=tl;
}
window.StarPost={ACTS,draw,mount,qt,hash};
})();

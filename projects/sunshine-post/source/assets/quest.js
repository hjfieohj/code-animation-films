/* Pure SVG choreography. Every value is a function of the requested local time. */
window.Quest = {mount(root, film, shot, D, start, beat){
 const $=n=>root.querySelector('.'+n), A=(n,k,v)=>{const e=$(n);if(e)e.setAttribute(k,v)},
 M=(n,x,y,s=1,r=0)=>A(n,'transform',`translate(${x.toFixed(3)} ${y.toFixed(3)}) rotate(${r.toFixed(3)}) scale(${s.toFixed(4)})`),
 O=(n,v)=>A(n,'opacity',Math.max(0,Math.min(1,v))), T=(n,v)=>{const e=$(n);if(e)e.textContent=v},
 clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), smooth=x=>{x=clamp(x);return x*x*(3-2*x)}, lerp=(a,b,u)=>a+(b-a)*u;
 function actor(n,x,y,t,s=1,pose='run',mood='happy',dir=1){
  const phase=t/beat*2*Math.PI,step=Math.sin(phase),air=Math.max(0,Math.sin(phase*.5));
  const still=['sleep','sit','hug','guard'].includes(pose),bob=still?Math.sin(t*3)*2:Math.abs(step)*6;
  const sx=pose==='land'?1.12:1+Math.cos(phase*2)*.024,sy=pose==='land'?.89:1-Math.cos(phase*2)*.024;
  A(n,'transform',`translate(${x} ${y-bob}) rotate(${pose==='sleep'?90:0}) scale(${s*dir*sx} ${s*sy})`);
  let leg=still?0:step*24, arm=still?0:step*23;
  let l=[-27-leg,0],r=[25+leg,0],handL=[-63+arm,-72],handR=[62-arm,-72];
  if(pose==='jump'){l=[-52,-9];r=[39,5];handL=[-77,-151];handR=[76,-155]}
  if(pose==='guard'){l=[-44,0];r=[42,0];handL=[-68,-84];handR=[72,-120]}
  if(pose==='reach'){handR=[82,-170];handL=[-54,-63]}
  if(pose==='dance'){handL=[-70,-140-18*step];handR=[70,-140+18*step];l=[-35-step*14,0];r=[35+step*14,0]}
  if(pose==='float'){handL=[-85,-109];handR=[80,-111];l=[-38,-8];r=[40,2]}
  if(pose==='sit'||pose==='sleep'){l=[-45,-10];r=[44,-10];handL=[-55,-84];handR=[55,-84]}
  if(pose==='hug'){handL=[25,-88];handR=[-25,-90];l=[-27,0];r=[25,0]}
  for(const [side,foot,sgn] of [['L',l,-1],['R',r,1]]){
   A(n+'-leg'+side,'d',`M${sgn*23} -55 Q${sgn*40+leg*.45} -28 ${foot[0]} ${foot[1]-8}`);
   M(n+'-shoe'+side,foot[0]-2,foot[1]-3,1,sgn*4);
  }
  for(const [side,h,sgn] of [['L',handL,-1],['R',handR,1]]){
   A(n+'-arm'+side,'d',`M${sgn*43} -111 Q${sgn*70} ${-102+arm*.15} ${h[0]} ${h[1]}`);
   M(n+'-hand'+side,h[0],h[1]);
  }
  A(n+'-scarf','d',`M-32 -130 C-72 ${-130+step*7} -99 ${-154+step*12} -136 ${-134-step*8} L-145 ${-153-step*10} C-105 ${-170+step*8} -76 ${-143+step*7} -32 -145Z`);
  const blink=(t*1.07+shot*.57)%4.3<.11||pose==='sleep';
  A(n+'-eyeL','ry',blink?1.3:7);A(n+'-eyeR','ry',blink?1.3:7);
  A(n+'-mouth','d',mood==='sad'?'M-9 -83 Q0 -94 9 -83':mood==='wow'?'M-6 -87 A6 8 0 1 0 6 -87 A6 8 0 1 0 -6 -87':'M-10 -89 Q0 -78 10 -89');
  M(n+'-antenna',0,0,1,Math.sin(phase-1.2)*5);
 }
 function burst(id,x,y,dt,col=0){
  for(let k=0;k<16;k++){
   const a=k*Math.PI/8,v=id.startsWith('fire')?350+(k*53%200):125+(k*53%130),life=clamp(dt/.9);
   M(id+k,x+Math.cos(a)*v*life,y+Math.sin(a)*v*life+145*life*life,(1-life)*(.6+k%3*.16),k*23+dt*100);
   O(id+k,dt>=0&&dt<.9?1-life:0);A(id+'ray'+k,'d',`M${x+Math.cos(a)*v*life*.7} ${y+Math.sin(a)*v*life*.7+145*life*life} L${x+Math.cos(a)*v*life} ${y+Math.sin(a)*v*life+145*life*life}`);O(id+'ray'+k,dt>=0&&dt<.9?1-life:0);
  }
 }
 function common(t){
  const u=clamp(t/D),p=(t/beat)%1;
  for(let k=0;k<18;k++)M('dust'+k,(k*173+t*(12+k%3*10))%2060-70,100+(k*127)%720+Math.sin(t+k)*12,.4+k%3*.2,t*10+k*23);
  for(let k=0;k<3;k++)M('cloud'+k,220+k*690+t*(8+k*3),160+k%2*100,1+k%2*.3);
  M('far',-t*11,0);M('near',-t*30,0);
  let zoom=1,fx=960,fy=540;
  if(film===1){zoom=[1+.10*u,1.28+.08*u,1.14,1.0,1.10,1+.12*u,1.12,1,1.04+.035*Math.sin(t/beat*Math.PI)**6,1+.10*u,1.14+.05*u,1.20+.04*u][shot];if(shot===1){fx=850;fy=560}if(shot===2){fx=380+u*1120;fy=580}if(shot===4){fx=270+u*1380;fy=550}if(shot>=9){fx=900;fy=625}}
  else{zoom=[1+.05*u,1.1,1.16,1,1.28,1.35,1.12,1.12,1.35,1,1.20,1,1,1.12,1.40,1.18-.18*u][shot];if([4,5,8,14].includes(shot))fy=620;if(shot===1)fx=450+u*720;if(shot===7)fx=420+u*980}
  A('camera','transform',`translate(${clamp(960-fx*zoom,1920*(1-zoom),0)} ${clamp(540-fy*zoom,1080*(1-zoom),0)}) scale(${zoom})`);
  O('shot-title',film===1&&shot===0?0:(t>.1&&t<1.8?1:0));M('shot-title',lerp(-700,0,smooth((t-.1)/.25)),0);
  for(let k=0;k<10;k++){
   let et=.6+k*beat*.8,dt=t-et;
   let q=clamp(et/D),x=film===1?(shot===0?370+smooth(q)*390:shot===2?380+q*1120:270+q*1380):(shot===0?340+q*850:shot===1?450+q*720:420+q*980);let y=film===1?(shot===4?lerp(740-Math.sin(Math.min(5,Math.floor(q*6))*.8)*110,740-Math.sin((Math.min(5,Math.floor(q*6))+1)*.8)*110,q*6-Math.min(5,Math.floor(q*6)))-Math.sin((q*6%1)*Math.PI)*140-200:600):(shot===1?810-Math.sin(et/beat*Math.PI)**2*145-200:shot===7?810-Math.abs(Math.sin(et/beat*Math.PI))*120-200:610);
   M('collect'+k,x,y+Math.sin(t*4+k)*7,dt<0?1:Math.max(0,1-dt*5),t*35);
   O('collect'+k,dt<.2?1:0);
   burst('spark'+k+'-',x,y,dt);
  }
  for(let k=0;k<5;k++){const x=200+k*380;M('plant'+k,x,910,1+.1*Math.sin(t*1.5+k),Math.sin(t*2+k)*3)}
  for(let k=0;k<14;k++){const a=k*2.399+t*.12;M('orbit'+k,960+Math.cos(a)*(220+k*13),440+Math.sin(a)*(150+k*7),.5+k%3*.15,t*15+k*30)}
  return {u,p};
 }
 function sun(t){const {u,p}=common(t);if(shot>=9){M('moon',1490,310,.65);M('lamp',1170,440,1);O('mail',shot===9?1:0);O('orb',shot===9?0:1)}const hop=Math.abs(Math.sin(t/beat*Math.PI));
  switch(shot){
   case 0: actor('p1',lerp(370,760,smooth(u)),820,t,2.15,'run');M('shield',900,620+hop*7,1.1,-6+Math.sin(t*3)*4);M('heart',1230,490,1+hop*.06);M('sun',1450,270,1+hop*.02,t*4);break;
   case 1: actor('p1',690+Math.sin(t*3)*12,820,t,2.5,'guard');M('shield',930,570,1.45,Math.sin(t*7)*5);for(let k=0;k<7;k++){let q=(t/beat+k*.21)%1;M('dart'+k,1900-q*980,280+k*66,.8,-12);O('dart'+k,q<.91?1:0)}M('heart',1190,460,1+hop*.06);break;
   case 2: actor('p1',380+u*1120,800-hop*22,t,1.9,'run');for(let k=0;k<12;k++){M('foot'+k,260+k*130,835-k%2*15,1,k%2?-8:8);O('foot'+k,smooth((t-k*beat*.45)/.2))}M('ribbon',-t*85,0);break;
   case 3: actor('p1',760+u*300,600-hop*30,t,1.4,'float');M('plane',700+u*300,740-hop*30,2.5,-5+Math.sin(t*2)*4);M('world',960,520,1,t*3);for(let k=0;k<5;k++)M('island'+k,200+k*385,720+Math.sin(t+k)*22,1);break;
   case 4:{let h=u*6,k=Math.min(5,Math.floor(h)),q=h-k;actor('p1',270+h*230,lerp(740-Math.sin(k*.8)*110,740-Math.sin((k+1)*.8)*110,q)-Math.sin(q*Math.PI)*140,t,1.7,'jump');M('mail',1480,510,1+hop*.05,-5);for(let k=0;k<7;k++)M('platform'+k,270+k*230,740-Math.sin(k*.8)*110,1,0);M('sun',1470,220,1+hop*.03);break;}
   case 5: M('postcard',960,500,lerp(.65,1,smooth(u)),-8+u*12);actor('p1',420+u*150,810,t,1.7,'reach');M('stamp',1490,295,1+.05*hop,7+Math.sin(t*2)*3);M('postmark',1390,390,smooth((u-.25)*3),-15);break;
   case 6:{let a=-Math.PI/2+u*Math.PI*1.6;actor('p1',960+Math.cos(a)*330,680+Math.sin(a)*130,t,1.7,'dance');actor('p2',960-Math.cos(a)*330,680-Math.sin(a)*130,t+.2,1.7,'dance','happy',-1);M('heart',960,410,1+hop*.15,t*3);A('thread','stroke-dashoffset',-t*160);break;}
   case 7:for(let k=0;k<9;k++){let ix=k%3,iy=Math.floor(k/3);M('tile'+k,130+ix*570,120+iy*235+Math.sin(t*2+k)*6,1,Math.sin(t+k)*1.7);M('tileSun'+k,435+Math.sin(t*.6+k)*10,65,.26+hop*.01);M('tileCloud'+k,110+(t*12+k*21)%90,65,.25);if(k===0)M('tileFeature'+k,240+Math.sin(t)*50,148,1);if(k===2)M('tileFeature'+k,260,105,.85,t*19);if(k===4)M('tileFeature'+k,150+Math.sin(t)*30,162,.75);if(k===6)M('tileFeature'+k,240+Math.sin(t)*45,175,.7);if(k===8)M('tileFeature'+k,250+Math.sin(t*.8)*45,110+Math.sin(t)*12,.7,-18)}actor('p1',420+u*1120,650+Math.sin(t*2)*65,t,1.05,'float');M('plane',370+u*1120,755+Math.sin(t*2)*65,1.7,-8);break;
   case 8: O('gloom',1-smooth(u*1.6));M('sun',960,300,lerp(.4,1.3,smooth(u)));actor('p1',700+u*90,820,t,2,'dance');actor('p2',1210-u*90,820,t+.2,2,'dance','happy',-1);for(let k=0;k<12;k++)M('flower'+k,100+k*158,910,Math.max(.001,smooth((u-k*.025)*2.1)),Math.sin(t*2+k)*8);break;
   case 9:actor('p1',1320-u*170,810,t,1.7,'run');actor('p2',500,690,t,1.6,'sleep');M('lamp',1170,440,1);O('warm-light',.55+Math.sin(t*2)*.08);M('mail',1050-u*330,590-u*45,.7,-15+u*20);break;
   case 10:actor('p1',980,780,t,1.8,'sit');actor('p2',500,690,t+.1,1.8,'sleep');M('orb',1480-u*650,380+Math.sin(u*Math.PI)*110,1);for(let k=0;k<8;k++)M('bird'+k,1500-u*900+k*40,260+Math.sin(t*2+k)*40,.6,k*4);M('moon',1490,310,.65);break;
   case 11:actor('p1',1005,805,t,2,'hug');actor('p2',500,690,t,2,'sleep');M('orb',960,375,1+.05*Math.sin(t*2));M('moon',1490,310,.65);O('goodnight',smooth((u-.25)*2));break;
  }
 }
 function memory(t){const {u,p}=common(t),hop=Math.abs(Math.sin(t/beat*Math.PI)),cx=420+u*980;
  T('score',String(Math.floor((start+t)*120/10)*10).padStart(6,'0'));T('combo','×'+Math.floor((start+t)/beat+1));
  O('life3',![1,5,12,13].includes(shot)?1:.2);O('two-player',shot>=2&&shot<13?1:.25);
  switch(shot){
   case 0:actor('p1',340+u*850,810,t,1.7,'run','sad');M('puzzle',1460,510,1+hop*.06,t*7);M('panel',1330,350,lerp(.5,1,smooth(u)),-4);break;
   case 1:actor('p1',450+u*720,810-Math.sin(t/beat*Math.PI)**2*145,t,1.7,'jump','wow');for(let k=0;k<5;k++)M('obstacle'+k,1450+k*320-t*210,790,1,0);O('hit',Math.max(0,1-Math.abs(t-D*.45)*4));break;
   case 2:actor('p1',680+u*130,820,t,1.9,'dance');actor('p2',1900-smooth(u)*750,820-hop*60,t+.1,1.9,'jump','happy',-1);O('join',smooth((u-.1)*6)*clamp((1-u)*4));M('sun',1390,250,1);O('gloom',1-smooth(u));break;
   case 3:actor('p1',800,680+Math.sin(t*3)*9,t,1.45,'float');actor('p2',1120,680+Math.sin(t*3)*9,t+.1,1.45,'float','happy',-1);M('boat',960,780+Math.sin(t*3)*9,1.65,Math.sin(t*2)*3);for(let k=0;k<6;k++)M('wave'+k,-t*(20+k*8),780+k*28);M('sun',1430,245,1);break;
   case 4:actor('p1',650+smooth(u)*130,805,t,2.15,'reach');actor('p2',1260-smooth(u)*130,805,t+.1,2.15,'reach','happy',-1);M('bridge',960,850,Math.max(.01,smooth(u*1.8)),0);M('heart',960,430,1+hop*.09);O('choice',smooth(u*3));break;
   case 5:actor('p1',830,795,t,1.75,'sit','sad');actor('p2',1095,795,t,1.75,'sit','sad',-1);M('umbrella',960,390,1.6,Math.sin(t*3)*4);M('rain',-t*45%100,t*170%200);M('bench',960,700,1.2);break;
   case 6:actor('p1',650+u*60,820,t,2,'guard');actor('p2',1180-u*60,820,t+.2,2,'guard','happy',-1);M('boss',960,320-smooth(u)*170,1.6*(1-smooth((u-.5)*2)),Math.sin(t*8)*6);M('shield',960,540,lerp(.35,2,smooth(u)),0);O('gloom',1-smooth(u));burst('heroBurst',960,400,t-D*.65);break;
   case 7:actor('p1',cx,810-hop*120,t,1.7,'jump');actor('p2',cx-230,810-hop*100,t+.2,1.7,'jump');for(let k=0;k<12;k++)M('flower'+k,100+k*155,890,Math.max(.001,smooth((u-k*.04)*3)),Math.sin(t*3+k)*8);T('combo','×'+Math.floor(40+u*60));break;
   case 8:M('bench',960,700,1.2);actor('p1',730,815,t,2.1,'sit');actor('p2',1180,815,t,2.1,'sit','happy',-1);M('heart',960,410,1+hop*.1);for(let k=0;k<7;k++)M('bubble'+k,600+k*120,480-Math.sin(t*.7+k)*100,.6+Math.sin(t+k)*.08);break;
   case 9:actor('p1',760,815,t,1.8,'reach','wow');actor('p2',1150,815,t+.2,1.8,'reach','happy',-1);for(let j=0;j<4;j++){let d=(t+j*.63)%2.3;burst('fire'+j+'-',350+j*410,200+j%2*150,d)}break;
   case 10:actor('p1',960,850,t,2.35,'reach','wow');for(let j=0;j<4;j++)burst('fire'+j+'-',350+j*410,230+j%2*110,(t+j*.44)%2.4);M('shard',960,330+u*170,2.7*(1-u)+.6,t*40);O('afterimage',1-smooth(u));break;
   case 11:actor('p1',960+Math.sin(u*Math.PI*2)*200,805,t,1.9,'run','sad');for(let k=0;k<7;k++){let a=k*Math.PI*2/7+t*.45;M('memory'+k,960+Math.cos(a)*650,420+Math.sin(a)*180,.7+Math.sin(a)*.12,Math.sin(a)*9)}break;
   case 12:actor('p1',510+Math.sin(t*2)*30,810,t,1.8,'sit','sad');actor('p2',1410+Math.sin(t*2)*30,810,t,1.8,'sit','sad',-1);M('clockL',460,300,1);M('clockR',1460,300,1);A('handL','transform',`rotate(${t*18} 0 0)`);A('handR','transform',`rotate(${t*18+180} 0 0)`);A('call-line','stroke-dashoffset',-t*60);break;
   case 13:actor('p1',650+u*180,820,t,2,'reach','sad');M('album',1270,550,1,-6+u*6);M('photo',940+u*270,390+u*120,1-u*.45,-10+u*15);O('p2',1-smooth(u));break;
   case 14:actor('p1',960,820,t,2.8,'hug','happy');M('heart',960,400,.6+smooth(u)*.7);O('heart-fill',smooth(u));for(let k=0;k<12;k++)M('flower'+k,80+k*160,910,Math.max(.001,smooth((u-k*.035)*2)),Math.sin(t*2+k)*6);break;
   case 15:actor('p1',440+u*1000,810-hop*40,t,1.7,'run');M('album',1550,600,.65,-8);O('end-title',smooth((u-.05)*3));M('sun',1460,250,1+.04*hop);for(let k=0;k<9;k++)M('piece'+k,120+k*200,360+Math.sin(t*2+k)*70,.5,t*10+k*18);break;
  }
 }
 function paint(t){film===1?sun(t):memory(t)}
 paint(0);return paint;
}};

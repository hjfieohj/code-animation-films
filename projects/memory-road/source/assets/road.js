/* All motion is a closed-form function of the local composition clock. */
window.MemoryRoad=(()=>{
 const PI=Math.PI,clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
 const mix=(a,b,p)=>a+(b-a)*p;
 const smooth=(a,b,t)=>{let q=clamp((t-a)/(b-a));return q*q*(3-2*q)};
 const pop=q=>{q=clamp(q);return 1+2.4*(q-1)**3+1.4*(q-1)**2};
 const f=n=>Number(n.toFixed(3));
 const P=(d,c,s='none',w=1,e='')=>`<path d="${d}" fill="${c}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
 const E=(x,y,rx,ry,c,e='')=>`<ellipse cx="${f(x)}" cy="${f(y)}" rx="${rx}" ry="${ry}" fill="${c}" ${e}/>`;
 const C=(x,y,r,c,e='')=>`<circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="${c}" ${e}/>`;
 const R=(x,y,w,h,c,rx=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" rx="${rx}"/>`;
 const G=(s,x=0,y=0,sc=1,r=0)=>`<g transform="translate(${f(x)} ${f(y)}) rotate(${f(r)}) scale(${f(sc)})">${s}</g>`;

 function person(x,y,sc,pose,t,friend=false,dir=1,mood='soft',opacity=1){
  let cycle=t*2*PI/.44,run=pose==='run',walk=pose==='walk'||pose==='back',moving=run||walk;
  let swing=moving?Math.sin(cycle)*(run?1:.55):0,bounce=moving?Math.abs(Math.sin(cycle))*(run?7:3):0;
  let tilt=run?10:walk?4:pose==='pull'?-20:pose==='whisper'?14:pose==='reach'?12:pose==='sad'?-6:0;
  let coat=friend?'#639F93':'#E6B053',dark=friend?'#416E71':'#B78249',skin=friend?'#F1C5AC':'#F1CAA6',hair=friend?'#6C4A51':'#4B4545';
  let outline='#304956',pants=friend?'#4C6977':'#4A6B81',headTilt=pose==='sad'?-10:pose==='whisper'?10:pose==='catch'?-13:pose==='hug'?-9:0;
  let bodyScaleY=pose==='land'?.83:pose==='jump'?1.08:1;
  let back=pose==='back';
  function limb(a,b,c,width,color){return P(`M${a[0]} ${a[1]} Q${b[0]} ${b[1]} ${c[0]} ${c[1]}`,'none',color,width)}
  let legs='';
  for(let k=0;k<2;k++){
   let side=k?1:-1,sx=side*13,kx=sx+swing*side*29,ky=-36,fx=swing*side*49,fy=-4;
   if(run){fy-=Math.max(0,-swing*side)*36;kx+=Math.max(0,-swing*side)*19}
   if(pose==='jump'){kx=side*33;ky=-57;fx=side*24;fy=-32}
   if(pose==='land'){kx=side*36;ky=-18;fx=side*40}
   if(pose==='sit'){kx=side*25+15;ky=-44;fx=side*25+32;fy=-8}
   if(pose==='pull'){kx=side*35;ky=-33;fx=side*48-17;fy=-4}
   legs+=limb([sx,-72],[kx,ky],[fx,fy],18,pants)+G(P('M-12-9H6Q24-10 25 1Q25 7 12 7H-15Q-20 0-12-9Z',outline)+P('M-14 6H19','none','#E7D9BA',3),fx,fy,1,0);
  }
  let farArm=[[-22,-109],[-40+swing*19,-77],[-38+swing*42,-48]];
  let nearArm=[[22,-109],[41-swing*19,-77],[37-swing*42,-48]];
  if(pose==='catch'){farArm=[[-22,-109],[23,-123],[81,-111]];nearArm=[[22,-109],[57,-125],[91,-110]]}
  if(pose==='reach'){farArm=[[-22,-109],[22,-132],[83,-139]];nearArm=[[22,-109],[58,-124],[91,-143]]}
  if(pose==='jump'){farArm=[[-22,-109],[-43,-133],[-61,-153]];nearArm=[[22,-109],[47,-82],[65,-63]]}
  if(pose==='land'){farArm=[[-22,-109],[-50,-60],[-70,-36]];nearArm=[[22,-109],[55,-77],[78,-57]]}
  if(pose==='hug'){farArm=[[-22,-109],[8,-65],[38,-89]];nearArm=[[22,-109],[-13,-57],[-33,-86]]}
  if(pose==='pull'){farArm=[[-22,-109],[27,-142],[58,-165]];nearArm=[[22,-109],[62,-136],[75,-163]]}
  if(pose==='highfive'){farArm=[[-22,-109],[-43,-77],[-45,-51]];nearArm=[[22,-109],[52,-149],[69,-177]]}
  if(pose==='highfiveLow'){farArm=[[-22,-109],[-43,-77],[-45,-51]];nearArm=[[22,-109],[52,-108],[69,-131]]}
  if(pose==='whisper'){nearArm=[[22,-109],[51,-142],[43,-152]];farArm=[[-22,-109],[-32,-71],[-14,-61]]}
  if(pose==='sit'||pose==='sad'){farArm=[[-22,-109],[-30,-63],[0,-54]];nearArm=[[22,-109],[33,-69],[16,-52]]}
  let arm=pts=>limb(...pts,18,coat)+C(...pts[2],10,skin)+P(`M${pts[2][0]-3} ${pts[2][1]-3}l6 3`,'none','#CD9B83',1.5);
  // Rotation pivot is the torso centre, so its local geometry is offset back.
  let torso=`<g transform="translate(0 -95) rotate(${tilt}) scale(1 ${bodyScaleY}) translate(0 95)">${arm(farArm)+R(-43,-108,30,57,dark,10)+P('M-26-119Q0-130 27-119L34-57Q0-41-34-57Z',coat,outline,2)+P('M-1-116V-58','none',dark,2)+C(8,-85,2.8,'#F7D99B')+C(8,-69,2.8,'#F7D99B')+arm(nearArm)}</g>`;
  let blink=(t%4.9>4.63&&t%4.9<4.79)||pose==='hug';
  let face=back?'':E(-9,-146,11,6,'#DFA18C','opacity=".45"')+E(25,-147,9,5,'#DFA18C','opacity=".45"')+(blink?P('M-6-157q5 5 10 0 M19-157q5 5 10 0','none',outline,3):E(0,-157,3.4,mood==='wow'?6:4.7,outline)+E(25,-157,3.2,mood==='wow'?6:4.7,outline))+P('M17-152l7 6-7 2',skin,'#D3A381',1.5)+(mood==='sad'?P('M6-135q7-7 15-1','none',outline,2.5):mood==='wow'?E(13,-134,5,7,outline):P('M6-137q9 9 18-2','none',outline,2.5));
  let head=C(0,-160,34,hair)+E(4,-151,33,35,skin)+E(-29,-153,8,11,skin)+face;
  if(back)head=C(0,-157,35,hair)+P('M-31-154Q0-184 31-154V-144Q0-125-31-144Z',hair);
  if(friend)head+=P('M-29-177Q-45-205-16-203Q4-205 9-182Q27-193 39-171L31-155Q8-163 1-184Q-4-168-28-164Z',hair)+C(-28,-196,14,hair)+P('M-44-192q18 3 29-4','none','#DA8D80',7);
  else head+=P('M-39-178Q-25-211 5-207Q32-205 38-178Z','#CC8D4B')+P('M-40-177Q2-189 48-176Q57-169 37-166L-37-167Z','#EDBE6D')+P('M-21-192Q1-200 22-191','none','#F5D6A0',3);
  let scarf=P(`M-21-123Q-55-115 ${-73-Math.sin(cycle-.8)*6} ${-126+(moving?8:0)}L-68-111Q-40-105-12-115Z`,friend?'#DCA58F':'#C8705A')+P('M-22-126Q2-117 26-127L26-114Q1-101-24-114Z',friend?'#E8BAA4':'#D18065');
  let bag=back?R(-25,-106,50,59,'#4C7281',12)+P('M-17-85H17','none','#C4C4A6',3):R(-4,-81,29,30,'#5C7C83',6)+P('M-18-112L22-66','none','#746553',6);
  let headRig=`<g transform="translate(${pose==='pull'?-8:0} ${-145+(pose==='sad'?5:0)}) rotate(${headTilt}) translate(0 145)">${head}</g>`;
  return `<g opacity="${opacity}" transform="translate(${f(x)} ${f(y-bounce)}) scale(${f(sc*dir)} ${f(sc)})">${E(0,5,39,7,'#263C4A','opacity=".13"')}${legs}${torso}${bag}${scarf}${headRig}</g>`;
 }

 function burst(t,start,x,y,n=22,color='#F9D891',size=1){
  let age=t-start;if(age<0||age>1.05)return '';
  let q=age/1.05,out='';
  for(let k=0;k<n;k++){
   let a=k*2.399,dist=(65+(k%5)*13)*(1-(1-q)**3)*size;
   let xx=x+Math.cos(a)*dist,yy=y+Math.sin(a)*dist+70*q*q;
   out+=C(xx,yy,(2+k%3)*(1-q),color);
   if(k%3===0)out+=P(`M${xx} ${yy}l${Math.cos(a)*-12*(1-q)} ${Math.sin(a)*-12*(1-q)}`,'none',color,2);
  }return out;
 }
 function snap(k){
  let sky=['#C5D4BC','#87BFC1','#243D5B','#7E9DA4','#E9C8A1'][k%5];
  let s=R(-120,-95,240,190,'#FFF1CF',4)+R(-109,-84,218,145,sky,2)+C(66,-48,18,'#F8D58C');
  if(k===1)s+=P('M-109 12Q-40-13 22 12T109 12V61H-109Z','#448D9D')+P('M-61 12L63 12 23 48H-34Z','#F9EBCB');
  else s+=P('M-109 30L-59-15 1 24 45-3 109 32V61H-109Z',k===2?'#4D607A':'#8BA391');
  if(k===2){for(let j=0;j<8;j++){let a=j*PI/4;s+=P(`M0-35L${Math.cos(a)*38} ${-35+Math.sin(a)*38}`,'none','#F3C77B',3)}}
  s+=person(-30,59,.42,'sit',.3,false,1,'soft')+(k===4?'':person(28,59,.42,'sit',.3,true,-1,'soft'));
  s+=P('M-84 77H-11','none','#C8B28E',2);return s;
 }

 function mount(root,id,act,D){
  const get=n=>root.querySelector('[data-road="'+n+'"]'),cache={};
  const el=n=>cache[n]||(cache[n]=get(n));
  const A=(n,k,v)=>{let q=el(n);if(q)q.setAttribute(k,String(v))};
  const O=(n,v)=>A(n,'opacity',f(clamp(v)));
  const M=(n,x=0,y=0,sx=1,r=0,sy=sx)=>A(n,'transform',`translate(${f(x)} ${f(y)}) rotate(${f(r)}) scale(${f(sx)} ${f(sy)})`);
  const H=(n,s)=>{let q=el(n);if(q)q.innerHTML=s};
  function camera(cx,cy,s=1){M('world',960-cx*s,505-cy*s,s);M('far',-(cx-960)*.18,-(cy-540)*.1,1)}
  function actor(n,x,y,s,pose,t,friend=false,dir=1,mood='soft',opacity=1){H(n,person(x,y,s,pose,t,friend,dir,mood,opacity))}

  function town(t){
   let x,y=825,pose='walk',mood='soft',cx=960,cy=540,z=1;
   if(t<4.62){let u=smooth(1.2,4.62,t);x=mix(430,1450,u);cx=mix(850,1390,u);z=mix(1.08,1,u);O('photo',1);M('photo',x+10,735,.40,-8);O('gloom',.12)}
   else if(t<7.96){let q=smooth(4.62,6.4,t);x=mix(1450,2025,q);pose=t<5.3?'run':t<6.45?'jump':'land';y=825-Math.sin(clamp((t-5.3)/1.15)*PI)*145;mood=t>6.3?'wow':'soft';cx=mix(1390,2300,smooth(4.62,7.6,t));z=mix(1,1.34,smooth(5.6,7.6,t));cy=mix(540,650,smooth(5.6,7.6,t));let p=clamp((t-6.15)/1.81),px=mix(1900,2410,p),py=mix(660,710,p)-Math.sin(p*PI)*260;M('photo',px,py,.54,mix(-12,28,p));O('photo',1);O('gloom',mix(.12,.3,smooth(6.4,7.5,t)))}
   else {let run=smooth(9.25,11.46,t);x=mix(2025,3420,run);pose=t<8.35?'reach':t<9.25?'stand':'run';mood='soft';cx=mix(2300,3350,smooth(8.75,11.46,t));cy=mix(650,530,smooth(8,9.5,t));z=mix(1.34,.92,smooth(8.25,9.5,t));let place=smooth(8.1,8.65,t);M('photo',mix(2410,2462,place),mix(710,835,place),mix(.54,1,place),28*(1-place),mix(.54,.43,place));O('photo',1-smooth(8.55,8.85,t));O('gloom',.3*(1-smooth(7.96,8.7,t)))}
   actor('p1',x,y,1.12,pose,t,false,1,mood);
   let enter=smooth(7.3,7.96,t),run=smooth(9.25,11.46,t),p2x=mix(2780,2495,enter)+run*1100;
   actor('p2',p2x,825,1.10,t<8.65?'catch':t<9.25?'stand':'run',t,true,t<9.25?-1:1,'soft',smooth(7.25,7.55,t));
   for(let k=0;k<4;k++){let q=smooth(8.45+(3-k)*.12,8.85+(3-k)*.12,t);O('bridge'+k,q);M('bridge'+k,2135+k*109,835+Math.sin((1-q)*PI)*-130,q||.001,(-1)**k*4*(1-q),.43*q||.001)}
   H('bits',burst(t,7.96,2410,708,28,'#F9D78B',1.2));O('spark',0);O('shadow1',0);
   let a=smooth(.4,1.65,t);M('album',960,540,1+a*2.4,-3*(1-a));O('album',1-a);
   camera(cx,cy,z);
  }

  function coast(t){
   const seaEnd=3.88;let q=clamp(t/seaEnd),bx=mix(700,2010,smooth(0,seaEnd,t)),by=760+Math.sin(t*3.2)*7;
   for(let k=0;k<6;k++)M('wave'+k,-(t*(30+k*10))%240,Math.sin(t*1.3+k)*3);
   M('boat',bx,by,1,Math.sin(t*2.5)*2);O('boat',1);
   let wq=clamp((t-.9)/2.7),wy=1050-Math.sin(wq*PI)*315;M('whale',mix(1350,2200,wq),wy,.67,-12+30*wq);O('whale',t>.9&&t<3.6?1:0);
   M('spray',bx+300,675,.7);O('spray',Math.sin(wq*PI)*.8);
   if(t<seaEnd){
    actor('p1',bx-88,by-69,.83,t>1.25&&t<2.8?'reach':'sit',t,false,1,t>1.25&&t<2.8?'wow':'soft');
    actor('p2',bx+81,by-69,.83,'sit',t,true,-1,'soft');camera(mix(900,1900,q),570,mix(.87,1,q));
   }else{
    let u=clamp((t-seaEnd)/(D-seaEnd)),run=smooth(seaEnd,6.05,t),x=mix(2140,2820,run),x2=mix(2280,2950,run);
    const ground=x=>751+150*Math.sin(clamp((x-2310)/790)*PI);
    let pose=t<5.95?'run':'highfive';actor('p1',x,ground(x),1.0,pose,t,false,1);actor('p2',x2,ground(x2),1.0,t<5.95?'run':'highfiveLow',t,true,t<5.95?1:-1);
    camera(mix(1900,2850,smooth(seaEnd,6.05,t)),mix(570,690,smooth(seaEnd,6.05,t)),mix(1,1.16,smooth(seaEnd,6.05,t)));
    H('spray',burst(t,6.17,2889,ground(2889)-172,18,'#F7D38B',.7));O('spray',1);
   }
  }

  function weather(t){
   let reveal=smooth(3.44,5.95,t),run=smooth(6.26,D,t);
   O('warm',reveal);M('cloud',960,285-reveal*365,1-reveal*.18,Math.sin(t*1.7)*2,1-reveal*.94);O('cloud',1-smooth(5.6,6.2,t));
   M('sun',970,320,.3+pop(reveal)*.7);O('sun',reveal);
   let rain='';if(t<5.5){for(let k=0;k<90;k++){let xx=(k*139+t*95)%2500-250,yy=(k*73+t*470)%1400-200;rain+=P(`M${f(xx)} ${f(yy)}l-13 38`,'none','#D0DDD6',2,`opacity="${.33*(1-reveal)}"`)}}
   H('rain',rain);
   M('umbrella',1000,558,1,-3+Math.sin(t*.8)*1.3);O('umbrella',1-smooth(3.1,3.6,t));
   if(t<3.44){actor('p1',894,828,1.0,'sit',t,false,1,'sad');actor('p2',1084,828,1.0,'sit',t,true,-1,'soft');camera(1010,617,1.17-.1*smooth(2,3.44,t))}
   else if(t<6.26){let q=smooth(3.44,4.25,t),px=mix(894,680,q),px2=mix(1084,1320,q);actor('p1',px,838,1.06,'pull',t,false,-1);actor('p2',px2,838,1.06,'pull',t,true,1);camera(1000,mix(617,510,reveal),mix(1.07,.94,reveal));A('rope','d',`M970 ${285-reveal*300}Q850 420 ${px-42} 644 M970 ${285-reveal*300}Q1200 430 ${px2+42} 644`)}
   else{let x=mix(680,1740,run);actor('p1',x,838-Math.abs(Math.sin((t-6.26)*PI/.48))*62,1.02,'run',t,false,1);actor('p2',x-145,838-Math.abs(Math.sin((t-6.26)*PI/.48-.6))*48,1.02,'run',t,true,1);camera(mix(1000,1450,run),540,.94)}
   O('rope',t>3.44&&t<6.2?1:0);
   let bits='';for(let k=0;k<7;k++){
    let when=6.4+k*.39,x=760+k*159,y=675-(k%2)*75,p=smooth(when,when+.16,t);
    M('light'+k,x,y,1-p*.9,k*8);O('light'+k,t>=6.1&&t<when+.16?1-p:0);bits+=burst(t,when,x,y,12,'#FFE0A0',.58);
   }H('burst',bits);
  }

  function fireworks(t){
   let out='';
   for(let k=0;k<5;k++){
    const start=3.42+k*.66,age=t-start,cx=570+k*245,cy=270+(k%2)*90,col=['#F4CE8C','#E9A18B','#BAD7BF','#EFDCA8','#CFB2BE'][k];
    if(age<-.34||age>1.65)continue;
    if(age<0){let q=(age+.34)/.34;out+=P(`M${cx} ${740-q*400}v-40`,'none',col,4);continue}
    let q=age/1.65,expand=1-(1-q)**3,fall=q*q*95;
    for(let j=0;j<34;j++){let a=j/34*PI*2,r=(k%2?150:190)*expand,xx=cx+Math.cos(a)*r,yy=cy+Math.sin(a)*r+fall;if(k===1){xx=cx+Math.sin(a)**3*r;yy=cy-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))*r/16+fall}if(k===3){let petal=.68+.32*Math.cos(a*5)**2;xx=cx+Math.cos(a)*r*petal;yy=cy+Math.sin(a)*r*petal+fall}out+=P(`M${f(xx)} ${f(yy)}l${f(-Math.cos(a)*17*(1-q))} ${f(-Math.sin(a)*17*(1-q))}`,'none',col,3.2,`opacity="${1-q}"`)+C(xx,yy,2*(1-q),col)}
   }return out;
  }

  function festival(t){
   M('wheel',1880,700,1,0);O('flash',0);
   let fade=smooth(7,9,t);O('far',1-fade*.75);
   let camZ=t<3.15?mix(1.6,1.3,smooth(0,3.15,t)):mix(1.3,.86,smooth(3.15,4.7,t));
   camera(980,t<3.15?680:mix(680,530,smooth(3.15,4.7,t)),camZ);
   let lonely=smooth(7.7,9.3,t);
   actor('p1',850,835,1.22,t<3.15?'sit':t<7?'reach':'reach',t,false,1,lonely>.4?'sad':'soft');
   actor('p2',1045,835,1.20,t<3.15?'whisper':'sit',t,true,-1,'soft',1-lonely);
   let rise=smooth(2.6,3.75,t);M('lantern',mix(960,940,rise),mix(652,180,rise),1-rise*.65,-rise*15);O('lantern',t<3.75?1:0);
   H('fireworks',fireworks(t));
   for(let k=0;k<4;k++){
    O('mem'+k,0);
    if(t>=7&&t<9.8&&k===2){let q=smooth(7,8.55,t),back=smooth(8.55,9.8,t);M('mem'+k,960,475,mix(.03,5.6,q)*(1-back*.78),-6+back*12);O('mem'+k,smooth(7,7.3,t))}
    if(t>=9.8){let u=smooth(9.8,D,t),a=k*PI/2-.5+u*1.25,xx=960+Math.cos(a)*610,yy=470+Math.sin(a)*250;M('mem'+k,xx,yy,1.20,-9+Math.sin(a)*8);O('mem'+k,1)}
   }
   if(t>=9.8){camera(960,540,1);actor('p1',960+Math.sin((t-9.8)*1.2)*70,860,1.3,'reach',t,false,1,'sad')}
  }

  function hand(x,y,r,flip=1){
   return `<g transform="translate(${f(x)} ${f(y)}) rotate(${r}) scale(${flip} 1)">${R(-47,65,94,180,'#DFA94F',17)}${R(-51,54,102,34,'#F4C77C',8)}${E(0,11,43,62,'#F0C9A3')}${P('M-34 11Q-83-20-71-41Q-58-52-37-17L-32-68Q-29-89-13-82L-10-39-7-88Q-5-104 9-100L17-45 20-82Q24-97 36-87L41-26Q55-56 65-41Q71-20 43 25L26 63H-25Z','#F0C9A3')}${P('M-17 4Q0-6 21 4','none','#D5A183',2)}</g>`;
  }
  function ending(t){
   let desk=smooth(3.5,4.25,t)*(1-smooth(6.8,7.45,t)),dawn=smooth(6.8,7.45,t);
   O('stations',1-smooth(3.5,4.2,t));O('desk',desk);O('dawnWorld',dawn);O('largeHand',0);
   actor('stationP1',530,815,1.25,'sad',t,false,1,'sad');actor('stationP2',1460+smooth(1.4,3.4,t)*270,815,1.23,'walk',t,true,1,'soft',1-smooth(2.4,3.45,t));
   M('train',mix(2850,800,smooth(1.2,3.5,t)),590,1);O('train',smooth(1.2,1.8,t));
   let l=smooth(.25,2,t);M('letter',mix(560,1100,l),615-Math.sin(l*PI)*250,.55,mix(-15,32,l));O('letter',1-smooth(2.0,2.5,t));
   let tuck=smooth(4.1,5.3,t);M('lastPhoto',mix(1600,1230,tuck),mix(850,480,tuck),1.35,mix(30,6,tuck));O('lastPhoto',1);O('albumPhoto2',0);
   H('handL',hand(mix(560,700,smooth(3.5,4.5,t)),mix(1000,785,smooth(3.5,4.5,t)),-20));
   H('handR',hand(mix(1520,1355,tuck),mix(1020,630,tuck),22,-1));
   for(let k=0;k<3;k++)M('albumPhoto'+k,[620,900,1230][k],[450,540,470][k],1,0);
   let hug=smooth(7.4,9.8,t),go=smooth(11.5,D,t),hx=850+Math.sin(go*PI)*190+110*go,hy=860-270*go,scale=mix(1.4,.36,go);
   actor('hillP1',hx,hy,scale,t<9.8?'hug':t<11.5?'stand':'back',t,false,1,t<8.6?'sad':'soft');
   M('heldAlbum',hx+2,hy-scale*79,.42*scale,-5);O('heldAlbum',1-smooth(11.2,11.7,t));
   let age=t-7.55,tears='';if(age>0&&age<1.4){let q=clamp(age/1.4);tears=P('M0-9Q-12 7 0 12Q12 7 0-9Z','#9AC5C3');tears=G(tears,864,651+q*q*213,.6,0)}
   tears+=burst(t,8.95,864,864,12,'#F5D38B',.3);H('tear',tears);
   for(let k=0;k<7;k++){let a=k/6,q=smooth(11.4+k*.16,11.78+k*.16,t);M('step'+k,850+Math.sin(a*PI)*190+110*a,875-270*a,.9*q||.001,(-1)**k*6,.30*q||.001);O('step'+k,q)}
   O('endTitle',smooth(12,13.1,t));
  }
  if(act===3){for(let k=0;k<4;k++)H('mem'+k,snap(k))}
  if(act===4)H('lastPhoto',snap(4));
  const paints=[town,coast,weather,festival,ending],clock={t:0};
  const paint=()=>paints[act](clock.t);
  paint();
  const tl=gsap.timeline({paused:true});
  tl.to(clock,{t:D,duration:D,ease:'none',onUpdate:paint},0);
  window.__timelines[id]=tl;
 }
 return {mount};
})();

/* Original mesh-based clay garden, rebuilding the studied miniature material language.
 * Geometry, posing, normal maps, lighting and depth-of-field are deterministic.
 * Three.js r160 (MIT), frozen locally; sy-styles-20 credited as visual/motion study.
 */
const {clamp,lerp,inv,E,hash}=Reel;
const stage=Reel.makeStage('#d9c7b0');
const renderer=new THREE.WebGLRenderer({antialias:true,alpha:false,preserveDrawingBuffer:true});
renderer.setSize(1920,1080);renderer.setPixelRatio(1);renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.05;
renderer.domElement.style.cssText='position:absolute;inset:0;width:1920px;height:1080px';stage.appendChild(renderer.domElement);
const scene=new THREE.Scene();scene.background=new THREE.Color('#c6c5b1');
const camera=new THREE.PerspectiveCamera(35,1920/1080,.1,50);
const hemi=new THREE.HemisphereLight('#d6ecf6','#77543c',1.7);scene.add(hemi);
const key=new THREE.DirectionalLight('#ffdfb6',3.2);key.position.set(-3.8,6.3,4.4);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.camera.left=-3.8;key.shadow.camera.right=3.8;key.shadow.camera.top=4.3;key.shadow.camera.bottom=-2;key.shadow.camera.near=.1;key.shadow.camera.far=20;key.shadow.bias=-.0003;key.shadow.normalBias=.018;key.shadow.radius=3;scene.add(key);
const rim=new THREE.DirectionalLight('#ffe4a5',1.7);rim.position.set(2.2,3.4,-3.5);scene.add(rim);
const fill=new THREE.DirectionalLight('#badbe5',.8);fill.position.set(4,2,2.4);scene.add(fill);
function canvasTexture(draw,size=256){const c=document.createElement('canvas');c.width=c.height=size;draw(c.getContext('2d'),size);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t;}
const normal=canvasTexture((g,s)=>{
 const im=g.createImageData(s,s);for(let y=0;y<s;y++)for(let x=0;x<s;x++){
  const k=(y*s+x)*4,dx=x-s*.34,dy=(y-s*.43)*.85,r=Math.hypot(dx,dy),ridge=Math.sin(r*.69+Math.sin(y*.04)*2.2)*.9;
  im.data[k]=128+ridge*dx/Math.max(1,r)*12+(hash(x*17+y*71)-.5)*9;
  im.data[k+1]=128+ridge*dy/Math.max(1,r)*12+(hash(x*31+y*23)-.5)*9;im.data[k+2]=254;im.data[k+3]=255;
 }g.putImageData(im,0,0);
});normal.colorSpace=THREE.NoColorSpace;
const mats={};function clay(color,rough=.88){if(!mats[color])mats[color]=new THREE.MeshStandardMaterial({color,roughness:rough,metalness:0,normalMap:normal,normalScale:new THREE.Vector2(.50,.50)});return mats[color]}
const brown=clay('#805139'),dark=clay('#69412e'),orange=clay('#E88743'),cream=clay('#F0DEBD'),green=clay('#598448'),red=clay('#BA5040'),gold=clay('#EDBA54'),white=clay('#EEE8D8');
const glossy=new THREE.MeshPhysicalMaterial({color:'#191d1b',roughness:.16,clearcoat:.8,clearcoatRoughness:.1});
function ball(parent,mat,pos,scale,seed=1){const geo=new THREE.SphereGeometry(1,48,32),a=geo.attributes.position;
 for(let i=0;i<a.count;i++){let x=a.getX(i),y=a.getY(i),z=a.getZ(i),n=1+.012*Math.sin(x*11.7+y*7.3+seed)*Math.sin(z*10.1-y*6.2)+.004*Math.sin(x*31+y*17+seed);a.setXYZ(i,x*n,y*n,z*n)}geo.computeVertexNormals();
 const m=new THREE.Mesh(geo,mat);m.position.set(...pos);m.scale.set(...scale);m.castShadow=m.receiveShadow=true;parent.add(m);return m;
}
function tube(parent,pts,r,mat){const curve=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p))),m=new THREE.Mesh(new THREE.TubeGeometry(curve,24,r,8,false),mat);m.castShadow=m.receiveShadow=true;parent.add(m);return m}
const woodTex=canvasTexture((g,s)=>{g.fillStyle='#967452';g.fillRect(0,0,s,s);for(let y=0;y<s;y++){g.strokeStyle=`rgba(58,34,19,${.05+hash(y+4)*.13})`;g.lineWidth=.5+hash(y*3)*1.4;g.beginPath();for(let x=0;x<=s;x+=4){let yy=y+Math.sin(x*.018+y)*1.4;x?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}},512);woodTex.repeat.set(3,3);
const floorMat=new THREE.MeshStandardMaterial({map:woodTex,roughness:.9});
const floor=new THREE.Mesh(new THREE.PlaneGeometry(40,40),floorMat);floor.rotation.x=-Math.PI/2;floor.position.y=-.39;floor.receiveShadow=true;scene.add(floor);
const profile=[new THREE.Vector2(0,-.32),new THREE.Vector2(2.13,-.32),new THREE.Vector2(2.26,-.27),new THREE.Vector2(2.28,-.18),new THREE.Vector2(2.23,-.13),new THREE.Vector2(0,-.13)];
const board=new THREE.Mesh(new THREE.LatheGeometry(profile,96),floorMat);board.receiveShadow=board.castShadow=true;scene.add(board);
const meadow=ball(scene,green,[0,-.13,0],[1.95,.16,1.82],42);
const skytex=canvasTexture((g,s)=>{const gr=g.createLinearGradient(0,0,0,s);gr.addColorStop(0,'#83A7B7');gr.addColorStop(.62,'#BDCCBE');gr.addColorStop(1,'#D4C9AC');g.fillStyle=gr;g.fillRect(0,0,s,s);const id=g.getImageData(0,0,s,s);for(let i=0;i<id.data.length;i+=4){const n=(hash(i*.27)-.5)*5;for(let c=0;c<3;c++)id.data[i+c]+=n}g.putImageData(id,0,0)},512);
const backdrop=new THREE.Mesh(new THREE.PlaneGeometry(14,9),new THREE.MeshStandardMaterial({map:skytex,roughness:1}));backdrop.position.set(0,2.7,-3.5);backdrop.receiveShadow=true;scene.add(backdrop);
const clouds=[];
for(const [i,x,y,z,s] of [[0,-1.55,2.55,-3.1,.70],[1,1.85,2.95,-3.15,.62]]){
 const group=new THREE.Group();group.position.set(x,y,z);scene.add(group);for(const [cx,cy,rx,ry] of [[-.40,0,.32,.22],[-.08,.17,.42,.34],[.35,.01,.34,.23],[0,-.1,.62,.15]])ball(group,white,[cx*s,cy*s,0],[rx*s,ry*s,.024],40+i);
 tube(scene,[[x,y+.3,z],[x,y+1.8,z]],.007,new THREE.MeshStandardMaterial({color:'#A99C7D',roughness:1}));clouds.push(group);
}
const bulbMat=new THREE.MeshStandardMaterial({color:'#FFECC2',emissive:'#FFC879',emissiveIntensity:2,roughness:.45});
const bulbs=[];const wire=[];
for(let i=0;i<11;i++){const x=-4+i*.8,y=3.1-.30*Math.sin(i*.6+.2);wire.push([x,y,-3.05]);const b=ball(scene,bulbMat,[x,y-.06,-3.05],[.045,.063,.045],i);bulbs.push(b)}tube(scene,wire,.009,clay('#6C6D55'));
const mushroomGroups=[];
for(const [i,x,z,s] of [[0,-1.1,-.35,.82],[1,-1.52,-.85,.58]]){
 const group=new THREE.Group();group.position.set(x,0,z);group.scale.setScalar(s);scene.add(group);
 ball(group,cream,[0,.28,0],[.105,.30,.105],90+i);ball(group,red,[0,.59,0],[.43,.24,.43],80+i);
 for(let j=0;j<8;j++){const a=j*2.4;ball(group,white,[Math.cos(a)*.30,.70+(j%3)*.035,Math.sin(a)*.30],[.048,.02,.048],j+10)}mushroomGroups.push(group);
}
const flowers=[];
for(const [i,x,z,s] of [[0,1.18,-.38,.94],[1,1.53,.04,.71],[2,.84,-1.0,.86]]){
 const gr=new THREE.Group();gr.position.set(x,0,z);scene.add(gr);tube(gr,[[0,0,0],[.025,.28,0],[.04,.64,0]],.023,green);
 const flower=new THREE.Group();flower.position.set(.04,.65,0);flower.rotation.x=-.35;gr.add(flower);
 for(let j=0;j<6;j++){const a=j*Math.PI/3;const pet=ball(flower,white,[Math.cos(a)*.14,Math.sin(a)*.14,0],[.12,.075,.035],j+i*6);pet.rotation.z=a;}
 ball(flower,gold,[0,0,.026],[.075,.075,.045],i);const leaf=ball(gr,green,[-.10,.26,0],[.12,.045,.055],i);leaf.rotation.z=.5;flowers.push({gr,s,phase:i});
}
for(let i=0;i<14;i++){const a=i*2.399,r=.9+hash(i+53)*.8,x=Math.cos(a)*r,z=Math.sin(a)*r;for(let j=0;j<3;j++)tube(scene,[[x,0,z],[x+(j-1)*.05,.12+hash(i+j)*.12,z+.01]],.022,green)}
for(let i=0;i<5;i++)ball(scene,clay('#8D9C8F'),[-.6+i*.23,.018,.95+Math.sin(i)*.13],[.07+hash(i)*.06,.045,.06],i+50);
const bird=new THREE.Group();scene.add(bird);
const torso=ball(bird,brown,[0,.71,0],[.48,.62,.43],7);
ball(bird,orange,[0,.82,.305],[.38,.41,.17],13);ball(bird,cream,[0,.44,.315],[.31,.27,.13],16);
const head=new THREE.Group();head.position.set(.015,1.29,.08);bird.add(head);
ball(head,brown,[0,0,0],[.345,.325,.31],18);ball(head,orange,[0,-.065,.224],[.285,.235,.12],25);
const eyeMeshes=[];
for(let j of [-1,1]){
 const e=ball(head,glossy,[j*.155,.042,.29],[.055,.060,.037],j+54);eyeMeshes.push(e);ball(head,new THREE.MeshBasicMaterial({color:'#FFF7E6'}),[j*.155-.016,.062,.323],[.012,.015,.008],19);
 ball(head,clay('#E9A180'),[j*.225,-.070,.294],[.050,.025,.018],30+j);
}
const beakMat=clay('#E8B34F'),upper=new THREE.Mesh(new THREE.ConeGeometry(.077,.20,24),beakMat),lower=new THREE.Mesh(new THREE.ConeGeometry(.071,.17,24),beakMat);upper.position.set(0,-.054,.365);lower.position.set(0,-.094,.361);upper.rotation.x=lower.rotation.x=Math.PI/2;upper.castShadow=lower.castShadow=true;head.add(upper,lower);
const wings=[];
for(let j of [-1,1]){
 const wing=new THREE.Group();wing.position.set(j*.40,.96,-.02);bird.add(wing);const w=ball(wing,dark,[j*.018,-.20,0],[.125,.35,.31],31+j);w.rotation.z=j*-.08;
 for(let k=0;k<3;k++)tube(wing,[[j*.115,-.10-k*.05,.14],[j*.13,-.22-k*.04,.02],[j*.09,-.37-k*.02,-.1]],.007,clay('#5C3C2C'));wings.push(wing);
}
for(let i=-1;i<=1;i++){const tail=ball(bird,dark,[i*.075,.50,-.46],[.085,.13,.31],i+55);tail.rotation.x=-.35;tail.rotation.z=i*.12}
for(let j of [-1,1]){tube(bird,[[j*.17,.28,.02],[j*.17,.07,.065]],.036,orange);for(let k=-1;k<=1;k++)tube(bird,[[j*.17,.065,.065],[j*.17+k*.07,.035,.23]],.026,orange)}
const lumps=[[-.42,.12,.34,brown],[.36,.22,.27,orange],[.02,-.3,.22,cream]].map(([x,z,r,mat],i)=>{const b=ball(scene,mat,[x,3,z],[r,r,r],i+51);return{mesh:b,x,z,r,t0:[.15,.55,.9][i]}});
const note=new THREE.Group();scene.add(note);const noteMat=clay('#A88BB6');ball(note,noteMat,[0,0,0],[.11,.075,.045],61);tube(note,[[.08,.0,0],[.08,.38,0],[.22,.25,0]],.023,noteMat);
// Depth-aware finishing: optical blur comes from scene depth, not a backdrop overlay.
const rt=new THREE.WebGLRenderTarget(1920,1080,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});rt.depthTexture=new THREE.DepthTexture(1920,1080);rt.depthTexture.type=THREE.UnsignedShortType;
const postScene=new THREE.Scene(),postCamera=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const post=new THREE.ShaderMaterial({uniforms:{tColor:{value:rt.texture},tDepth:{value:rt.depthTexture},focus:{value:6},near:{value:.1},far:{value:50},seed:{value:0}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`
 varying vec2 vUv;uniform sampler2D tColor,tDepth;uniform float focus,near,far,seed;
 float noise(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7))+seed*13.71)*43758.5453);}
 void main(){float depth=texture2D(tDepth,vUv).x;float d=(near*far)/(far-(far-near)*depth);float coc=min(abs(d-focus)/max(d,.1)*.032,.022);vec3 col=texture2D(tColor,vUv).rgb;
  for(int i=0;i<16;i++){float fi=float(i)+.5,a=fi*2.399963,r=sqrt(fi/16.)*coc;col+=texture2D(tColor,vUv+vec2(cos(a)/1.77778,sin(a))*r).rgb;}col/=17.;
  float v=1.-.11*pow(length((vUv-.5)*vec2(1.3,1.)),2.);col*=v;col+=(noise(vUv*vec2(1920.,1080.))-.5)*.009;gl_FragColor=vec4(col,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
 }`});postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),post));
const cap=document.createElement('div');cap.id='cap';cap.innerHTML='小小的我，也会发光<small>EVERY LITTLE VOICE MATTERS</small>';stage.appendChild(cap);
const HOPS=[4.05,4.75];
function hop(t){let y=0,s=1,x=0;for(const at of HOPS){const u=t-at;if(u>-.25&&u<0)s=Math.min(s,1-.15*Math.sin((u+.25)/.25*Math.PI/2));if(u>=0&&u<.42){const v=u/.42;y=Math.max(y,.28*4*v*(1-v));s=Math.max(s,1+.10*Math.sin(v*Math.PI))}if(u>=.42&&u<.62)s=Math.min(s,1-.12*Math.sin((u-.42)/.2*Math.PI));x+=.3*E.inOutSine(clamp(u/.42))}return{x,y,s}}
Reel.scene({duration:10,fps:30,fonts:['900 64px Print'],cues:[{t:.47,sfx:'land'},{t:.87,sfx:'land'},{t:1.22,sfx:'land'},{t:2.4,sfx:'boing'},{t:4.05,sfx:'pop'},{t:4.75,sfx:'pop'},{t:5.75,sfx:'chime'},{t:7,sfx:'boing2'}],render(tRaw){
 const frame=Math.floor(tRaw*20.4+1e-6),t=frame/20.4,form=E.inOutSine(inv(2.05,3.05,t));
 for(const [i,b]of lumps.entries()){
  const u=t-b.t0;let y=3;if(u>=0&&u<.32)y=lerp(2.6,b.r,E.inQuad(u/.32));else if(u>=.32&&u<.62){const v=(u-.32)/.3;y=b.r+.22*4*v*(1-v)}else if(u>=.62)y=b.r;
  const merge=E.inOutSine(inv(1.35,2.15,t));b.mesh.position.set(lerp(b.x,(i-1)*.06,merge),y,lerp(b.z,0,merge));const k=b.r*(1-.97*form);b.mesh.scale.set(k*(1+merge*.09),k*(1-merge*.10),k);b.mesh.visible=form<.995;
 }
 const h=hop(t),flap=t>6.7&&t<7.9?.45+.45*Math.sin((t-6.7)*24):0;
 bird.visible=t>=2.05;bird.scale.set(form*(1+.025*Math.sin(frame*1.7)),form*h.s,form);bird.position.set(-.05+h.x+(hash(frame+3)-.5)*.003,h.y+(flap?.035*Math.abs(Math.sin((t-6.7)*12)):0),0);bird.rotation.y=.25+E.inOutSine(inv(8.2,8.7,t))*.15;
 head.rotation.y=t<3.4?0:t<3.9?.40:t<5.5?-.16:.18;head.rotation.z=t>8.2?-.16*E.outBack(inv(8.2,8.6,t)):t>5.6&&t<6.6?.09:0;
 const blink=(t>3.15&&t<3.3)||(t>3.6&&t<3.72)||(t>8.95&&t<9.1);eyeMeshes.forEach(e=>e.scale.y=blink?.006:.060);
 const talk=t>5.6&&t<6.6?(Math.floor((t-5.6)*6)%2?.07:.32):0;upper.rotation.x=Math.PI/2-talk;lower.rotation.x=Math.PI/2+talk*.7;
 wings.forEach((w,i)=>w.rotation.z=(i?1:-1)*flap*.72);
 flowers.forEach(({gr,s,phase})=>{let g=.42+.58*E.inOutSine(inv(4.8+phase*.16,8.0+phase*.12,t));gr.scale.setScalar(s*g);gr.rotation.z=Math.sin(t*1.6+phase)*.035});
 const nu=clamp((t-5.75)/1.6),ns=t>5.75&&t<7.35?.75*E.outBack(clamp(nu*4))*(1-E.inQuad(clamp((nu-.75)/.25))):0;note.scale.setScalar(Math.max(0,ns));note.position.set(bird.position.x+.55+nu*.12,1.67+nu*.7,.16);note.rotation.y=.25;
 clouds.forEach((c,i)=>c.rotation.z=Math.sin(t*.7+i)*.01);
 const u=E.inOutSine(inv(0,10,t)),close=E.inOutSine(inv(5.1,5.75,t))*(1-E.inOutSine(inv(6.3,6.9,t)));
 camera.position.set(lerp(2.20,1.4,u),lerp(1.55,1.35,u),lerp(6.4,5.4,u)-.45*close);const target=new THREE.Vector3(.12+h.x*.3,.86+close*.1,-.05);camera.lookAt(target);
 post.uniforms.focus.value=camera.position.distanceTo(new THREE.Vector3(bird.position.x,1.29,.28));post.uniforms.seed.value=frame%97;
 key.intensity=3.2*(1+(hash(frame*9.1)-.5)*.018);renderer.setRenderTarget(rt);renderer.render(scene,camera);renderer.setRenderTarget(null);renderer.render(postScene,postCamera);
 const a=E.outCubic(inv(8.4,9.0,t));cap.style.opacity=a;cap.style.transform=`translateY(${(1-a)*-14}px)`;
}});

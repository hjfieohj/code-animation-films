import * as T from './three.module.js';
import {mulberry,lerp,seg,ss,hash,TAU} from './lemo-lib.js';
import {spring} from './acting.js';
import {DURATION,BPM,BEAT,SECTION,CUES} from './timeline.js';
import {pointVertex,pointFragment,trailVertex,trailFragment,quadVertex,downFragment,blurFragment,finalFragment} from './shaders.js';
const LOW=new URLSearchParams(location.search).get('proof')==='1',W=LOW?960:1920,H=LOW?540:1080;
const canvas=document.getElementById('field'),renderer=new T.WebGLRenderer({canvas,antialias:false,alpha:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
renderer.setPixelRatio(1);renderer.setSize(W,H,false);renderer.outputColorSpace=T.LinearSRGBColorSpace;renderer.toneMapping=T.NoToneMapping;
const scene=new T.Scene();scene.background=new T.Color('#03050c');const camera=new T.PerspectiveCamera(41,W/H,.1,100);
const RAND=mulberry(20261026),N=52000;
const crystalGeo=new T.IcosahedronGeometry(2.9,0),cp=crystalGeo.attributes.position.array;
const edgeGeo=new T.EdgesGeometry(crystalGeo),ep=edgeGeo.attributes.position.array;
function particleData(n){let seed=new Float32Array(n*4),crystal=new Float32Array(n*3),grid=new Float32Array(n*3),pos=new Float32Array(n*3);for(let i=0;i<n;i++){
 let a=RAND(),b=RAND(),c=RAND(),d=RAND();seed.set([(i+.5)/n,(i*.61803398875)%1,c,d],i*4);
 if(c<.16){let e=Math.floor(a*(ep.length/6))*6;for(let k=0;k<3;k++)crystal[i*3+k]=lerp(ep[e+k],ep[e+3+k],b)+(RAND()-.5)*.025;}
 else{let f=Math.floor(a*20)*9,u=Math.sqrt(b),v=d;for(let k=0;k<3;k++)crystal[i*3+k]=cp[f+k]*(1-u)+cp[f+3+k]*u*(1-v)+cp[f+6+k]*u*v;}
 let p=[Math.round(a*8)/8*5-2.5,Math.round(b*8)/8*5-2.5,Math.round(c*8)/8*5-2.5];p[i%3]=d*5-2.5;grid.set(p,i*3);
 }return{seed,crystal,grid,pos};}
const data=particleData(N);
function makeGeometry(d){let g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(d.pos,3));g.setAttribute('aSeed',new T.BufferAttribute(d.seed,4));g.setAttribute('aCrystal',new T.BufferAttribute(d.crystal,3));g.setAttribute('aGrid',new T.BufferAttribute(d.grid,3));return g;}
const commonUniforms={uTime:{value:0},uBeat:{value:0},uPoint:{value:LOW?1.6:3.2}};
const particleMaterial=new T.ShaderMaterial({uniforms:commonUniforms,vertexShader:pointVertex,fragmentShader:pointFragment,transparent:true,depthWrite:false,blending:T.AdditiveBlending});
const points=new T.Points(makeGeometry(data),particleMaterial);points.frustumCulled=false;scene.add(points);
// Trails sample the same analytic field at earlier times; they never accumulate frame history.
const trailN=1800,steps=5,trailCount=trailN*steps*2;
const trailData={seed:new Float32Array(trailCount*4),crystal:new Float32Array(trailCount*3),grid:new Float32Array(trailCount*3),pos:new Float32Array(trailCount*3)},ages=new Float32Array(trailCount);
for(let i=0;i<trailN;i++)for(let j=0;j<steps;j++)for(let end=0;end<2;end++){let idx=(i*steps+j)*2+end,src=Math.floor(i*N/trailN);trailData.seed.set(data.seed.subarray(src*4,src*4+4),idx*4);trailData.crystal.set(data.crystal.subarray(src*3,src*3+3),idx*3);trailData.grid.set(data.grid.subarray(src*3,src*3+3),idx*3);ages[idx]=(j+end)/steps;}
const trailGeometry=makeGeometry(trailData);trailGeometry.setAttribute('aAge',new T.BufferAttribute(ages,1));
const trails=new T.LineSegments(trailGeometry,new T.ShaderMaterial({uniforms:commonUniforms,vertexShader:trailVertex,fragmentShader:trailFragment,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));trails.frustumCulled=false;scene.add(trails);
// Depth layer: a restrained star volume, spatially separate from the sculptural foreground.
let stars=new Float32Array(4800*3),starCol=new Float32Array(4800*3);
for(let i=0;i<4800;i++){let z=RAND()*2-1,a=RAND()*TAU,r=16+RAND()*17,q=Math.sqrt(1-z*z);stars.set([q*Math.cos(a)*r,z*r*.65,q*Math.sin(a)*r],i*3);let v=.25+RAND()*.55;starCol.set([v*.56,v*.71,v],i*3);}
const starGeometry=new T.BufferGeometry();starGeometry.setAttribute('position',new T.BufferAttribute(stars,3));starGeometry.setAttribute('color',new T.BufferAttribute(starCol,3));
const starField=new T.Points(starGeometry,new T.PointsMaterial({size:.032,vertexColors:true,transparent:true,opacity:.56,depthWrite:false,blending:T.AdditiveBlending}));scene.add(starField);
// Geometric crystallization is twenty actual triangle faces, with per-face explode axes.
const faceCenters=new Float32Array(cp.length);for(let i=0;i<cp.length;i+=9){const c=new T.Vector3();for(let j=0;j<3;j++)c.add(new T.Vector3(cp[i+j*3],cp[i+j*3+1],cp[i+j*3+2]));c.divideScalar(3);for(let j=0;j<3;j++)faceCenters.set([c.x,c.y,c.z],i+j*3);}
crystalGeo.setAttribute('aCenter',new T.BufferAttribute(faceCenters,3));
const crystalUniforms={uExpand:{value:0},uOpacity:{value:0},uColor:{value:new T.Color('#69e5ff')}};
const crystalVS=`attribute vec3 aCenter;uniform float uExpand;varying vec3 vNormal;varying vec3 vView;void main(){vec3 p=position+aCenter*uExpand;vec4 mv=modelViewMatrix*vec4(p,1.);vNormal=normalize(normalMatrix*normal);vView=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`;
const faceFS=`precision highp float;uniform vec3 uColor;uniform float uOpacity;varying vec3 vNormal;varying vec3 vView;void main(){float f=pow(1.-abs(dot(normalize(vNormal),normalize(vView))),2.);gl_FragColor=vec4(uColor,uOpacity*(.15+f*.85));}`;
const crystalGroup=new T.Group();const faces=new T.Mesh(crystalGeo,new T.ShaderMaterial({uniforms:crystalUniforms,vertexShader:crystalVS,fragmentShader:faceFS,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending}));crystalGroup.add(faces);
const wireUniforms={...crystalUniforms,uOpacity:{value:0}};const wire=new T.Mesh(crystalGeo,new T.ShaderMaterial({uniforms:wireUniforms,vertexShader:crystalVS,fragmentShader:faceFS,wireframe:true,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));crystalGroup.add(wire);scene.add(crystalGroup);
// Twenty-seven cubes form a lattice and unfold along their own assembly axes.
const cubeEdges=new T.EdgesGeometry(new T.BoxGeometry(.68,.68,.68)).attributes.position.array;
const cubePos=[],cubeCenters=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++)for(let j=0;j<cubeEdges.length;j+=3){cubePos.push(cubeEdges[j],cubeEdges[j+1],cubeEdges[j+2]);cubeCenters.push(x*1.45,y*1.45,z*1.45);}
const cg=new T.BufferGeometry();cg.setAttribute('position',new T.Float32BufferAttribute(cubePos,3));cg.setAttribute('aCenter',new T.Float32BufferAttribute(cubeCenters,3));
const cubeUniforms={t:{value:0},expand:{value:1},opacity:{value:0}};
const cubeMat=new T.ShaderMaterial({uniforms:cubeUniforms,vertexShader:`attribute vec3 aCenter;uniform float t,expand;void main(){float a=t*.23+length(aCenter)*.2;float c=cos(a),s=sin(a);vec3 p=position; p.xz=mat2(c,-s,s,c)*p.xz;gl_Position=projectionMatrix*modelViewMatrix*vec4(p+aCenter*expand,1.);}`,fragmentShader:`precision highp float;uniform float opacity;void main(){gl_FragColor=vec4(.26,.65,1.,opacity);}`,transparent:true,depthWrite:false,blending:T.AdditiveBlending});
const cubes=new T.LineSegments(cg,cubeMat);scene.add(cubes);
// Dual-scale glow follows the actual Lemo Holo compositing method, performed on GPU targets.
const rt=(w,h)=>new T.WebGLRenderTarget(w,h,{type:T.UnsignedByteType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false});
const full=rt(W,H);full.texture.type=T.HalfFloatType;full.depthBuffer=true;const half=rt(W/2,H/2),blurA=rt(W/2,H/2),fine=rt(W/2,H/2),quarter=rt(W/4,H/4),blurB=rt(W/4,H/4),wide=rt(W/4,H/4);
const screenScene=new T.Scene(),screenCamera=new T.OrthographicCamera(-1,1,1,-1,0,1),screenQuad=new T.Mesh(new T.PlaneGeometry(2,2),new T.MeshBasicMaterial());screenScene.add(screenQuad);
const down=new T.ShaderMaterial({vertexShader:quadVertex,fragmentShader:downFragment,uniforms:{tMap:{value:null},px:{value:new T.Vector2(1/W,1/H)},threshold:{value:.1}},depthTest:false,depthWrite:false});
const blur=new T.ShaderMaterial({vertexShader:quadVertex,fragmentShader:blurFragment,uniforms:{tMap:{value:null},dir:{value:new T.Vector2()}},depthTest:false,depthWrite:false});
const final=new T.ShaderMaterial({vertexShader:quadVertex,fragmentShader:finalFragment,uniforms:{tScene:{value:full.texture},tFine:{value:fine.texture},tWide:{value:wide.texture},res:{value:new T.Vector2(W,H)},time:{value:0},exposure:{value:1.60},flash:{value:0}},depthTest:false,depthWrite:false});
function pass(mat,target){screenQuad.material=mat;renderer.setRenderTarget(target);renderer.render(screenScene,screenCamera);}
function post(t){
 renderer.setRenderTarget(full);renderer.render(scene,camera);
 down.uniforms.tMap.value=full.texture;down.uniforms.px.value.set(1/W,1/H);down.uniforms.threshold.value=.09;pass(down,half);
 blur.uniforms.tMap.value=half.texture;blur.uniforms.dir.value.set(1/(W/2),0);pass(blur,blurA);blur.uniforms.tMap.value=blurA.texture;blur.uniforms.dir.value.set(0,1/(H/2));pass(blur,fine);
 down.uniforms.tMap.value=fine.texture;down.uniforms.px.value.set(2/W,2/H);down.uniforms.threshold.value=0;pass(down,quarter);
 blur.uniforms.tMap.value=quarter.texture;blur.uniforms.dir.value.set(2/(W/4),0);pass(blur,blurB);blur.uniforms.tMap.value=blurB.texture;blur.uniforms.dir.value.set(0,2/(H/4));pass(blur,wide);
 final.uniforms.time.value=t;let impact=0;for(let a of [7.5,15,18.75,22.5,26.25]){let d=t-a;if(d>=0&&d<.18)impact+=Math.exp(-d*28)*.13;}final.uniforms.flash.value=impact;pass(final,null);
}
const camKeys=[
 [0,[0,.7,11.8]],[2.5,[3,1.4,11.3]],[3.75,[6,3,11]],[7.5,[1,7,12.8]],[10.5,[-5,2.3,11.7]],
 [11.25,[-5.5,1.8,10.8]],[13.1,[-3,1,6.5]],[14.2,[.5,1.2,7.1]],[15,[5,1,11.8]],
 [18.5,[-2,1.3,11.5]],[19.4,[-6,3,17.5]],[22.5,[4,-2,13.7]],[26.25,[-2,2,12]],[30,[1.7,1.8,14]]
];
function interpCamera(t){let i=0;while(i<camKeys.length-2&&t>camKeys[i+1][0])i++;let [a,va]=camKeys[i],[b,vb]=camKeys[i+1],k=ss(seg(t,a,b));return va.map((v,j)=>lerp(v,vb[j],k));}
function envelope(t,a,b,fade=.7){return Math.min(ss(seg(t,a,a+fade)),1-ss(seg(t,b-fade,b)));}
const opening=document.getElementById('opening'),closing=document.getElementById('closing'),chapter=document.getElementById('chapter');
window.renderAt=t=>{
 t=Math.max(0,Math.min(DURATION-.0001,t));commonUniforms.uTime.value=t;commonUniforms.uBeat.value=Math.exp(-(t/BEAT%1)*7);
 const eye=interpCamera(t);camera.position.set(...eye);const targetX=t>25?lerp(0,.45,ss(seg(t,25,29))):Math.sin(t*.32)*.15;camera.lookAt(targetX,0,0);camera.updateMatrixWorld();
 starField.rotation.set(0,t*.006,.07);const cr=envelope(t,14.15,22.5,.8);let burst=ss(seg(t,18.75,19.55))*(1-ss(seg(t,21.0,22.5)));
 crystalUniforms.uOpacity.value=cr*.16;wireUniforms.uOpacity.value=cr*.78;crystalUniforms.uExpand.value=burst*1.7+.06*spring(t,15,5,17);crystalGroup.rotation.set(.28,t*.17,.08*Math.sin(t));
 crystalUniforms.uColor.value.setRGB(1.,lerp(.48,.20,burst),.035);
 cubeUniforms.t.value=t;cubeUniforms.opacity.value=envelope(t,7.25,11.7,.65)*.4;cubeUniforms.expand.value=1+.15*Math.sin(t*1.7)+.07*spring(t,7.5,4,18);cubes.rotation.set(.18,t*.13,0);
 opening.style.opacity=envelope(t,.12,3.35,.55);opening.style.transform=`translateY(${(1-ss(seg(t,.12,.9)))*22}px)`;
 closing.style.opacity=ss(seg(t,25.6,26.25));closing.style.transform=`translateY(${(1-ss(seg(t,25.6,26.25)))*36}px)`;
 let i=Math.min(7,Math.floor(t/SECTION));chapter.textContent=['凝聚','共振','秩序','流动','结晶','释放','生长','无界'][i];chapter.style.opacity=t<25.4?.75:0;
 post(t);
};
window.__sceneCues={duration:DURATION,fps:30,bpm:BPM,beat:BEAT,stages:CUES,particles:N,trails:trailN,ambient:4800,signature:13.1,geometryFaces:20};
window.__sceneReady=(async()=>{
 await document.fonts.ready;await renderer.compileAsync(scene,camera);window.renderAt(0);
 const clock={t:0},tl=gsap.timeline({paused:true});tl.fromTo(clock,{t:0},{t:DURATION,duration:DURATION,ease:'none',onUpdate:()=>window.renderAt(clock.t)},0);window.__timelines.main=tl;return true;
})();
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};window.__hf.buildReady.phaseField=window.__sceneReady;

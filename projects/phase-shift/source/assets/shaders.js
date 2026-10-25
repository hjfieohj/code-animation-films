// Original analytic particles. Time-only, fixed seed, no feedback buffer or simulation history.
export const fieldMath=`
const float PI=3.14159265359;
const float TAU=6.28318530718;
uniform float uTime;
uniform float uBeat;
uniform float uPoint;
attribute vec4 aSeed;
attribute vec3 aCrystal;
attribute vec3 aGrid;
varying vec3 vColor;
varying float vAlpha;
varying float vHot;
mat3 rx(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
mat3 ry(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
mat3 rz(float a){float c=cos(a),s=sin(a);return mat3(c,s,0.,-s,c,0.,0.,0.,1.);}
float smooth5(float x){x=clamp(x,0.,1.);return x*x*x*(x*(x*6.-15.)+10.);}
float hit(float t){return exp(-fract(max(t,0.)/.46875)*7.);}
vec3 ring(vec4 s,float t){
 float u=s.x*TAU+t*.23, v=s.y*TAU+t*.16;
 float r=3.05+.16*sin(u*6.-t*2.1);
 vec3 p=vec3((r+.48*cos(v))*cos(u),.48*sin(v),(r+.48*cos(v))*sin(u));
 p=rz(.30)*rx(.30)*p;
 return p;
}
vec3 orbits(vec4 s,float t){
 float band=floor(s.z*3.);float u=s.x*TAU+t*(.28+band*.09),v=s.y*TAU;
 float r=3.12+.18*cos(v),yy=.16*sin(v);
 vec3 p=vec3(r*cos(u),yy,r*sin(u));
 if(band<1.)p=rx(.96)*p;else if(band<2.)p=rz(1.04)*p;else p=ry(.7)*rx(-.56)*p;
 return p*(1.+.025*sin(t*2.5+s.x*TAU));
}
vec3 knot(vec4 s,float t){
 float u=s.x*TAU+t*.13,v=s.y*TAU+t*.28;
 float rr=2.+.68*cos(3.*u);
 vec3 c=vec3(rr*cos(2.*u),rr*sin(2.*u),.68*sin(3.*u));
 vec3 tangent=normalize(vec3(-2.*rr*sin(2.*u)-2.04*sin(3.*u)*cos(2.*u),2.*rr*cos(2.*u)-2.04*sin(3.*u)*sin(2.*u),2.04*cos(3.*u)));
 vec3 n=normalize(vec3(c.x,c.y,0.)),b=normalize(cross(tangent,n));n=normalize(cross(b,tangent));
 return rx(.72)*ry(-.3)*(c+.34*(n*cos(v)+b*sin(v)));
}
vec3 sphere(vec4 s,float t){
 float z=1.-2.*s.x, r=sqrt(max(.001,1.-z*z));
 float a=s.y*TAU+t*.16;
 float radius=2.9+.34*sin(a*6.+z*9.-t*1.8);
 return vec3(r*cos(a),z,r*sin(a))*radius;
}
vec3 shapeAt(float id,vec4 s,float t){
 vec3 p;
 if(id<.5){
  float gather=smooth5(t/2.1),uu=s.x*TAU+t*.2;
  vec3 diffuse=vec3(cos(uu)*(4.+s.z*5.),(s.y-.5)*9.,sin(uu)*(4.+s.z*5.));
  p=mix(diffuse,ring(s,t),gather);
 }else if(id<1.5)p=orbits(s,t);
 else if(id<2.5){p=aGrid;p+=normalize(aGrid+.001)*(.045*sin(t*2.+length(aGrid)*3.));p=ry(t*.13)*rz(.10*sin(t*.6))*p;}
 else if(id<3.5)p=knot(s,t);
 else if(id<4.5){p=ry(t*.17)*rx(.28)*aCrystal*(1.+.018*hit(t));}
 else if(id<5.5){
  float age=max(0.,t-18.75);float rad=3.1+3.4*sin(clamp(age/3.75,0.,1.)*PI);
  float z=1.-2.*s.x,a=s.y*TAU+t*.10,r=sqrt(max(.001,1.-z*z));
  p=vec3(r*cos(a),z,r*sin(a))*rad*(.35+s.z*.9);
  p+=vec3(sin(a*3.+t),cos(a*2.-t),sin(z*4.+t))*.5;
 }else if(id<6.5)p=sphere(s,t);
 else{p=sphere(s,t);p=rx(.27)*ry(t*.10)*p;p.y*=.88;}
 return p;
}
vec3 field(float time,vec4 s){
 float t=max(0.,time),i=min(7.,floor(t/3.75));
 float local=t-i*3.75;
 float m=smooth5((local-2.25)/1.5);
 // Each particle staggers slightly around the same musical seam.
 m=smooth5(clamp(m+(s.w-.5)*.14*sin(m*PI),0.,1.));
 vec3 a=shapeAt(i,s,t),b=shapeAt(min(7.,i+1.),s,t);
 vec3 p=mix(a,b,m);
 float arc=sin(m*PI)*(.2+s.z*.5);
 p+=vec3(sin(s.x*TAU+t*.4),cos(s.y*TAU+t*.3),sin(s.z*TAU-t*.3))*arc;
 return p;
}
vec3 spectrum(float t,float s){
 vec3 ice=vec3(.025,.48,1.),lav=vec3(.48,.035,1.),copper=vec3(1.,.28,.018);
 float purple=.20+.62*(.5+.5*sin(t*.48+s*4.));
 vec3 col=mix(ice,lav,purple);
 float warm=smoothstep(14.7,15.2,t)*(1.-smoothstep(22.15,22.65,t));
 col=mix(col,copper,warm);
 if(s>.93)col=mix(copper,vec3(1.,.67,.20),.5);
 return mix(col,vec3(.88,.97,1.),.025);
}
`;
export const pointVertex=fieldMath+`
void main(){
 vec3 p=field(uTime,aSeed);
 vec4 mv=modelViewMatrix*vec4(p,1.);
 gl_Position=projectionMatrix*mv;
 float depth=max(1.,-mv.z);
 gl_PointSize=clamp(uPoint*(.68+aSeed.z*1.1)*(10./depth),1.0,6.0);
 vColor=spectrum(uTime,aSeed.w);
 float shine=.62+.38*sin(aSeed.x*41.+uTime*1.5);
 vAlpha=clamp(1.35-depth*.040,.20,1.)*shine;
 vHot=step(.975,aSeed.w);
}
`;
export const pointFragment=`
precision highp float;varying vec3 vColor;varying float vAlpha;varying float vHot;
void main(){vec2 q=gl_PointCoord-.5;float r=length(q)*2.;if(r>1.)discard;
 float core=exp(-r*r*16.),halo=exp(-r*r*3.8)*.27;
 vec3 c=mix(vColor,vec3(.92,.97,1.),core*.14+vHot*.08);
 gl_FragColor=vec4(c*(.70+vHot*.45), (core+halo)*vAlpha);
}`;
export const trailVertex=fieldMath+`
attribute float aAge; varying float vTrail;
void main(){float dt=aAge*(.10+.16*aSeed.z);vec3 p=field(max(0.,uTime-dt),aSeed);vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;vColor=spectrum(uTime,aSeed.w);vTrail=(1.-aAge)*.32;vAlpha=clamp(1.35+mv.z*.04,.20,1.);vHot=0.;}
`;
export const trailFragment=`precision highp float;varying vec3 vColor;varying float vTrail;varying float vAlpha;void main(){gl_FragColor=vec4(vColor,vTrail*vAlpha);}`;
export const quadVertex=`varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`;
export const downFragment=`precision highp float;uniform sampler2D tMap;uniform vec2 px;uniform float threshold;varying vec2 vUv;void main(){vec3 c=texture2D(tMap,vUv).rgb*.4;c+=texture2D(tMap,vUv+px).rgb*.15;c+=texture2D(tMap,vUv-px).rgb*.15;c+=texture2D(tMap,vUv+vec2(px.x,-px.y)).rgb*.15;c+=texture2D(tMap,vUv+vec2(-px.x,px.y)).rgb*.15;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(threshold,threshold+.35,l),1.);}`;
export const blurFragment=`precision highp float;uniform sampler2D tMap;uniform vec2 dir;varying vec2 vUv;void main(){vec3 c=texture2D(tMap,vUv).rgb*.227027;c+=(texture2D(tMap,vUv+dir*1.384615).rgb+texture2D(tMap,vUv-dir*1.384615).rgb)*.316216;c+=(texture2D(tMap,vUv+dir*3.230769).rgb+texture2D(tMap,vUv-dir*3.230769).rgb)*.07027;gl_FragColor=vec4(c,1.);}`;
// Two low-res glow scales adapted from Lemo/hologram-hud/holo.js composite (0.85 and 0.70).
export const finalFragment=`precision highp float;uniform sampler2D tScene,tFine,tWide;uniform vec2 res;uniform float time,exposure,flash;varying vec2 vUv;
void main(){vec2 q=vUv-.5;float v=1.-.35*dot(q,q);vec3 c=texture2D(tScene,vUv).rgb;
 c+=texture2D(tFine,vUv).rgb*.85+texture2D(tWide,vUv).rgb*.70;
 vec3 aura=mix(vec3(.01,.028,.055),vec3(.025,.012,.045),.5+.5*sin(time*.27));c+=aura*.045*exp(-dot(q*vec2(1.3,1.),q*vec2(1.3,1.))*5.0);
 c*=exposure*v;c=1.-exp(-c);c=pow(c,vec3(1./2.2));c+=vec3(.38,.55,.65)*flash;
 gl_FragColor=vec4(c,1.);}`;

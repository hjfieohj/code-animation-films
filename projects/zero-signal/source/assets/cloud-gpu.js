/* Deterministic WebGL point layer. Same camera, scan and fog as the adapted Canvas scene. */
window.CloudGPU=function(xs,ys,zs,kinds,W,H){
 const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
 const gl=canvas.getContext('webgl2',{alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});
 if(!gl)throw new Error('WebGL2 is required for the point cloud');
 const vert=`#version 300 es
 precision highp float;
 in vec4 point;uniform vec3 camera,angles;uniform float time,scan,scale;out vec4 color;
 void main(){
  vec3 d=point.xyz-camera;float cy=cos(angles.x),sy=sin(angles.x),cp=cos(angles.y),sp=sin(angles.y),cr=cos(angles.z),sr=sin(angles.z);
  float rx=d.x*cy-d.z*sy,rz=d.x*sy+d.z*cy;
  float ry=d.y*cp-rz*sp;rz=d.y*sp+rz*cp;
  float ux=rx*cr-ry*sr,uy=rx*sr+ry*cr;
  float dist=length(d),rev=clamp((scan-dist)/30.,0.,1.),waveArg=(dist-scan)/10.,wave=exp(-waveArg*waveArg),fog=exp(-rz/240.);
  float a;vec3 col;
  if(point.w>.5&&point.w<1.5){float k=mod(floor(point.z),3.);col=k<.5?vec3(255,46,136):k<1.5?vec3(255,190,60):vec3(120,255,240);a=.55*(.7+.3*sin(time*8.+point.z));}
  else if(point.w>1.5){col=vec3(80,140,255);a=.35*fog;}
  else{col=rz/260.<.45?vec3(95,246,255):vec3(190,120,255);a=(.28+1.2*fog)*(.65+.35*(mod(point.y,3.2)<.4?1.:.5));}
  a=clamp(a*rev+wave*.9,0.,1.);if(wave>.3)col=vec3(230,255,255);
  float sz=2.15*scale*(rz<40.?2.:rz<90.?1.4:1.);
  vec2 screen=vec2(960.+ux/rz*1050.,540.-uy/rz*1050.);
  screen+=vec2(sz*.5/scale);
  gl_Position=vec4(screen.x/960.-1.,1.-screen.y/540.,0.,1.);gl_PointSize=sz;
  color=vec4(col/255.*a,a);
  if(rz<2.||rz>520.||rev<=0.){gl_Position=vec4(3.,3.,3.,1.);color=vec4(0.);}
 }`;
 const frag=`#version 300 es
 precision highp float;in vec4 color;out vec4 outColor;void main(){outColor=color;}`;
 function shader(type,src){const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(s));return s;}
 const prog=gl.createProgram();gl.attachShader(prog,shader(gl.VERTEX_SHADER,vert));gl.attachShader(prog,shader(gl.FRAGMENT_SHADER,frag));gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(prog));gl.useProgram(prog);
 const data=new Float32Array(xs.length*4);for(let i=0;i<xs.length;i++){data[i*4]=xs[i];data[i*4+1]=ys[i];data[i*4+2]=zs[i];data[i*4+3]=kinds[i];}
 const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);const loc=gl.getAttribLocation(prog,'point');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,4,gl.FLOAT,false,0,0);
 const u={};for(const n of ['camera','angles','time','scan','scale'])u[n]=gl.getUniformLocation(prog,n);
 return{draw(t,cam,scan){gl.viewport(0,0,W,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.useProgram(prog);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.uniform3f(u.camera,cam.x,cam.y,cam.z);gl.uniform3f(u.angles,cam.yaw,cam.pitch,cam.roll);gl.uniform1f(u.time,t);gl.uniform1f(u.scan,scan);gl.uniform1f(u.scale,W/1920);gl.drawArrays(gl.POINTS,0,xs.length);return canvas;}};
};

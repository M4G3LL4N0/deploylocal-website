/* Grain & Level Flooring — original WebGL conceptual room visualizer. Procedural geometry only (not a scan/engineered plan). */
(() => {
 const canvas=document.getElementById('floor3d'), status=document.getElementById('viz-status'); if(!canvas) return;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static Blender render fallback shown.'; canvas.style.display='none'; const fb=document.getElementById('viz-fallback'); if(fb) fb.style.display='block'; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; uniform mat4 uModel; varying vec3 vN; varying vec3 vC; varying vec3 vP;
  void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying vec3 vP; uniform vec3 uLight; uniform vec3 uEye; uniform float uAmb;
  void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V); float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),20.0);
   vec3 col=vC*(uAmb+ (1.0-uAmb)*d)+vec3(1.0)*s*0.12+pow(1.0-max(dot(N,V),0.0),3.0)*vec3(0.08); gl_FragColor=vec4(col,1.0); }`;
 const mk=(t,src)=>{ const sh=gl.createShader(t); gl.shaderSource(sh,src); gl.compileShader(sh); if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')};
 const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye'),amb:gl.getUniformLocation(prog,'uAmb')};
 const buf=gl.createBuffer(); let count=0;
 function addBox(arr,cx,cy,cz,sx,sy,sz,color,yaw){ const x=sx/2,y=sy/2,z=sz/2; const c=Math.cos(yaw||0),s=Math.sin(yaw||0); const loc=[[-x,-y,-z],[x,-y,-z],[x,y,-z],[-x,y,-z],[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z]]; const p=loc.map(([lx,ly,lz])=>[cx+lx*c+lz*s, cy+ly, cz-lx*s+lz*c]);
  const faces=[[0,3,2,1],[5,6,7,4],[4,7,3,0],[1,2,6,5],[3,7,6,2],[4,0,1,5]];
  for(const face of faces){ const pts=[p[face[0]],p[face[1]],p[face[2]],p[face[0]],p[face[2]],p[face[3]]]; for(const v of pts) arr.push(v[0],v[1],v[2],color[0],color[1],color[2]); } }
 function hex(h){ h=(h||'#b98a5a').replace('#',''); return [parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255]; }
 function shade(c,f){ return [Math.min(1,c[0]*f),Math.min(1,c[1]*f),Math.min(1,c[2]*f)]; }
 function build(){
  const v=document.querySelector('#viz-room')?.value||'living'; const mat=document.querySelector('#viz-material')?.value||'oak'; const base=hex(document.querySelector('#viz-color')?.value||'#b98a5a'); const pw=Math.max(0.08,Number(document.querySelector('#viz-pw')?.value||0.22)); const pl=Math.max(0.3,Number(document.querySelector('#viz-pl')?.value||1.6)); const pat=document.querySelector('#viz-pattern')?.value||'staggered'; const dir=document.querySelector('#viz-dir')?.value||'x'; const wall=hex(document.querySelector('#viz-wall')?.value||'#f0ece4'); const furn=document.querySelector('#viz-furn')?.checked!==false; const light=document.querySelector('#viz-light')?.value||'day';
  const arr=[]; const W=10,D=8; const floorCols=[shade(base,1),shade(base,0.92),shade(base,1.06),shade(base,0.86)];
  // floor base thin slab
  addBox(arr,0,-0.04,0,W+0.4,0.06,D+0.4,shade(base,0.55));
  // planks / tiles
  if(pat==='tile'){ const t=Math.max(0.35,pl>0.9?0.9:0.6); let n=0; for(let x=-W/2;x<W/2;x+=t){ for(let z=-D/2;z<D/2;z+=t){ const c=floorCols[(n++)%4]; addBox(arr,x+ (Math.min(t,W/2-x))/2,0.015,z+(Math.min(t,D/2-z))/2,Math.min(t,W/2-x)-0.025,0.02,Math.min(t,D/2-z)-0.025,c,0); } } }
  else if(pat==='herringbone'){ const l=Math.max(0.5,pl>1.1?1.1:0.8), w=Math.max(0.1,pw>0.26?0.26:pw); let n=0; for(let z=-D/2;z<D/2;z+=w*1.05){ for(let x=-W/2;x<W/2;x+=l*0.74){ const yaw=((Math.floor((x+W/2)/(l*0.74))+n)%2?1:-1)*0.785; addBox(arr,Math.max(-W/2+l/2,Math.min(W/2-l/2,x+l/2)),0.018,z+l/2,w*0.95,0.02,l*0.95,floorCols[n%4],yaw); n++; } } }
  else if(pat==='chevron'){ const w=Math.max(0.1,pw>0.3?0.3:pw), l=Math.max(0.5,pl>1.2?1.2:0.9); let n=0; for(let z=-D/2;z<D/2;z+=w){ for(let x=-W/2;x<W/2;x+=w*2){ for(let k=0;k<2;k++){ addBox(arr,Math.min(W/2-0.2,Math.max(-W/2+0.2,x+k*w+w/2)),0.018+0.012*(k?1:0),z+w/2,w*0.96,0.02,w*1.5,floorCols[(n+k)%4],(k?0.785:-0.785)); } } n++; } }
  else { const rows=Math.floor(D/Math.max(0.12,pw)); const pwC=Math.max(0.09,Math.min(0.4,pw)); const plC=Math.max(0.4,Math.min(2.4,pl)); let n=0; for(let r=0;r<rows;r++){ const z=-D/2+r*pwC+pwC/2; const off=(pat==='staggered'&&r%2)?plC*0.5:0; for(let x=-W/2-off;x<W/2;x+=plC){ let x0=Math.max(-W/2,x), x1=Math.min(W/2,x+plC); if(x1-x0<0.05) { n++; continue; } const c=floorCols[n%4]; if(dir==='x') addBox(arr,(x0+x1)/2,0.015,z,x1-x0-0.012,0.02,pwC-0.012,c,0); else addBox(arr,z,0.015,(x0+x1)/2,pwC-0.012,0.02,x1-x0-0.012,c,0); n++; } } }
  // walls/back
  addBox(arr,0,1.5,-D/2-0.09,W+0.4,3,0.12,wall); addBox(arr,-W/2-0.09,1.5,0,0.12,3,D+0.3,shade(wall,0.92)); addBox(arr,W/2+0.09,1.5,0,0.12,3,D+0.3,shade(wall,0.95));
  // furniture presets
  if(furn){
   const wood=[0.31,0.23,0.16], sofa=[0.83,0.8,0.73], metal=[0.25,0.25,0.25], fabric=[0.55,0.59,0.52];
   if(v==='living'){ addBox(arr,0,0.33,-2.4,3.0,0.72,1.0,sofa); addBox(arr,0,0.75,-2.86,3.0,0.62,0.2,sofa); addBox(arr,-1.55,0.55,-2.38,0.2,0.5,1.05,sofa); addBox(arr,1.55,0.55,-2.38,0.2,0.5,1.05,sofa); addBox(arr,0,0.32,0.3,1.5,0.08,0.72,wood); addBox(arr,0,0.16,0.3,0.08,0.32,0.08,metal); addBox(arr,0,0.02,0.3,3.4,0.025,2.0,fabric); addBox(arr,-3.4,0.35,2.3,0.6,0.7,0.6,[0.55,0.45,0.36]); }
   else if(v==='bedroom'){ addBox(arr,0.3,0.26,1.2,2.4,0.36,2.7,wood); addBox(arr,0.3,0.55,1.2,2.25,0.3,2.55,sofa); addBox(arr,0.3,0.7,0.55,2.25,0.12,1.5,fabric); addBox(arr,-0.4,0.76,2.1,0.7,0.14,0.42,sofa); addBox(arr,1.0,0.76,2.1,0.7,0.14,0.42,sofa); addBox(arr,-1.8,0.28,2.2,0.55,0.55,0.5,wood); addBox(arr,-1.8,0.62,2.2,0.24,0.06,0.24,metal); addBox(arr,-1.8,0.85,2.2,0.34,0.3,0.34,sofa); }
   else if(v==='kitchen'){ addBox(arr,0,0.45,-0.6,4.0,0.9,1.1,metal); addBox(arr,0,0.94,-0.6,4.15,0.08,1.2,[0.86,0.85,0.82]); addBox(arr,0,0.45,-3.2,5.0,0.9,0.6,metal); addBox(arr,0,0.94,-3.2,5.1,0.07,0.66,[0.86,0.85,0.82]); addBox(arr,-1.6,1.9,-3.35,1.0,0.6,0.35,shade(wall,0.85)); addBox(arr,0.4,1.9,-3.35,1.0,0.6,0.35,shade(wall,0.85)); addBox(arr,-1.0,-0.1+0.12,0.3,0.34,0.24,0.34,wood); addBox(arr,0.9,-0.1+0.12,0.3,0.34,0.24,0.34,wood); }
   else if(v==='office'){ for(const x of [-2.8,0,2.8]){ addBox(arr,x,0.74,-2.5,2.0,0.06,0.8,sofa); addBox(arr,x-0.85,0.37,-2.5,0.06,0.74,0.7,metal); addBox(arr,x+0.85,0.37,-2.5,0.06,0.74,0.7,metal); addBox(arr,x,1.05,-2.85,0.62,0.4,0.05,metal); addBox(arr,x,0.45,-1.6,0.55,0.1,0.55,fabric); addBox(arr,x,0.24,-1.6,0.1,0.42,0.1,metal); } }
   else if(v==='retail'){ for(const x of [-2.7,0,2.7]){ addBox(arr,x,0.35,-3.0,1.5,0.7,0.65,metal); addBox(arr,x,0.72,-3.0,1.6,0.06,0.75,[0.8,0.76,0.68]); addBox(arr,x-0.3,0.95,-3.0,0.22,0.42,0.22,[0.72,0.42,0.3]); addBox(arr,x+0.32,0.87,-3.0,0.3,0.26,0.26,sofa); } addBox(arr,0,0.5,1.9,3.2,1.0,0.7,wood); addBox(arr,0,1.03,1.9,3.3,0.06,0.8,sofa); for(const x of [-3,3]){ addBox(arr,x,2.4,0.2,0.36,0.24,0.36,[0.9,0.72,0.42]); } }
   else { for(const x of [-2.4,0,2.4]){ addBox(arr,x,0.42,-1.2,0.12,0.84,0.12,metal); addBox(arr,x,0.84,-1.2,1.15,0.06,1.15,[0.34,0.34,0.33]); addBox(arr,x,0.4,-3.0,1.7,0.72,0.62,fabric); addBox(arr,x-0.2,0.96,-1.2,0.16,0.2,0.16,[0.72,0.55,0.28]); addBox(arr,x+0.2,0.96,-1.2,0.16,0.2,0.16,[0.72,0.55,0.28]); } }
  }
  return new Float32Array(arr);
 }
 function upload(){ const d=build(); count=d.length/9; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW); }
 function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
 function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
 function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z); const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; }
 const cam={yaw:-0.5,pitch:0.42,dist:16.5};
 function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)),h=Math.max(220,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;} gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
 function draw(){ const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK); const night=document.querySelector('#viz-light')?.value==='evening'; gl.clearColor(night?0.04:0.12,night?0.05:0.14,night?0.08:0.17,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const eye=[Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, 2.2+Math.sin(cam.pitch)*cam.dist, Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const ctr=[0,0.45,0]; const vp=mul(persp(0.78,asp,0.1,80),look(eye,ctr));
  gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniformMatrix4fv(U.model,false,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1])); gl.uniform3fv(U.light,new Float32Array(night?[3,5,4]:[4,9,7])); gl.uniform3fv(U.eye,new Float32Array(eye)); gl.uniform1f(U.amb,night?0.55:0.42);
  gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,36,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,36,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,36,24); gl.enableVertexAttribArray(A.col); gl.drawArrays(gl.TRIANGLES,0,count); }
 const IDS=['viz-room','viz-material','viz-color','viz-pw','viz-pl','viz-pattern','viz-dir','viz-wall','viz-furn','viz-light'];
 function rebuild(){ upload(); draw(); if(status) status.textContent='Original WebGL conceptual room loaded — '+count+' geometry vertices. '+((document.querySelector('#viz-pattern')?.value)||'staggered')+' · '+((document.querySelector('#viz-room')?.value)||'living')+' room · '+((document.querySelector('#viz-light')?.value)||'day')+'. Drag to orbit, scroll/pinch to zoom, arrow keys adjust view. Procedural concept only — not a scan of your home.'; }
 function view(v){ if(v==='front'){cam.yaw=0;cam.pitch=0.18;cam.dist=15;} if(v==='side'){cam.yaw=1.1;cam.pitch=0.25;cam.dist=16;} if(v==='top'){cam.yaw=0;cam.pitch=1.18;cam.dist=18;} draw(); }
 IDS.forEach(id=>{ const el=document.getElementById(id); if(el){ el.addEventListener('input',rebuild); el.addEventListener('change',rebuild); } });
 const vw=document.getElementById('viz-view'); if(vw) vw.addEventListener('change',()=>view(vw.value));
 const rs=document.getElementById('viz-reset'); if(rs) rs.addEventListener('click',()=>{ const d={'viz-room':'living','viz-material':'oak','viz-color':'#b98a5a','viz-pw':'0.22','viz-pl':'1.6','viz-pattern':'staggered','viz-dir':'x','viz-wall':'#f0ece4','viz-light':'day'}; Object.keys(d).forEach(k=>{ const el=document.getElementById(k); if(el) el.value=d[k]; }); const f=document.getElementById('viz-furn'); if(f) f.checked=true; const vv=document.getElementById('viz-view'); if(vv) vv.value='threeq'; view('threeq'); rebuild(); });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0;
 canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*0.009; cam.pitch=Math.max(0.02,Math.min(1.35,cam.pitch+(e.clientY-ly)*0.008)); lx=e.clientX; ly=e.clientY; draw(); });
 const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(7,Math.min(30,cam.dist+e.deltaY*0.02)); draw(); },{passive:false});
 canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') cam.yaw-=0.1; else if(e.key==='ArrowRight') cam.yaw+=0.1; else if(e.key==='ArrowUp') cam.pitch=Math.max(0.02,cam.pitch-0.08); else if(e.key==='ArrowDown') cam.pitch=Math.min(1.35,cam.pitch+0.08); else if(e.key==='+'||e.key==='=') cam.dist=Math.max(7,cam.dist-0.8); else if(e.key==='-') cam.dist=Math.min(30,cam.dist+0.8); else return; e.preventDefault(); draw(); });
 window.addEventListener('resize',()=>draw(),{passive:true});
 upload(); view('threeq'); rebuild();
 window.__FLOOR3D={get count(){return count;}};
})();

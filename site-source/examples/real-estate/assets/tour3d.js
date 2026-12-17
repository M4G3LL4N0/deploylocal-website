/* Aurelvale Estates — original conceptual WebGL residence tour (Sombra Ridge House study). Procedural geometry only; not a scan or measured survey. */
(() => {
 const canvas=document.getElementById('tour3d'), status=document.getElementById('tour-status'); if(!canvas) return;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static Blender render fallback shown.'; canvas.style.display='none'; const fb=document.getElementById('tour-fallback'); if(fb) fb.style.display='block'; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; uniform mat4 uModel; varying vec3 vN; varying vec3 vC; varying vec3 vP;
  void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying vec3 vP; uniform vec3 uLight; uniform vec3 uEye; uniform float uAmb;
  void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V); float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),24.0);
   vec3 col=vC*(uAmb+(1.0-uAmb)*d)+vec3(1.0)*s*0.12; gl_FragColor=vec4(col,1.0); }`;
 const mk=(t,src)=>{ const sh=gl.createShader(t); gl.shaderSource(sh,src); gl.compileShader(sh); if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')};
 const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye'),amb:gl.getUniformLocation(prog,'uAmb')};
 const buf=gl.createBuffer(); let count=0;
 function box(arr,cx,cy,cz,sx,sy,sz,c){ const x=sx/2,y=sy/2,z=sz/2; const p=[[cx-x,cy-y,cz-z],[cx+x,cy-y,cz-z],[cx+x,cy+y,cz-z],[cx-x,cy+y,cz-z],[cx-x,cy-y,cz+z],[cx+x,cy-y,cz+z],[cx+x,cy+y,cz+z],[cx-x,cy+y,cz+z]]; const faces=[[0,3,2,1],[5,6,7,4],[4,7,3,0],[1,2,6,5],[3,7,6,2],[4,0,1,5]]; for(const f of faces){ const pts=[p[f[0]],p[f[1]],p[f[2]],p[f[0]],p[f[2]],p[f[3]]]; for(const v of pts) arr.push(v[0],v[1],v[2],c[0],c[1],c[2]); } }
 const C={ground:[0.7,0.62,0.5],floor:[0.78,0.67,0.52],wall:[0.9,0.86,0.79],feature:[0.55,0.44,0.33],roof:[0.36,0.32,0.28],glass:[0.42,0.6,0.72],sofa:[0.78,0.72,0.62],wood:[0.4,0.3,0.2],dark:[0.16,0.15,0.14],bed:[0.9,0.87,0.82],duvet:[0.74,0.63,0.52],water:[0.35,0.66,0.72],stone:[0.62,0.6,0.56],cactus:[0.32,0.42,0.3]};
 function build(){ const view=document.querySelector('#tour-view')?.value||'exterior'; const roof=document.querySelector('#tour-roof')?.checked!==false; const section=document.querySelector('#tour-section')?.checked||false; const furn=document.querySelector('#tour-furn')?.checked!==false; const night=document.querySelector('#tour-light')?.value==='evening';
  const arr=[]; box(arr,0,-0.08,0,24,0.16,18,C.ground); box(arr,0,0.06,0,13,0.12,8.6,C.floor);
  // walls: back (-z), left, right; front wall only if not section (or low base)
  box(arr,0,1.6,-4.36,13,3.2,0.18,C.wall); box(arr,-6.56,1.6,0,0.18,3.2,8.6,C.wall); box(arr,6.56,1.6,0,0.18,3.2,8.6,C.wall);
  if(!section){ box(arr,0,1.6,4.36,13,3.2,0.18,C.wall); }
  // interior partitions (partial)
  box(arr,-1.8,1.4,0.4,0.12,2.8,3.4,C.feature); box(arr,2.1,1.4,-0.8,0.12,2.8,4.0,C.feature);
  // roof toggle (hidden in section/dollhouse)
  if(roof && !section){ box(arr,0,3.28,0,14,0.22,9.6,C.roof); box(arr,0,3.45,4.9,7.0,0.12,1.8,C.wall); box(arr,8.2,0.03,4.9,6.2,0.1,3.2,C.water); box(arr,8.2,-0.06,4.9,7.2,0.08,4.2,C.wood); }
  // big glazing/branding facade elements
  for(const x of [-4.2,-2.1,0,2.1,4.2]) box(arr,x,1.5,4.4,1.7,2.2,0.06,C.glass);
  if(furn){
   // living (-x side)
   box(arr,-4.2,0.42,1.8,3.0,0.72,1.0,C.sofa); box(arr,-4.2,0.78,2.3,3.0,0.56,0.22,C.sofa); box(arr,-4.2,0.04,1.4,3.8,0.04,2.4,C.feature); box(arr,-4.2,0.32,1.2,1.4,0.08,0.7,C.wood); box(arr,-5.8,0.45,0.2,0.35,0.9,0.35,C.cactus);
   // kitchen (+x, center)
   box(arr,3.4,0.48,-2.6,3.6,0.96,1.0,C.wood); box(arr,3.4,0.99,-2.6,3.8,0.07,1.15,C.stone); box(arr,3.4,1.55,-4.1,3.4,1.1,0.45,C.feature); box(arr,2.4,1.05,-2.6,0.4,0.25,0.4,C.dark);
   // bedroom (-x back)
   box(arr,-4.2,0.3,-2.9,2.8,0.45,2.6,C.wood); box(arr,-4.2,0.6,-2.9,2.6,0.3,2.4,C.bed); box(arr,-4.2,0.78,-2.3,2.6,0.14,1.6,C.duvet); box(arr,-4.9,0.84,-3.7,0.8,0.16,0.36,C.bed); box(arr,-3.5,0.84,-3.7,0.8,0.16,0.36,C.bed);
   // courtyard/terrace dining (+z center)
   box(arr,0,0.35,2.6,2.0,0.7,1.0,C.stone); box(arr,0,0.72,2.6,2.2,0.06,1.2,C.wood); for(const x of [-2.6,2.6]) box(arr,x,0.35,2.6,0.5,0.7,0.5,C.wood);
  }
  box(arr,-8,0.55,2.2,0.7,1.1,0.7,C.cactus); box(arr,-8,1.4,2.2,0.35,0.8,0.35,C.cactus); box(arr,9,0.5,-2,0.6,1.0,0.6,C.cactus);
  return {data:new Float32Array(arr),night}; }
 function upload(){ const b=build(); count=b.data.length/9; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,b.data,gl.DYNAMIC_DRAW); return b.night; }
 function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
 function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
 function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z); const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; }
 const cam={yaw:-0.62,pitch:0.32,dist:26,tx:0,ty:1.4,tz:0}; let night=false;
 function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)),h=Math.max(220,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;} gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
 function draw(){ const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK); gl.clearColor(night?0.05:0.55,night?0.06:0.65,night?0.1:0.78,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const eye=[cam.tx+Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, cam.ty+Math.sin(cam.pitch)*cam.dist+1.2, cam.tz+Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const ctr=[cam.tx,cam.ty,cam.tz]; const vp=mul(persp(0.78,asp,0.1,120),look(eye,ctr));
  gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniformMatrix4fv(U.model,false,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1])); gl.uniform3fv(U.light,new Float32Array(night?[5,7,5]:[10,14,10])); gl.uniform3fv(U.eye,new Float32Array(eye)); gl.uniform1f(U.amb,night?0.55:0.46);
  gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,36,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,36,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,36,24); gl.enableVertexAttribArray(A.col); gl.drawArrays(gl.TRIANGLES,0,count); }
 function setView(v){ const map={exterior:{tx:0,ty:1.5,tz:0,yaw:-0.62,pitch:0.3,dist:26},living:{tx:-4.2,ty:1.2,tz:0.6,yaw:-0.5,pitch:0.16,dist:10},kitchen:{tx:3.2,ty:1.2,tz:-1.6,yaw:0.65,pitch:0.18,dist:9},bedroom:{tx:-4.0,ty:1.1,tz:-2.2,yaw:-0.7,pitch:0.2,dist:8.5},courtyard:{tx:1.5,ty:1.0,tz:2.6,yaw:0.4,pitch:0.3,dist:11},top:{tx:0,ty:1.2,tz:0,yaw:0,pitch:1.15,dist:27},intro:{tx:0,ty:1.5,tz:0,yaw:-1.0,pitch:0.35,dist:24}}; const p=map[v]||map.exterior; cam.tx=p.tx;cam.ty=p.ty;cam.tz=p.tz;cam.yaw=p.yaw;cam.pitch=p.pitch;cam.dist=p.dist; draw(); }
 function rebuild(){ night=upload(); draw(); const view=document.querySelector('#tour-view')?.value||'exterior'; const sec=document.querySelector('#tour-section')?.checked; const rf=document.querySelector('#tour-roof')?.checked!==false; if(status) status.textContent='Original WebGL conceptual residence tour — '+count+' vertices. View: '+view+'. '+(sec?'Dollhouse/section: roof and front wall hidden.':'Roof visible: '+rf)+'. Drag to orbit, scroll to zoom, arrow keys move view. Procedural concept only — not a property scan or survey.'; }
 ['tour-view','tour-roof','tour-section','tour-furn','tour-light'].forEach(id=>{ const el=document.getElementById(id); if(el) el.addEventListener('change',()=>{ if(id==='tour-view') setView(el.value); rebuild(); }); });
 const rs=document.getElementById('tour-reset'); if(rs) rs.addEventListener('click',()=>{ const d={'tour-view':'exterior','tour-light':'day'}; Object.keys(d).forEach(k=>{const el=document.getElementById(k); if(el) el.value=d[k];}); ['tour-roof','tour-furn'].forEach(id=>{const el=document.getElementById(id); if(el) el.checked=true;}); const sec=document.getElementById('tour-section'); if(sec) sec.checked=false; setView('exterior'); rebuild(); });
 // sync planRoom from shared state; write back on view change
 try{ const s=JSON.parse(localStorage.getItem('av_state_v1')); const r=(s&&s.planRoom)||'living'; const v=document.getElementById('tour-view'); if(v&&[...v.options].some(o=>o.value===r)){ v.value=r; setView(r); } }catch(e){}
 const vv=document.getElementById('tour-view'); if(vv) vv.addEventListener('change',()=>{ try{ const s=JSON.parse(localStorage.getItem('av_state_v1'))||{}; if(['living','kitchen','bedroom','courtyard','exterior'].includes(vv.value)){ s.planRoom=vv.value; localStorage.setItem('av_state_v1',JSON.stringify(s)); } }catch(e){} });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0;
 canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*0.008; cam.pitch=Math.max(0.02,Math.min(1.3,cam.pitch+(e.clientY-ly)*0.007)); lx=e.clientX; ly=e.clientY; draw(); });
 const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(5,Math.min(42,cam.dist+e.deltaY*0.02)); draw(); },{passive:false});
 canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') cam.yaw-=0.09; else if(e.key==='ArrowRight') cam.yaw+=0.09; else if(e.key==='ArrowUp') cam.pitch=Math.max(0.02,cam.pitch-0.07); else if(e.key==='ArrowDown') cam.pitch=Math.min(1.3,cam.pitch+0.07); else if(e.key==='+'||e.key==='=') cam.dist=Math.max(5,cam.dist-0.8); else if(e.key==='-') cam.dist=Math.min(42,cam.dist+0.8); else return; e.preventDefault(); draw(); });
 window.addEventListener('resize',()=>draw(),{passive:true});
 setView('exterior'); rebuild(); setView(document.querySelector('#tour-view')?.value||'exterior');
 window.__TOUR3D={get count(){return count;}};
})();

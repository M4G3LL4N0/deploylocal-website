/* Perimeter Ecology — original conceptual WebGL property cutaway. Procedural geometry only; not a survey, engineering model, or pest diagnosis. */
(() => {
 const canvas=document.getElementById('eco3d'), status=document.getElementById('eco-status'), fb=document.getElementById('eco-fallback'); if(!canvas) return;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static Blender procedural render fallback shown.'; canvas.style.display='none'; if(fb) fb.style.display='block'; window.__ECO3D={count:0,zone:'',view:'',fallback:true}; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; attribute float aAlpha; uniform mat4 uMVP; varying vec3 vN; varying vec3 vC; varying float vA; void main(){ vN=aNorm; vC=aCol; vA=aAlpha; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying float vA; uniform vec3 uTop; void main(){ vec3 N=normalize(vN); float d=max(dot(N,normalize(uTop)),0.0); vec3 col=vC*(0.42+0.58*d); gl_FragColor=vec4(col,vA); }`;
 const mk=(t,s)=>{ const sh=gl.createShader(t); gl.shaderSource(sh,s); gl.compileShader(sh); if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol'),alpha:gl.getAttribLocation(prog,'aAlpha')};
 const U={mvp:gl.getUniformLocation(prog,'uMVP'),top:gl.getUniformLocation(prog,'uTop')}; const buf=gl.createBuffer(); let count=0;
 const C={soil:[.22,.3,.18],found:[.48,.47,.43],wall:[.86,.85,.79],interior:[.93,.9,.82],roof:[.14,.16,.15],wood:[.43,.3,.18],glass:[.28,.55,.7],metal:[.5,.55,.58],door:[.09,.24,.18],chart:[.78,.88,.29],orange:[.96,.36,.1],water:[.24,.55,.82],leaf:[.24,.42,.24],trunk:[.35,.25,.16],mark:[.55,.58,.5]};
 function box(a,cx,cy,cz,sx,sy,sz,col,al=1){ const x=sx/2,y=sy/2,z=sz/2; const p=[[cx-x,cy-y,cz-z],[cx+x,cy-y,cz-z],[cx+x,cy+y,cz-z],[cx-x,cy+y,cz-z],[cx-x,cy-y,cz+z],[cx+x,cy-y,cz+z],[cx+x,cy+y,cz+z],[cx-x,cy+y,cz+z]]; const faces=[[0,3,2,1,0,-1,0],[5,6,7,4,0,1,0],[4,7,3,0,-1,0,0],[1,2,6,5,1,0,0],[3,7,6,2,0,0,1],[4,0,1,5,0,0,-1]]; for(const f of faces){ const q=[p[f[0]],p[f[1]],p[f[2]],p[f[0]],p[f[2]],p[f[3]]]; for(const v of q) a.push(v[0],v[1],v[2],f[4],f[5],f[6],col[0],col[1],col[2],al); } }
 const Q={exterior:[-8,-11,7,0,1.3,0],entry:[-1.7,-5.8,2.2,-1.8,1.1,2.2],kitchen:[1.4,-1.4,3.1,1.2,1,1.5],attic:[0.2,0,4.4,0,2.5,0],basement:[-1.2,-.7,2.1,-1,0,0],top:[0,0,15,0,.8,0]};
 const ZV={entrances:{t:[-1.8,0,1.1],yaw:-.5,pitch:.28,dist:10},windows:{t:[0,0,1.5],yaw:-.45,pitch:.3,dist:12},penetrations:{t:[2.4,1.5,1.2],yaw:-.75,pitch:.3,dist:10},kitchen:{t:[1.2,-.6,1.1],yaw:-.65,pitch:.22,dist:7.5},attic:{t:[0,0,3.3],yaw:-.6,pitch:.26,dist:11},foundation:{t:[0,0,.35],yaw:-.78,pitch:.2,dist:12},landscape:{t:[0,0,.9],yaw:-.62,pitch:.32,dist:15}};
 function build(){ const view=document.getElementById('eco-view')?.value||'exterior'; const roof=document.getElementById('eco-roof')?.checked!==false; const section=document.getElementById('eco-section')?.checked||false; const foundation=document.getElementById('eco-foundation')?.checked!==false; const overlay=document.getElementById('eco-overlay')?.value||'none'; const zone=document.getElementById('eco-zone')?.value||''; const a=[];
  box(a,0,-.06,0,30,12,26,C.soil);
  // site path + trees/landscape geometry (always)
  box(a,-1.8,-4.6,.025,1.6,6.6,.05,C.mark); box(a,-4.7,1.5,.02,2.4,2.2,.04,C.leaf); box(a,4.9,1.8,.02,2.8,2.0,.04,C.leaf); box(a,-3.6,2.8,.7,.22,1.4,.22,C.trunk); box(a,-3.6,2.8,1.6,1.7,1.7,1.7,C.leaf); box(a,4.1,2.5,.6,.2,1.2,.2,C.trunk); box(a,4.1,2.5,1.45,1.5,1.5,1.5,C.leaf);
  // foundation
  if(foundation){ box(a,0,0,.32,9.2,6.6,.44,C.found); for(const [x,z] of [[-4.2,-2.8],[4.2,-2.8],[-4.2,2.8],[4.2,2.8]]) box(a,x,.15,z,.55,.7,.55,C.found); }
  // floor and walls (section hides front wall)
  box(a,0,0,.62,8.6,6.0,.16,C.interior);
  const wallH=2.9, wy=.62+wallH/2;
  box(a,0,3.0,wy,8.8,.18,wallH,C.wall); box(a,-4.4,0,wy,.18,6.0,wallH,C.wall); box(a,4.4,0,wy,.18,6.0,wallH,C.wall);
  if(!section) box(a,0,-3.0,wy,8.8,.18,wallH,C.wall);
  // front door + windows (zone geometry)
  box(a,-2.1,-3.1,1.62,1.25,.14,2.0,C.door); box(a,-2.1,-3.18,1.62,1.35,.08,2.1,C.wood);
  for(const x of [-.4,1.4,3.0]){ box(a,x,-3.1,2.15,1.05,.12,1.1,C.glass); box(a,x,-3.17,2.15,1.2,.07,1.25,C.wall); }
  for(const z of [-1.6,.2,1.8]){ box(a,-4.52,z,2.1,.12,1.15,1.05,C.glass); }
  // interior rooms / kitchen / partitions
  box(a,1.6,1.5,1.15,2.6,.8,.95,C.wood); box(a,1.6,1.95,1.85,2.6,.35,.7,C.door); box(a,.2,1.2,1.3,.14,2.2,1.25,C.interior); box(a,-2.7,1.35,1.2,.14,2.4,1.15,C.interior);
  box(a,3.1,-1.4,1.4,1.0,1.4,1.55,C.metal);
  // wall cavities (visible in section)
  box(a,-4.25,-1.2,1.6,.16,2.2,1.8,C.chart); box(a,2.6,2.86,1.9,1.8,.12,1.4,C.wood);
  // roof / attic
  if(roof && !section){ box(a,-2.35,0,3.8,5.2,6.9,.2,C.roof,.98); box(a,2.35,0,3.8,5.2,6.9,.2,C.roof,.98); }
  if(section || roof){ for(const z of [-2.4,0,2.4]){ box(a,-2.1,z,3.42,4.1,.12,.16,C.wood); box(a,2.1,z,3.42,4.1,.12,.16,C.wood); box(a,0,z,3.42,.12,.12,2.6,C.wood); } }
  // pipes/vents penetration geometry
  box(a,3.7,2.9,2.6,.35,.35,.45,C.metal); box(a,3.7,2.35,3.0,.16,.8,.16,C.metal); box(a,-3.3,-2.5,2.9,.45,.16,.35,C.metal);
  // environmental overlay geometry (conceptual illustrative only)
  if(overlay==='moisture'){ box(a,-4.55,0,.8,.28,5.7,1.9,C.water,.35); box(a,-4.3,1.0,1.5,.2,1.8,2.0,C.water,.3); for(let i=0;i<5;i++) box(a,-3.6+i*.55,-3.35,.95,.4,.2,.14,C.water,.45); }
  if(overlay==='entry'){ for(const [x,z] of [[-2.1,-3.35],[1.3,-3.35],[3.7,2.9],[-3.3,-2.5],[0,-3.25]]) box(a,x,-3.2,2.1,.42,.3,.42,C.orange,.8); box(a,-2.1,-3.3,.9,1.6,.32,1.4,C.orange,.28); }
  if(overlay==='landscape'){ for(let i=0;i<5;i++){ box(a,-4.2+i*2.0,-2.5,.28,.6,.55,.6,C.leaf,.8); } box(a,0,4.8,.2,11,.2,.55,C.chart,.55); box(a,0,0,.05,10.5,7.2,.03,C.chart,.25); }
  // zone highlight actual geometry halos
  const zh={entrances:[[-2.1,-3.25,1.5,1.8,.6,2.4]],windows:[[-.4,-3.25,2.15,1.3,.4,1.35],[1.4,-3.25,2.15,1.3,.4,1.35],[3.0,-3.25,2.15,1.3,.4,1.35],[-4.62,-1.6,2.1,.4,1.35,1.25],[-4.62,.2,2.1,.4,1.35,1.25]],penetrations:[[3.7,2.7,2.65,1.1,1.1,1.1],[-3.3,-2.5,2.9,1.1,.7,1.05],[3.7,2.2,3.15,.65,1.25,.65]],kitchen:[[1.6,1.5,1.35,3.0,1.5,1.55]],attic:[[0,0,3.65,8.4,5.8,1.7]],foundation:[[0,0,.36,10.2,7.6,.85]],landscape:[[-1.8,-4.6,.08,1.9,7.0,.12],[-4.7,1.5,.12,2.7,2.5,.12],[4.9,1.8,.12,3.1,2.3,.12]]}[zone];
  if(zh) for(const h of zh) box(a,h[0],h[1],h[2],h[3],h[4],h[5],C.chart,.52);
  return a;
 }
 function upload(){ const a=build(); count=a.length/10; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.DYNAMIC_DRAW); return count; }
 function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
 function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
 function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z)||1; const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; }
 const cam={yaw:-.62,pitch:.3,dist:20,tx:0,ty:1.3,tz:0};
 function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(300,Math.floor(r.width*dpr)), h=Math.max(240,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){ canvas.width=w; canvas.height=h; } gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
 function draw(){ const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.CULL_FACE); gl.clearColor(.055,.095,.08,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const eye=[cam.tx+Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, cam.ty+Math.sin(cam.pitch)*cam.dist, cam.tz+Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const vp=mul(persp(.78,asp,.1,140),look(eye,[cam.tx,cam.ty,cam.tz])); gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniform3fv(U.top,new Float32Array([.45,.8,.55]));
  gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,40,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,40,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,40,24); gl.enableVertexAttribArray(A.col); gl.vertexAttribPointer(A.alpha,1,gl.FLOAT,false,40,36); gl.enableVertexAttribArray(A.alpha); gl.drawArrays(gl.TRIANGLES,0,count); }
 function setView(v){ const p=QV[v]||QV.exterior; cam.tx=p[0];cam.ty=p[1];cam.tz=p[2];cam.yaw=p[3];cam.pitch=p[4];cam.dist=p[5]; draw(); }
 const QV={exterior:[-8,-11,7,0,1.3,0,0,0,0],entry:[-1.7,-5.8,2.2,-1.8,1.1,2.2,0,0,0]};
 const VIEWS={exterior:{tx:0,ty:1.3,tz:0,yaw:-.62,pitch:.3,dist:20},entry:{tx:-1.8,ty:1.1,tz:-2.2,yaw:-.5,pitch:.28,dist:10},kitchen:{tx:1.2,ty:1.1,tz:1.0,yaw:-.65,pitch:.22,dist:8},attic:{tx:0,ty:2.6,tz:0,yaw:-.65,pitch:.3,dist:12},basement:{tx:0,ty:.5,tz:0,yaw:-.8,pitch:.2,dist:13},top:{tx:0,ty:1.0,tz:0,yaw:0,pitch:1.28,dist:19}};
 function applyView(v){ const p=VIEWS[v]||VIEWS.exterior; cam.tx=p.tx;cam.ty=p.ty;cam.tz=p.tz;cam.yaw=p.yaw;cam.pitch=p.pitch;cam.dist=p.dist; draw(); }
 function rebuild(){ upload(); const view=document.getElementById('eco-view')?.value||'exterior'; const zone=document.getElementById('eco-zone')?.value||''; const overlay=document.getElementById('eco-overlay')?.value||'none'; const section=document.getElementById('eco-section')?.checked; if(status) status.textContent='Original conceptual WebGL property cutaway — '+count+' vertices. View: '+view+'. '+(section?'Envelope cutaway active: roof and front wall hidden.':'Roof '+(document.getElementById('eco-roof')?.checked!==false?'visible':'hidden')+'.')+' Foundation '+(document.getElementById('eco-foundation')?.checked!==false?'shown':'hidden')+'. Overlay: '+overlay+'. Zone: '+(zone||'none highlighted')+'. Illustrative educational geometry only — not a real property, survey, pest diagnosis, or treatment plan.'; draw(); }
 ['eco-view','eco-roof','eco-section','eco-foundation','eco-overlay','eco-zone'].forEach(id=>{ const el=document.getElementById(id); if(el) el.addEventListener('change',()=>{ const zone=document.getElementById('eco-zone')?.value; if(id==='eco-zone' && zone){ const zv={entrances:'entry',windows:'exterior',penetrations:'exterior',kitchen:'kitchen',attic:'attic',foundation:'basement',landscape:'exterior'}[zone]; applyView(zv); } else if(id==='eco-view'){ applyView(el.value); } rebuild(); }); });
 document.getElementById('eco-reset')?.addEventListener('click',()=>{ const v=document.getElementById('eco-view'); if(v)v.value='exterior'; ['eco-roof','eco-foundation'].forEach(id=>{const x=document.getElementById(id); if(x)x.checked=true;}); const s=document.getElementById('eco-section'); if(s)s.checked=false; const o=document.getElementById('eco-overlay'); if(o)o.value='none'; const z=document.getElementById('eco-zone'); if(z)z.value=''; applyView('exterior'); rebuild(); });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0; canvas.addEventListener('pointerdown',e=>{ drag=true; lx=e.clientX; ly=e.clientY; canvas.setPointerCapture(e.pointerId); }); canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*.008; cam.pitch=Math.max(.02,Math.min(1.35,cam.pitch+(e.clientY-ly)*.007)); lx=e.clientX; ly=e.clientY; draw(); }); const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(5,Math.min(42,cam.dist+e.deltaY*.02)); draw(); },{passive:false});
 canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft')cam.yaw-=.08; else if(e.key==='ArrowRight')cam.yaw+=.08; else if(e.key==='ArrowUp')cam.pitch=Math.max(.02,cam.pitch-.06); else if(e.key==='ArrowDown')cam.pitch=Math.min(1.35,cam.pitch+.06); else if(e.key==='+'||e.key==='=')cam.dist=Math.max(5,cam.dist-.8); else if(e.key==='-')cam.dist=Math.min(42,cam.dist+.8); else return; e.preventDefault(); draw(); });
 window.addEventListener('resize',()=>draw(),{passive:true}); window.addEventListener('orientationchange',()=>setTimeout(draw,150),{passive:true});
 applyView('exterior'); rebuild(); window.__ECO3D={get count(){ return count; },get zone(){ return document.getElementById('eco-zone')?.value||''; },get view(){ return document.getElementById('eco-view')?.value||''; },fallback:false};
})();

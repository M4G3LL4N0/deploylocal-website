/* Wanderfold Retreats — original conceptual WebGL retreat tour (Cinnabar House study). Procedural geometry only; not a survey, scan, or real property. */
(() => {
 const canvas=document.getElementById('retreat3d'), status=document.getElementById('r3d-status'), fb=document.getElementById('r3d-fallback'); if(!canvas) return;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static Blender procedural render fallback shown.'; canvas.style.display='none'; if(fb) fb.style.display='block'; window.__R3D={count:0,fallback:true,room:''}; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; varying vec3 vN; varying vec3 vC; void main(){ vN=aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; uniform vec3 uLight; uniform float uAmb; void main(){ vec3 N=normalize(vN); float d=max(dot(N,normalize(uLight)),0.0); gl_FragColor=vec4(vC*(uAmb+(1.0-uAmb)*d),1.0); }`;
 const mk=(t,s)=>{const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(sh));return sh;};
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')}; const U={mvp:gl.getUniformLocation(prog,'uMVP'),light:gl.getUniformLocation(prog,'uLight'),amb:gl.getUniformLocation(prog,'uAmb')};
 const buf=gl.createBuffer(); let count=0; const C={sand:[.86,.69,.5],accent:[.72,.29,.16],roof:[.36,.27,.19],floor:[.78,.6,.42],rug:[.9,.83,.7],sofa:[.84,.77,.64],bed:[.96,.9,.8],wood:[.48,.33,.2],glass:[.3,.58,.68],water:[.2,.6,.7],plant:[.29,.42,.23],dark:[.12,.11,.1],stone:[.62,.58,.5]};
 function box(a,cx,cy,cz,sx,sy,sz,col){ const x=sx/2,y=sy/2,z=sz/2; const p=[[cx-x,cy-y,cz-z],[cx+x,cy-y,cz-z],[cx+x,cy+y,cz-z],[cx-x,cy+y,cz-z],[cx-x,cy-y,cz+z],[cx+x,cy-y,cz+z],[cx+x,cy+y,cz+z],[cx-x,cy+y,cz+z]]; const faces=[[0,3,2,1,0,-1,0],[5,6,7,4,0,1,0],[4,7,3,0,-1,0,0],[1,2,6,5,1,0,0],[3,7,6,2,0,0,1],[4,0,1,5,0,0,-1]]; for(const f of faces){const q=[p[f[0]],p[f[1]],p[f[2]],p[f[0]],p[f[2]],p[f[3]]];for(const v of q)a.push(v[0],v[1],v[2],f[4],f[5],f[6],col[0],col[1],col[2]);} }
 function build(){ const roof=document.getElementById('r3d-roof')?.checked!==false; const cut=document.getElementById('r3d-cut')?.checked||false; const furn=document.getElementById('r3d-furn')?.checked!==false; const evening=document.getElementById('r3d-light')?.value==='evening'; const room=document.getElementById('r3d-room')?.value||'exterior'; const a=[];
  box(a,0,-.08,0,30,12,24,C.sand); box(a,0,.04,0,19,8,10,C.sand); box(a,0,.02,0,17,8.8,8.8,C.floor); // plinth + floor
  box(a,0,2,.16,17,6.2,.2,C.stone); // base
  const wallH=3.1, wy=.25+wallH/2;
  box(a,0,4.12,wy,17,.2,wallH,C.sand); box(a,-8.4,0,wy,.2,8.2,wallH,C.sand); box(a,8.4,0,wy,.2,8.2,wallH,C.sand); if(!cut) box(a,0,-4.12,wy,17,.2,wallH,C.sand);
  if(roof&&!cut){ box(a,0,0,3.58,18.4,9.4,.22,C.roof); box(a,0,2.2,3.45,6.8,3.2,.12,C.sand); } // roof + overhang
  // glazing front
  if(!cut){ for(const x of [-6.3,-3.8,-1.3,1.2,3.7]) box(a,x,-4.2,1.85,2.2,.12,2.3,C.glass); box(a,-2.1,-4.28,1.55,1.15,.14,2.15,C.wood); }
  // interior partitions
  box(a,-1.2,1.4,1.6,.14,4.2,2.7,C.accent); box(a,3.3,.8,1.5,.14,5.4,2.5,C.accent);
  if(furn){
   // living left
   box(a,-5.2,1.0,.55,3.2,1.2,.55,C.sofa); box(a,-5.2,1.55,.9,3.2,.25,.8,C.sofa); box(a,-5.2,1.0,1.02,3.0,1.2,.12,C.rug); box(a,-5.2,-.8,.38,1.7,.85,.08,C.wood);
   box(a,-4.25,.98,.72,.4,.35,.16,C.accent); box(a,-6.15,.98,.72,.4,.35,.16,C.rug);
   // kitchen / dining right
   box(a,5.2,2.8,.55,4.2,.9,.95,C.wood); box(a,5.2,2.7,1.08,4.5,1.15,.12,C.stone); box(a,5.2,2.3,2.2,4.2,3.2,.8,C.sand); box(a,4.2,1.9,.52,1.5,1.3,1.7,C.stone);
   box(a,4.8,-1.4,.38,2.4,1.1,.12,C.wood); for(const x of [4.0,5.6]) box(a,x,-1.4,.18,.35,.7,.35,C.dark);
   // bedroom rear right
   box(a,5.4,-2.7,.5,3.2,2.5,.45,C.wood); box(a,5.4,-2.7,.74,3.0,2.35,.35,C.bed); box(a,5.4,-2.2,.95,3.0,1.3,.18,C.rug); box(a,5.4,-3.4,.84,2.3,.35,.2,C.accent);
   // bedroom rear left
   box(a,-5.4,-2.8,.5,3.0,2.3,.45,C.wood); box(a,-5.4,-2.8,.73,2.8,2.15,.32,C.bed); box(a,-5.4,-3.35,.83,2.2,.3,.18,C.accent);
   // outdoor loungers + pergola
   for(const x of [-4.6,-2.2]){ box(a,x,-6.4,.42,1.0,2.2,.18,C.sofa); box(a,x,-5.4,.7,1.0,.5,.5,C.sofa); }
   for(const x of [-5.2,5.2]) box(a,x,-6.2,1.5,.16,.16,2.6,C.wood); for(const x of [-4.4,-3,-1.6,0,1.4,2.8,4.2]) box(a,x,-6.2,2.85,.12,2.4,.1,C.roof);
  }
  // pool + landscape
  box(a,2.8,-7.4,.06,7.4,4.6,.12,C.sand); box(a,2.8,-7.4,.12,6.8,4.0,.05,C.water);
  box(a,-9.4,2.2,.8,1.8,1.8,1.8,C.plant); box(a,9.4,2.5,.8,1.8,1.8,1.8,C.plant); box(a,9.2,-1.8,.7,1.4,1.4,1.4,C.plant);
  // room highlight geometry (floor outline ring boxes)
  const hl={living:[-4.6,-.6,1.9,5.2,4.8],kitchen:[4.8,2.0,1.9,6.2,4.0],bedroom:[5.4,-2.6,1.9,4.2,3.4],bedroom2:[-5.4,-2.6,1.9,4.2,3.4],courtyard:[2.8,-7.4,1.8,8.0,5.4],exterior:[0,0,1.9,19,10]}[room];
  if(hl&&room!=='exterior'){ box(a,hl[0],hl[1],.06,hl[3],hl[4],.08,C.accent); box(a,hl[0],hl[1],2.95,hl[3],.12,.12,C.accent); }
  return {a,evening};
 }
 function upload(){ const b=build(); count=b.a.length/9; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(b.a),gl.DYNAMIC_DRAW); return b.evening; }
 function mul(a,b){const o=new Array(16).fill(0);for(let r=0;r<4;r++)for(let c=0;c<4;c++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];o[c*4+r]=s;}return o;}
 function persp(fov,asp,n,f){const t=1/Math.tan(fov/2),nf=1/(n-f);return[t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0];}
 function look(eye,ctr){const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]];const zl=Math.hypot(...z)||1;const zn=z.map(v=>v/zl);let x=[zn[2],0,-zn[0]];const xl=Math.hypot(...x)||1;x=x.map(v=>v/xl);const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]];return[x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1];}
 const cam={yaw:-.62,pitch:.3,dist:28,tx:0,ty:1.4,tz:-1}; let night=false;
 function resize(){const dpr=Math.min(window.devicePixelRatio||1,2);const r=canvas.getBoundingClientRect();const w=Math.max(300,Math.floor(r.width*dpr)),h=Math.max(220,Math.floor(r.height*dpr));if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}gl.viewport(0,0,canvas.width,canvas.height);return canvas.width/canvas.height;}
 function draw(){const asp=resize();gl.enable(gl.DEPTH_TEST);gl.clearColor(night?.05:.58,night?.07:.72,night?.13:.86,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);const eye=[cam.tx+Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist,cam.ty+Math.sin(cam.pitch)*cam.dist+1.5,cam.tz+Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist];const vp=mul(persp(.8,asp,.1,150),look(eye,[cam.tx,cam.ty,cam.tz]));gl.useProgram(prog);gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp));gl.uniform3fv(U.light,new Float32Array(night?[4,6,8]:[9,15,10]));gl.uniform1f(U.amb,night?.42:.5);gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,36,0);gl.enableVertexAttribArray(A.pos);gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,36,12);gl.enableVertexAttribArray(A.norm);gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,36,24);gl.enableVertexAttribArray(A.col);gl.drawArrays(gl.TRIANGLES,0,count);}
 const VIEW={exterior:{tx:0,ty:1.5,tz:-1,yaw:-.62,pitch:.28,dist:28},living:{tx:-4.8,ty:1.1,tz:.3,yaw:-.35,pitch:.12,dist:8.5},kitchen:{tx:4.8,ty:1.1,tz:1.5,yaw:.55,pitch:.14,dist:8.5},bedroom:{tx:5.2,ty:1.0,tz:-2.3,yaw:.5,pitch:.16,dist:7.5},courtyard:{tx:2.8,ty:1.0,tz:-6.8,yaw:.25,pitch:.24,dist:11},top:{tx:0,ty:1.2,tz:0,yaw:0,pitch:1.25,dist:29}};
 function setView(v){const p=VIEW[v]||VIEW.exterior;cam.tx=p.tx;cam.ty=p.ty;cam.tz=p.tz;cam.yaw=p.yaw;cam.pitch=p.pitch;cam.dist=p.dist;draw();}
 function rebuild(){ night=upload(); const room=document.getElementById('r3d-room')?.value||'exterior'; const cut=document.getElementById('r3d-cut')?.checked; if(status) status.textContent='Original WebGL conceptual retreat tour — '+count+' vertices. Viewpoint/room: '+room+'. '+(cut?'Architectural cutaway active: roof and front glazing hidden.':'Roof '+(document.getElementById('r3d-roof')?.checked!==false?'visible':'hidden')+'.')+' Furniture '+(document.getElementById('r3d-furn')?.checked!==false?'shown':'hidden')+'. Lighting: '+(night?'evening':'daylight')+'. Floor-plan selection syncs through shared local demo state. Concept only — not a scan, survey or real listing.'; draw(); }
 function roomChanged(v){ try{ const s=JSON.parse(localStorage.getItem('wf_state_v1')||'{}'); s.planRoom=v; localStorage.setItem('wf_state_v1',JSON.stringify(s)); }catch(e){} }
 function syncRoomButtons(){ const r=document.getElementById('r3d-room')?.value||'exterior'; document.querySelectorAll('[data-tour-room]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tourRoom===r))); }
 ['r3d-room','r3d-roof','r3d-cut','r3d-furn','r3d-light','r3d-view'].forEach(id=>{const el=document.getElementById(id);if(el)el.addEventListener('change',()=>{ if(id==='r3d-room'){ roomChanged(el.value); setView(el.value==='bedroom'?'bedroom':el.value); syncRoomButtons(); } else if(id==='r3d-view'){ setView(el.value); } rebuild(); }); });
 try{ const s=JSON.parse(localStorage.getItem('wf_state_v1')||'{}'); if(s.planRoom){ const r=document.getElementById('r3d-room'); if(r&&[...r.options].some(o=>o.value===s.planRoom)){ r.value=s.planRoom; setView(s.planRoom); } syncRoomButtons(); } }catch(e){}
 document.querySelectorAll('[data-tour-room]').forEach(b=>b.addEventListener('click',()=>{ const r=document.getElementById('r3d-room'); if(!r) return; if([...r.options].some(o=>o.value===b.dataset.tourRoom)){ r.value=b.dataset.tourRoom; roomChanged(r.value); setView(r.value); syncRoomButtons(); rebuild(); } }));
 document.getElementById('r3d-reset')?.addEventListener('click',()=>{ const d={'r3d-room':'exterior','r3d-light':'day'}; Object.keys(d).forEach(k=>{const el=document.getElementById(k);if(el)el.value=d[k];}); ['r3d-roof','r3d-furn'].forEach(k=>{const el=document.getElementById(k);if(el)el.checked=true;}); const c=document.getElementById('r3d-cut');if(c)c.checked=false; roomChanged('exterior'); setView('exterior'); syncRoomButtons(); rebuild(); });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0; canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);}); canvas.addEventListener('pointermove',e=>{if(!drag)return;cam.yaw-=(e.clientX-lx)*.008;cam.pitch=Math.max(.02,Math.min(1.3,cam.pitch+(e.clientY-ly)*.007));lx=e.clientX;ly=e.clientY;draw();}); const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{e.preventDefault();cam.dist=Math.max(5,Math.min(50,cam.dist+e.deltaY*.02));draw();},{passive:false});
 canvas.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')cam.yaw-=.09;else if(e.key==='ArrowRight')cam.yaw+=.09;else if(e.key==='ArrowUp')cam.pitch=Math.max(.02,cam.pitch-.07);else if(e.key==='ArrowDown')cam.pitch=Math.min(1.3,cam.pitch+.07);else if(e.key==='+'||e.key==='=')cam.dist=Math.max(5,cam.dist-.8);else if(e.key==='-')cam.dist=Math.min(50,cam.dist+.8);else return;e.preventDefault();draw();});
 window.addEventListener('resize',()=>draw(),{passive:true}); setView('exterior'); rebuild(); window.__R3D={get count(){return count;},get room(){return document.getElementById('r3d-room')?.value||'';},get view(){return document.getElementById('r3d-view')?.value||'';},get night(){return night;},fallback:false};
})();

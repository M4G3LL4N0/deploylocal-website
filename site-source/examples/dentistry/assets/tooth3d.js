/* Aster & Enamel - original educational WebGL tooth anatomy model. Simplified concept, not a patient scan, diagnostic tool, or clinical simulation. */
(() => {
 const canvas=document.getElementById('tooth3d'), status=document.getElementById('an-status'); if(!canvas) return;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static fallback image shown.'; canvas.style.display='none'; const fb=document.getElementById('an-fallback'); if(fb) fb.style.display='block'; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; uniform mat4 uModel; varying vec3 vN; varying vec3 vC; varying vec3 vP;
  void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying vec3 vP; uniform vec3 uLight; uniform vec3 uEye;
  void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V); float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),30.0);
   vec3 col=vC*(0.30+0.70*d)+vec3(1.0)*s*0.18; gl_FragColor=vec4(col,1.0); }`;
 const mk=(t,src)=>{ const sh=gl.createShader(t); gl.shaderSource(sh,src); gl.compileShader(sh); if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')};
 const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye')};
 const buf=gl.createBuffer(); let count=0;
 const COL={enamel:[0.95,0.92,0.84],dentin:[0.84,0.72,0.53],pulp:[0.74,0.33,0.30],gum:[0.88,0.56,0.53],bone:[0.80,0.77,0.66],highlight:[0.98,0.72,0.18]};
 function lathe(arr,profile,color,seg,cut,offsetY,highlight){ const off=offsetY||0; const prof=profile; const start=cut?0:0; const end=cut?Math.PI:Math.PI*2;
   for(let i=0;i<prof.length-1;i++){ const [r0,y0]=prof[i], [r1,y1]=prof[i+1]; const dr=r1-r0, dy=y1-y0;
     for(let s=0;s<seg;s++){ const a0=start+(end-start)*s/seg, a1=start+(end-start)*(s+1)/seg; const c0=Math.cos(a0),s0=Math.sin(a0),c1=Math.cos(a1),s1=Math.sin(a1);
       const p00=[r0*c0,y0+off,r0*s0],p01=[r0*c1,y0+off,r0*s1],p10=[r1*c0,y1+off,r1*s0],p11=[r1*c1,y1+off,r1*s1];
       const n0=[dy*c0,-dr,dy*s0],n1=[dy*c1,-dr,dy*s1]; const n0l=Math.hypot(...n0)||1,n1l=Math.hypot(...n1)||1;
       const NX0=n0[0]/n0l,NY0=n0[1]/n0l,NZ0=n0[2]/n0l,NX1=n1[0]/n1l,NY1=n1[1]/n1l,NZ1=n1[2]/n1l;
       const tri=[[p00,NX0,NY0,NZ0],[p10,NX1,NY1,NZ1],[p11,NX1,NY1,NZ1],[p00,NX0,NY0,NZ0],[p11,NX1,NY1,NZ1],[p01,NX0,NY0,NZ0]];
       for(const [p,nx,ny,nz] of tri) arr.push(p[0],p[1],p[2], nx,ny,nz, color[0],color[1],color[2]); } } }
 function build(){
   const v=id=>document.querySelector('#'+id)?.checked; const sec=document.querySelector('#an-section')?.checked||false; const explode=Number(document.querySelector('#an-explode')?.value||0)/100; const hl=document.querySelector('#an-highlight')?.value||'none';
   const arr=[]; const g=(id)=>[COL[id], explode, hl===id];
   if(v('an-enamel')){ const [c,e,h]=g('enamel'); lathe(arr,[[0.001,2.55],[0.35,2.45],[0.55,2.15],[0.62,1.85],[0.56,1.55],[0.42,1.4]],h?COL.highlight:c,36,sec,e*1.2,0); } // crown outer
   if(v('an-dentin')){ const [c,e,h]=g('dentin'); lathe(arr,[[0.001,1.42],[0.40,1.42],[0.50,1.7],[0.45,1.95],[0.32,2.35],[0.001,2.35]],h?COL.highlight:c,32,sec,e*0.5,0); lathe(arr,[[0.32,1.42],[0.26,0.9],[0.16,0.3],[0.06,-0.5],[0.001,-0.55]],h?COL.highlight:c,24,false,e*0.5,0); lathe(arr,[[0.001,1.42],[0.28,1.42],[0.22,0.8],[0.12,0.15],[0.001,-0.2]],h?COL.highlight:c,24,false,e*0.5,0); }
   if(v('an-pulp')){ const [c,e,h]=g('pulp'); lathe(arr,[[0.001,1.35],[0.20,1.35],[0.24,1.7],[0.16,2.1],[0.001,2.15]],h?COL.highlight:c,20,sec,e*0.1,0); lathe(arr,[[0.001,1.35],[0.12,1.2],[0.06,0.5],[0.001,-0.05]],h?COL.highlight:c,16,false,e*0.1,0); }
   if(v('an-gum')){ const [c,e,h]=g('gum'); lathe(arr,[[0.42,1.48],[0.60,1.42],[0.78,1.35],[0.82,1.18],[0.62,1.12],[0.42,1.16]],h?COL.highlight:c,36,sec,e*0.3,0); }
   if(v('an-bone')){ const [c,e,h]=g('bone'); lathe(arr,[[0.001,-0.5],[0.78,-0.5],[0.95,-0.7],[0.95,-1.0],[0.001,-1.0]],h?COL.highlight:c,32,false,e*0.2,0); }
   return new Float32Array(arr);
 }
 function upload(){ const d=build(); count=d.length/9; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW); }
 function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
 function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
 function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z); const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; }
 const cam={yaw:-0.5,pitch:0.22,dist:7.2};
 function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)), h=Math.max(240,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;} gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
 function draw(){ const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK); gl.clearColor(0.11,0.12,0.11,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const eye=[Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, 1+Math.sin(cam.pitch)*cam.dist, Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const ctr=[0,0.8,0]; const vp=mul(persp(0.72,asp,0.1,60),look(eye,ctr));
  gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniformMatrix4fv(U.model,false,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1])); gl.uniform3fv(U.light,new Float32Array([5,8,6])); gl.uniform3fv(U.eye,new Float32Array(eye));
  gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,36,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,36,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,36,24); gl.enableVertexAttribArray(A.col); gl.drawArrays(gl.TRIANGLES,0,count); }
 const NAMES={enamel:'Enamel',dentin:'Dentin',pulp:'Pulp',gum:'Gum tissue',bone:'Supporting bone',none:'No part highlighted'};
 function rebuild(){ upload(); draw(); const info=document.getElementById('an-info'); const sec=document.getElementById('an-section')?.checked; const hl=document.getElementById('an-highlight')?.value||'none'; const ex=document.getElementById('an-explode')?.value||0; if(status) status.textContent='Simplified educational 3D tooth model loaded — '+count+' geometry vertices. '+(sec?'Section view shows cut layers.':'Outer view.')+' Highlight: '+(NAMES[hl]||'none')+'. Explode '+ex+'%. Drag to orbit, scroll to zoom, arrow keys move view. Educational only — not a patient scan or clinical tool.'; if(info) info.textContent='Layer focus: '+(NAMES[hl]||'none')+'. View: '+(sec?'section cutaway (schematic)':'external')+'. Layers are simplified educational representations, not diagnostic anatomy.'; }
 function view(v){ if(v==='front'){cam.yaw=0;cam.pitch=0.12;cam.dist=6.8;} if(v==='side'){cam.yaw=1.45;cam.pitch=0.2;cam.dist=6.8;} if(v==='threeq'){cam.yaw=-0.5;cam.pitch=0.22;cam.dist=7.2;} if(v==='top'){cam.yaw=0;cam.pitch=1.1;cam.dist=7.5;} draw(); }
 ['an-enamel','an-dentin','an-pulp','an-gum','an-bone','an-section','an-highlight','an-explode'].forEach(id=>{ const el=document.getElementById(id); if(el){ el.addEventListener('input',rebuild); el.addEventListener('change',rebuild); } });
 const vw=document.getElementById('an-view'); if(vw) vw.addEventListener('change',()=>view(vw.value));
 const rs=document.getElementById('an-reset'); if(rs) rs.addEventListener('click',()=>{ ['an-enamel','an-dentin','an-pulp','an-gum','an-bone'].forEach(id=>{const el=document.getElementById(id); if(el) el.checked=true;}); const sec=document.getElementById('an-section'); if(sec) sec.checked=false; const hl=document.getElementById('an-highlight'); if(hl) hl.value='none'; const ex=document.getElementById('an-explode'); if(ex) ex.value=0; if(vw) vw.value='threeq'; view('threeq'); rebuild(); });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0;
 canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*0.01; cam.pitch=Math.max(-0.2,Math.min(1.25,cam.pitch+(e.clientY-ly)*0.009)); lx=e.clientX; ly=e.clientY; draw(); });
 const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(4,Math.min(16,cam.dist+e.deltaY*0.01)); draw(); },{passive:false});
 canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') cam.yaw-=0.1; else if(e.key==='ArrowRight') cam.yaw+=0.1; else if(e.key==='ArrowUp') cam.pitch=Math.max(-0.2,cam.pitch-0.08); else if(e.key==='ArrowDown') cam.pitch=Math.min(1.25,cam.pitch+0.08); else if(e.key==='+'||e.key==='=') cam.dist=Math.max(4,cam.dist-0.4); else if(e.key==='-') cam.dist=Math.min(16,cam.dist+0.4); else return; e.preventDefault(); draw(); });
 window.addEventListener('resize',()=>draw(),{passive:true});
 upload(); draw(); rebuild(); view('threeq');
 window.__TOOTH3D={get count(){return count;}};
})();

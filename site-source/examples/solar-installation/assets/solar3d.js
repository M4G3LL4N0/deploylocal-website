/* Helioform Energy - original conceptual WebGL rooftop solar configurator. No deps. Concept geometry only (not engineering/BIM/shading analysis). */
(() => {
 const canvas=document.getElementById('solar3d'), status=document.getElementById('cfg-status');
 if(!canvas) return; const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
 if(!gl){ if(status) status.textContent='WebGL unavailable — static conceptual fallback shown.'; canvas.style.display='none'; const fb=document.getElementById('solar3d-fallback'); if(fb) fb.style.display='block'; return; }
 const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; uniform mat4 uModel; varying vec3 vN; varying vec3 vC; varying vec3 vP;
  void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
 const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying vec3 vP; uniform vec3 uLight; uniform vec3 uEye;
  void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V); float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),26.0);
   vec3 col=vC*(0.30+0.70*d)+vec3(1.0)*s*0.16+pow(1.0-max(dot(N,V),0.0),3.0)*vec3(0.06); gl_FragColor=vec4(col,1.0); }`;
 const mk=(t,src)=>{ const sh=gl.createShader(t); gl.shaderSource(sh,src); gl.compileShader(sh); if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
 const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); gl.useProgram(prog);
 const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')};
 const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye')};
 const buf=gl.createBuffer(); let count=0;
 function addBox(arr,cx,cy,cz,sx,sy,sz,color,ry){ const x=sx/2,y=sy/2,z=sz/2; const c=Math.cos(ry||0),s=Math.sin(ry||0); const local=[[-x,-y,-z],[x,-y,-z],[x,y,-z],[-x,y,-z],[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z]]; const p=local.map(([lx,ly,lz])=>[cx+lx*c+lz*s, cy+ly, cz-lx*s+lz*c]);
  const faces=[[0,3,2,1],[5,6,7,4],[4,7,3,0],[1,2,6,5],[3,7,6,2],[4,0,1,5]];
  for(const [a,b,d,e] of faces){ const pts=[p[a],p[b],p[d],p[a],p[d],p[e]]; for(const v of pts) arr.push(v[0],v[1],v[2],color[0],color[1],color[2]); } }
 const C={ground:[0.56,0.59,0.54],house:[0.93,0.91,0.86],roof:[0.28,0.29,0.27],trim:[0.42,0.41,0.38],glass:[0.50,0.66,0.78],panel:[0.10,0.16,0.26],frame:[0.78,0.80,0.82],battery:[0.86,0.88,0.88],sun:[1.0,0.76,0.18],door:[0.32,0.23,0.17]};
 function build(){
   const roof=document.querySelector('#cfg-roof')?.value||'gable', panels=Math.max(4,Number(document.querySelector('#cfg-panels')?.value||12)), orient=document.querySelector('#cfg-orient')?.value||'portrait', tilt=Number(document.querySelector('#cfg-tilt')?.value||25), sunHour=Number(document.querySelector('#cfg-sun')?.value||13), hasBat=document.querySelector('#cfg-battery')?.checked||false;
   const arr=[];
   addBox(arr,0,-0.12,0,18,0.24,14,C.ground); // ground
   addBox(arr,0,1.1,0,8,2.2,5.5,C.house); // house body
   addBox(arr,-2.4,0.9,2.79,1.2,2.0,0.08,C.door); addBox(arr,1.1,1.4,2.79,2.6,1.4,0.08,C.glass); addBox(arr,-2.7,1.2,-2.79,1.3,1.2,0.08,C.glass); addBox(arr,2.5,1.4,-2.79,2.0,1.4,0.08,C.glass);
   // roof forms
   const slopeRad=(tilt||25)*Math.PI/180; let roofY=2.25;
   if(roof==='flat'){ addBox(arr,0,2.35,0,8.6,0.3,6.0,C.roof); roofY=2.55; }
   else if(roof==='shed'){ // two stepped slabs to suggest a single slope; panels use tilt param
     for(let i=0;i<5;i++){ const h=2.3+i*0.32*(slopeRad/0.7); addBox(arr,0,h,0,8.6,0.24,6.0,C.roof); } roofY=2.9;
   } else { // gable: rotated roof slabs (two planes)
     const g=Math.max(0.25,Math.sin(slopeRad)); addBox(arr,-2.05,2.9,0,4.8,0.22,6.3,C.roof,0.52); addBox(arr,2.05,2.9,0,4.8,0.22,6.3,C.roof,-0.52); addBox(arr,0,3.9,0,0.32,0.22,6.4,C.roof); roofY=3.35;
   }
   // solar panel array on south/front roof plane (z = 1.5 to 2.6 band), built with tilt and count
   const pw=0.95, ph=1.55; const cols=Math.min(panels, roof==='flat'?12:8), rows=Math.ceil(panels/cols); const startX=-(cols-1)*(pw+0.12)/2; const plRot=roof==='gable'?0:0; const pYBase=roofY+0.08;
   let placed=0;
   for(let r=0;r<rows&&placed<panels;r++){ for(let c=0;c<cols&&placed<panels;c++){ const x=startX+c*(pw+0.12); const z=(roof==='gable'?1.75:1.4)+r*0.85; let y=pYBase;
     if(roof==='flat'){ y=roofY+0.25+Math.tan(slopeRad)*1.2; } else if(roof==='shed'){ y=roofY+ (c/cols)*0.6*Math.sin(slopeRad)*2; } else { y=pYBase+0.15; }
     if(roof==='gable'){ addBox(arr,x,y+0.12,z,orient==='portrait'?0.78:1.25,0.07,orient==='portrait'?1.35:0.82,C.panel); addBox(arr,x,y+0.17,z,orient==='portrait'?0.86:1.33,0.03,orient==='portrait'?1.43:0.90,C.frame); }
     else { addBox(arr,x,y+0.14,z,orient==='portrait'?0.78:1.25,Math.max(0.08,Math.sin(slopeRad)*0.8+0.08),orient==='portrait'?1.35:0.82,C.panel); addBox(arr,x,y+0.2,z,orient==='portrait'?0.86:1.33,0.03,orient==='portrait'?1.43:0.90,C.frame); }
     placed++;
   } }
   // inverter + conceptual battery on side wall
   addBox(arr,4.12,1.3,-1.2,0.18,0.7,0.55,C.frame);
   if(hasBat) addBox(arr,4.55,0.75,-0.2,0.55,1.3,0.85,C.battery);
   // sun orb positioned by illustrative hour
   const ang=((sunHour-6)/12)*Math.PI; const sx=-9*Math.cos(ang), sy=Math.max(1.2, 7.5*Math.sin(ang)), sz=-4;
   addBox(arr,sx,sy,sz,0.9,0.9,0.9,C.sun);
   return new Float32Array(arr);
 }
 function upload(){ const d=build(); count=d.length/6; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW); }
 function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
 function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
 function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z); const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; }
 const cam={yaw:-0.62,pitch:0.36,dist:20};
 function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)), h=Math.max(220,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;} gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
 function draw(){ const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK); gl.clearColor(0.12,0.13,0.12,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const eye=[Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, 4+Math.sin(cam.pitch)*cam.dist, Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const ctr=[0,2.6,0]; const vp=mul(persp(0.74,asp,0.1,100),look(eye,ctr));
  gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniformMatrix4fv(U.model,false,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]));
  const hh=Number(document.querySelector('#cfg-sun')?.value||13); gl.uniform3fv(U.light,new Float32Array([-6+hh*1.1,9,5])); gl.uniform3fv(U.eye,new Float32Array(eye));
  gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,24,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.col); gl.drawArrays(gl.TRIANGLES,0,count); }
 function rebuild(){ upload(); draw(); const p=document.querySelector('#cfg-panels'), pv=document.querySelector('#cfg-panels-val'); if(pv&&p) pv.textContent=p.value; const t=document.querySelector('#cfg-tilt'), tv=document.querySelector('#cfg-tilt-val'); if(tv&&t) tv.textContent=t.value; const s=document.querySelector('#cfg-sun'), sv=document.querySelector('#cfg-sun-val'); if(sv&&s) sv.textContent=String(s.value).padStart(2,'0'); if(status) status.textContent='Interactive 3D conceptual configurator loaded — '+count+' vertices. Modules: '+(document.querySelector('#cfg-panels')?.value||12)+'; roof: '+(document.querySelector('#cfg-roof')?.value||'gable')+'. Drag to orbit, scroll/pinch to zoom, arrow keys adjust view. Concept geometry only.'; }
 function view(v){ if(v==='front'){cam.yaw=0;cam.pitch=0.16;cam.dist=18;} if(v==='threeq'){cam.yaw=-0.62;cam.pitch=0.36;cam.dist=20;} if(v==='top'){cam.yaw=-0.15;cam.pitch=1.2;cam.dist=21;} draw(); }
 ['cfg-roof','cfg-panels','cfg-orient','cfg-tilt','cfg-battery','cfg-battery-kwh','cfg-sun'].forEach(id=>{ const el=document.getElementById(id); if(el){ el.addEventListener('input',rebuild); el.addEventListener('change',rebuild); } });
 const vw=document.getElementById('cfg-view'); if(vw) vw.addEventListener('change',()=>view(vw.value));
 const rs=document.getElementById('cfg-reset'); if(rs) rs.addEventListener('click',()=>{ const d={'cfg-roof':'gable','cfg-panels':'12','cfg-orient':'portrait','cfg-tilt':'25','cfg-battery':'checked','cfg-sun':'13'}; const r=document.getElementById('cfg-roof'); if(r)r.value='gable'; const p=document.getElementById('cfg-panels'); if(p)p.value=12; const o=document.getElementById('cfg-orient'); if(o)o.value='portrait'; const t=document.getElementById('cfg-tilt'); if(t)t.value=25; const b=document.getElementById('cfg-battery'); if(b)b.checked=true; const s=document.getElementById('cfg-sun'); if(s)s.value=13; if(vw)vw.value='threeq'; view('threeq'); rebuild(); });
 canvas.tabIndex=0; let drag=false,lx=0,ly=0;
 canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*0.009; cam.pitch=Math.max(-0.05,Math.min(1.35,cam.pitch+(e.clientY-ly)*0.008)); lx=e.clientX; ly=e.clientY; draw(); });
 const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
 canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(9,Math.min(38,cam.dist+e.deltaY*0.02)); draw(); },{passive:false});
 canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') cam.yaw-=0.1; else if(e.key==='ArrowRight') cam.yaw+=0.1; else if(e.key==='ArrowUp') cam.pitch=Math.max(-0.05,cam.pitch-0.08); else if(e.key==='ArrowDown') cam.pitch=Math.min(1.35,cam.pitch+0.08); else if(e.key==='+'||e.key==='=') cam.dist=Math.max(9,cam.dist-0.8); else if(e.key==='-') cam.dist=Math.min(38,cam.dist+0.8); else return; e.preventDefault(); draw(); });
 window.addEventListener('resize',()=>draw(),{passive:true});
 view('threeq'); upload(); draw(); rebuild();
 window.__SOLAR3D={get count(){return count;}};
})();

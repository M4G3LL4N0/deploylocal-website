/* Object & Field - original procedural WebGL product studio (Ridge Vase concept).
   Real 3D lathe geometry, camera orbit/zoom, materials, colour, lighting, views. No deps. */
(() => {
  const canvas = document.getElementById('object3d');
  const status = document.getElementById('object3d-status');
  if (!canvas) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const gl = canvas.getContext('webgl', {antialias:true, alpha:false}) || canvas.getContext('experimental-webgl');
  if (!gl) { if(status) status.textContent='WebGL unavailable — showing static fallback.'; canvas.style.display='none'; const fb=document.getElementById('object3d-fallback'); if(fb) fb.style.display='block'; return; }

  const state = { mat:'matte', color:'#b9623d', light:'day', view:'threeq', open:0,
    yaw:-0.55, pitch:0.18, dist:4.6, drag:false, lx:0, ly:0, spin:0 };

  const VS = `attribute vec3 aPos; attribute vec3 aNorm;
    uniform mat4 uMVP; uniform mat4 uModel;
    varying vec3 vN; varying vec3 vP;
    void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; gl_Position=uMVP*vec4(aPos,1.0); }`;
  const FS = `precision mediump float; varying vec3 vN; varying vec3 vP;
    uniform vec3 uCol; uniform vec3 uLight; uniform vec3 uEye; uniform float uSpec; uniform float uGloss; uniform float uAmb;
    void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V);
      float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),uGloss)*uSpec;
      float rim=pow(1.0-max(dot(N,V),0.0),3.0)*0.10;
      vec3 col=uCol*(uAmb+ (1.0-uAmb)*d) + vec3(1.0,0.97,0.92)*s + vec3(1.0)*rim;
      gl_FragColor=vec4(col,1.0); }`;
  function mk(t,src){ const s=gl.createShader(t); gl.shaderSource(s,src); gl.compileShader(s); if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog);
  if(!gl.getProgramParameter(prog,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  gl.useProgram(prog);
  const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm')};
  const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),col:gl.getUniformLocation(prog,'uCol'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye'),spec:gl.getUniformLocation(prog,'uSpec'),gloss:gl.getUniformLocation(prog,'uGloss'),amb:gl.getUniformLocation(prog,'uAmb')};

  function hex(c){ c=c.replace('#',''); return [parseInt(c.slice(0,2),16)/255,parseInt(c.slice(2,4),16)/255,parseInt(c.slice(4,6),16)/255]; }
  function norm(v){ const l=Math.hypot(v[0],v[1],v[2])||1; return [v[0]/l,v[1]/l,v[2]/l]; }
  function cross(a,b){ return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; }
  function sub(a,b){ return [a[0]-b[0],a[1]-b[1],a[2]-b[2]]; }
  // correct 4x4 multiply
  function mul4(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++){ for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } } return o; }
  function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0, 0,t,0,0, 0,0,(f+n)*nf,-1, 0,0,(2*f*n)*nf,0]; }
  function look(eye,ctr,up){ const z=norm(sub(eye,ctr)); const x=norm(cross(up,z)); const y=cross(z,x);
    return [x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0, -(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]), -(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]), -(z[0]*eye[0]+z[1]*eye[1]+z[2]*eye[2]),1]; }
  function ident(){ return [1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]; }

  // Lathe profile [r, y] for a stepped-shoulder sculptural vessel (conceptual)
  const PROFILE=[[0.001,0],[0.42,0],[0.52,0.04],[0.56,0.18],[0.57,0.42],[0.52,0.7],[0.42,0.86],[0.34,0.92],[0.33,1.05],[0.37,1.18],[0.35,1.34],[0.28,1.46],[0.24,1.52]];
  function build(){
    const seg=44, arr=[]; const SEGS=PROFILE.length;
    for(let i=0;i<SEGS-1;i++){
      const [r0,y0]=PROFILE[i], [r1,y1]=PROFILE[i+1];
      const dr=r1-r0, dy=y1-y0;
      for(let s=0;s<seg;s++){
        const a0=s/seg*Math.PI*2, a1=(s+1)/seg*Math.PI*2;
        const c0=Math.cos(a0), s0=Math.sin(a0), c1=Math.cos(a1), s1=Math.sin(a1);
        const p00=[r0*c0,y0,r0*s0], p01=[r0*c1,y0,r0*s1], p10=[r1*c0,y1,r1*s0], p11=[r1*c1,y1,r1*s1];
        // per-vertex normals approximated from profile slope + radial direction
        const n0=norm([dy*c0, -dr, dy*s0]), n1=norm([dy*c1, -dr, dy*s1]);
        const tri=[p00,n0,p10,n1,p11,n1, p00,n0,p11,n1,p01,n1];
        for(let k=0;k<9;k++){ const p=tri[k]; arr.push(p[0],p[1],p[2], p[3],p[4],p[5]); }
      }
    }
    // bottom cap
    for(let s=0;s<seg;s++){
      const a0=s/seg*Math.PI*2, a1=(s+1)/seg*Math.PI*2;
      const c0=Math.cos(a0), s0=Math.sin(a0), c1=Math.cos(a1), s1=Math.sin(a1);
      const pts=[[0,0.001,0],[0.42*c0,0.001,0.42*s0],[0.42*c1,0.001,0.42*s1]];
      for(const p of pts) arr.push(p[0],p[1],p[2], 0,-1,0);
    }
    return new Float32Array(arr);
  }
  function buildFloor(){
    const arr=[]; const c=[0.86,0.83,0.77];
    const p=[[-3,0.001,-3],[3,0.001,-3],[3,0.001,3],[-3,0.001,3]];
    const tri=[p[0],p[1],p[2],p[0],p[2],p[3]];
    for(const q of tri) arr.push(q[0],q[1],q[2], 0,1,0);
    return new Float32Array(arr);
  }
  const buf=gl.createBuffer(); const floorBuf=gl.createBuffer(); let vcount=0;
  function upload(){
    const data=build(); vcount=data.length/6; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,data,gl.DYNAMIC_DRAW);
    gl.bindBuffer(gl.ARRAY_BUFFER,floorBuf); gl.bufferData(gl.ARRAY_BUFFER,buildFloor(),gl.STATIC_DRAW);
  }
  function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)), h=Math.max(260,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){ canvas.width=w; canvas.height=h; } gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
  const COLORS={terracotta:'#b9623d',chalk:'#ece4d4',olive:'#6b7554'};
  function draw(){
    const asp=resize();
    const ev=state.light==='evening'; const bg=ev?[0.13,0.12,0.11]:state.light==='studio'?[0.90,0.89,0.86]:[0.94,0.92,0.88];
    gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK);
    gl.clearColor(bg[0],bg[1],bg[2],1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const yaw=state.yaw, pitch=state.pitch, dist=state.dist;
    const eye=[Math.cos(pitch)*Math.sin(yaw)*dist, 1.05+Math.sin(pitch)*dist, Math.cos(pitch)*Math.cos(yaw)*dist];
    const ctr=[0,0.78,0];
    const mvp=mul4(persp(0.75,asp,0.1,50), look(eye,ctr,[0,1,0]));
    // floor
    gl.useProgram(prog);
    gl.uniformMatrix4fv(U.mvp,false,new Float32Array(mvp)); gl.uniformMatrix4fv(U.model,false,new Float32Array(ident()));
    gl.uniform3fv(U.col, new Float32Array([0.82,0.79,0.73])); gl.uniform3fv(U.light,new Float32Array(ev?[1.5,3,2]:[3.5,5,3.5]));
    gl.uniform3fv(U.eye,new Float32Array(eye)); gl.uniform1f(U.spec,0.02); gl.uniform1f(U.gloss,68); gl.uniform1f(U.amb,0.45);
    gl.bindBuffer(gl.ARRAY_BUFFER,floorBuf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,24,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.norm);
    gl.drawArrays(gl.TRIANGLES,0,6);
    // vase
    const c=hex(COLORS[state.color]||'#b9623d'); let spec=0.18, gloss=24; if(state.mat==='satin'){spec=0.34;gloss=48;} if(state.mat==='gloss'){spec=0.62;gloss=96;}
    if(ev){ spec*=0.6; }
    gl.uniform3fv(U.col,new Float32Array(c)); gl.uniform1f(U.spec,spec); gl.uniform1f(U.gloss,gloss); gl.uniform1f(U.amb, ev?0.22:0.34);
    gl.uniform3fv(U.light,new Float32Array(ev?[1.5,2.8,2.2]:state.light==='studio'?[2.0,4.5,4.5]:[3.5,5,3.5]));
    gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,24,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.norm);
    gl.drawArrays(gl.TRIANGLES,0,vcount);
  }
  function view(v){ if(v==='front'){ state.yaw=0; state.pitch=0.12; state.dist=4.4; } if(v==='threeq'){ state.yaw=-0.58; state.pitch=0.2; state.dist=4.7; } if(v==='detail'){ state.yaw=-0.4; state.pitch=0.06; state.dist=3.0; } if(v==='top'){ state.yaw=-0.2; state.pitch=0.75; state.dist=5.0; } }
  const bind=(id,ev,fn)=>{ const el=document.getElementById(id); if(el) el.addEventListener(ev,fn); };
  bind('o-material','change',e=>{ state.mat=e.target.value; draw(); });
  bind('o-color','change',e=>{ state.color=e.target.value; draw(); });
  bind('o-light','change',e=>{ state.light=e.target.value; draw(); });
  bind('o-view','change',e=>{ state.view=e.target.value; view(state.view); draw(); });
  bind('o-open','input',e=>{ state.open=Number(e.target.value)/100; draw(); });
  bind('o-reset','click',()=>{ state.mat='matte'; state.color='terracotta'; state.light='day'; state.view='threeq'; state.open=0; ['o-material','o-color','o-light'].forEach(id=>{const el=document.getElementById(id); if(el) el.value={ 'o-material':'matte','o-color':'terracotta','o-light':'day'}[id];}); const op=document.getElementById('o-open'); if(op) op.value=0; const ov=document.getElementById('o-view'); if(ov) ov.value='threeq'; view('threeq'); upload(); draw(); });

  canvas.tabIndex=0;
  canvas.addEventListener('pointerdown',e=>{ state.drag=true; state.lx=e.clientX; state.ly=e.clientY; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove',e=>{ if(!state.drag) return; const dx=e.clientX-state.lx, dy=e.clientY-state.ly; state.lx=e.clientX; state.ly=e.clientY; state.yaw-=dx*0.01; state.pitch=Math.max(-0.15,Math.min(1.1,state.pitch+dy*0.01)); draw(); });
  const endDrag=()=>{ state.drag=false; }; canvas.addEventListener('pointerup',endDrag); canvas.addEventListener('pointercancel',endDrag);
  canvas.addEventListener('wheel',e=>{ e.preventDefault(); state.dist=Math.max(2.6,Math.min(9,state.dist+e.deltaY*0.01)); draw(); },{passive:false});
  canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') state.yaw-=0.08; else if(e.key==='ArrowRight') state.yaw+=0.08; else if(e.key==='ArrowUp') state.pitch=Math.min(1.1,state.pitch+0.06); else if(e.key==='ArrowDown') state.pitch=Math.max(-0.15,state.pitch-0.06); else if(e.key==='+'||e.key==='=') state.dist=Math.max(2.6,state.dist-0.25); else if(e.key==='-') state.dist=Math.min(9,state.dist+0.25); else return; e.preventDefault(); draw(); });
  window.addEventListener('resize',draw,{passive:true});
  view('threeq'); upload(); draw();
  if(status) status.textContent='Interactive 3D study loaded (original procedural lathe geometry). Drag to orbit, scroll/pinch to zoom, arrow keys adjust view.';
})();

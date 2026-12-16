/* Formline Garage Systems - original lightweight WebGL door configurator (concept study).
   Real 3D geometry, no external deps. Static fallback remains in HTML if WebGL unavailable. */
(() => {
  const canvas = document.getElementById('door3d');
  const status = document.getElementById('door3d-status');
  if (!canvas) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const state = {
    style: 'flush', // flush | raised | slat | glass
    color: '#d8d2c8',
    material: 'painted',
    windows: 'none', // none | top | grid | full
    width: 'double', // single | double
    open: 0, // 0..1
    view: 'front',
    light: 'day',
    yaw: -0.55, pitch: 0.28, dist: 7.2, dragging:false, lastX:0,lastY:0,
  };

  function setStatus(msg){ if(status) status.textContent = msg; }

  const gl = canvas.getContext('webgl', {antialias:true, alpha:false}) || canvas.getContext('experimental-webgl');
  if (!gl) { setStatus('WebGL unavailable — showing static fallback.'); canvas.style.display='none'; const fb=document.getElementById('door3d-fallback'); if(fb) fb.style.display='block'; return; }

  const VSH = `
    attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol;
    uniform mat4 uMVP; uniform mat4 uModel;
    varying vec3 vNorm; varying vec3 vCol; varying vec3 vPos;
    void main(){ vec4 wp = uModel * vec4(aPos,1.0); vPos = wp.xyz; vNorm = mat3(uModel)*aNorm; vCol=aCol; gl_Position = uMVP*vec4(aPos,1.0); }
  `;
  const FSH = `
    precision mediump float; varying vec3 vNorm; varying vec3 vCol; varying vec3 vPos;
    uniform vec3 uLight; uniform vec3 uEye; uniform float uAlpha;
    void main(){
      vec3 N = normalize(vNorm); vec3 L = normalize(uLight - vPos); vec3 V = normalize(uEye - vPos); vec3 H = normalize(L+V);
      float diff = max(dot(N,L),0.0); float spec = pow(max(dot(N,H),0.0), 28.0);
      vec3 col = vCol*(0.28 + 0.72*diff) + vec3(1.0)*spec*0.18;
      gl_FragColor = vec4(col, uAlpha);
    }
  `;
  function sh(type,src){ const s=gl.createShader(type); gl.shaderSource(s,src); gl.compileShader(s); if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  const prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER,VSH)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER,FSH)); gl.linkProgram(prog);
  if(!gl.getProgramParameter(prog,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  gl.useProgram(prog);
  const loc = {pos:gl.getAttribLocation(prog,'aPos'), norm:gl.getAttribLocation(prog,'aNorm'), col:gl.getAttribLocation(prog,'aCol'),
    mvp:gl.getUniformLocation(prog,'uMVP'), model:gl.getUniformLocation(prog,'uModel'), light:gl.getUniformLocation(prog,'uLight'), eye:gl.getUniformLocation(prog,'uEye'), alpha:gl.getUniformLocation(prog,'uAlpha')};

  function hex(c){ c=c.replace('#',''); return [parseInt(c.slice(0,2),16)/255,parseInt(c.slice(2,4),16)/255,parseInt(c.slice(4,6),16)/255]; }
  function mulColor(c,f){ return [c[0]*f,c[1]*f,c[2]*f]; }
  function v(x,y,z){return [x,y,z];}
  function sub(a,b){return [a[0]-b[0],a[1]-b[1],a[2]-b[2]];}
  function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
  function norm(a){const l=Math.hypot(a[0],a[1],a[2])||1; return [a[0]/l,a[1]/l,a[2]/l];}
  function addQuad(arr,p0,p1,p2,p3,color){
    const n = norm(cross(sub(p1,p0), sub(p2,p0)));
    const pts=[p0,p1,p2,p0,p2,p3];
    for(const p of pts){ arr.push(p[0],p[1],p[2], n[0],n[1],n[2], color[0],color[1],color[2]); }
  }
  function addBox(arr,cx,cy,cz,sx,sy,sz,color){
    const x=sx/2,y=sy/2,z=sz/2;
    const p=[v(cx-x,cy-y,cz-z),v(cx+x,cy-y,cz-z),v(cx+x,cy+y,cz-z),v(cx-x,cy+y,cz-z),v(cx-x,cy-y,cz+z),v(cx+x,cy-y,cz+z),v(cx+x,cy+y,cz+z),v(cx-x,cy+y,cz+z)];
    const f=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[3,2,6,7],[4,5,1,0]];
    for(const [a,b,c,d] of f) addQuad(arr,p[a],p[b],p[c],p[d],color);
  }

  function build(){
    const arr=[];
    const base = hex(state.color);
    const frame = mulColor(base, 0.28);
    const facade = state.light==='night' ? [0.22,0.22,0.24] : [0.86,0.84,0.80];
    const trim = [0.35,0.35,0.36];
    const glass = [0.65,0.78,0.88];
    const dark = mulColor(base,0.78);
    const w = state.width==='double' ? 2.6 : 1.7;
    const h = 2.2;
    const panels = 4;
    const ph = h/panels;
    const open = state.open;
    // facade wall
    addBox(arr,0,1.5,-0.2,6.2,3.4,0.2,facade);
    // opening frame
    addBox(arr,-(w/2+0.12),1.1,0.05,0.12,2.5,0.25,trim);
    addBox(arr,(w/2+0.12),1.1,0.05,0.12,2.5,0.25,trim);
    addBox(arr,0,h+0.12,0.05,w+0.36,0.12,0.25,trim);
    // ground
    addBox(arr,0,-0.06,1.2,6.2,0.12,3.2,[0.52,0.52,0.5]);
    // driveway strip
    addBox(arr,0,-0.01,1.2,w+1.2,0.02,2.8,[0.62,0.62,0.6]);
    // panels
    for(let i=0;i<panels;i++){
      const y0 = i*ph;
      const y1 = y0+ph;
      // opening motion: panels slide up and back along a simple curve
      const t = open;
      const lift = t * h * 0.95;
      const py = (y0+y1)/2 + lift - Math.min(lift, y0) * 0.0;
      // simplified: whole door lifts and tilts slightly back
      const panelLift = t * (h - ph*i*0.15);
      const zOff = t * (0.2 + i*0.18);
      const tilt = t * 0.55;
      const cy = (y0+y1)/2 + panelLift*0.55;
      const cz = 0.12 - zOff*0.3;
      // panel body
      const col = (i%2===0)?base:dark;
      addBox(arr,0,cy,cz,w-0.06,ph-0.04,0.08,col);
      // style detailing
      if(state.style==='raised'){
        addBox(arr,0,cy,cz+0.05,(w-0.3),ph-0.18,0.02,mulColor(base,0.9));
      } else if(state.style==='slat'){
        for(let s=0;s<4;s++){
          const sy = (y0+0.08) + s*((ph-0.16)/4) + ((ph-0.16)/8) + panelLift*0.55;
          addBox(arr,0,sy,cz+0.045,w-0.2,0.04,0.015,mulColor(base,0.88));
        }
      } else if(state.style==='flush'){
        addBox(arr,0,cy,cz+0.045,w-0.16,ph-0.18,0.01,mulColor(base,0.96));
      }
      // windows
      const isTop = (i===panels-1);
      const win = (state.windows==='top' && isTop) || (state.windows==='grid' && (isTop || i===panels-2)) || (state.windows==='full');
      if(win && state.style!=='glass'){
        const cols = state.width==='double' ? 4 : 2;
        for(let c=0;c<cols;c++){
          const gx = - (w-0.5)/2 + (c+0.5)*((w-0.5)/cols);
          addBox(arr,gx,cy,cz+0.055,(w-0.8)/cols - 0.08, ph-0.22, 0.015, glass);
        }
      } else if(state.style==='glass'){
        addBox(arr,0,cy,cz+0.03,w-0.2,ph-0.16,0.02, glass);
        addBox(arr,0,cy,cz+0.055,w-0.2,0.03,0.01, trim);
      }
    }
    // simple top light
    addBox(arr,0,2.75,0.4,0.8,0.12,0.2,[1.0,0.96,0.85]);
    return new Float32Array(arr);
  }

  let buf = gl.createBuffer();
  let count = 0;
  function rebuild(){
    const data = build();
    count = data.length/9;
    gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, data, gl.DYNAMIC_DRAW);
  }

  function perspective(fovy, aspect, near, far){
    const f=1/Math.tan(fovy/2), nf=1/(near-far);
    return [f/aspect,0,0,0, 0,f,0,0, 0,0,(far+near)*nf,-1, 0,0,(2*far*near)*nf,0];
  }
  function lookAt(eye,center,up){
    let z=norm(sub(eye,center)); let x=norm(cross(up,z)); let y=cross(z,x);
    return [x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0, -(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]), -(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]), -(z[0]*eye[0]+z[1]*eye[1]+z[2]*eye[2]),1];
  }
  function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<4;r++) for(let c=0;c<4;c++) for(let k=0;k<4;k++) o[c*4+r]+=a[k*4+r]*b[c*4+k]; return o; }
  function ident(){ return [1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]; }

  function resize(){
    const dpr=Math.min(window.devicePixelRatio||1,2);
    const r=canvas.getBoundingClientRect();
    const w=Math.max(320, Math.floor(r.width*dpr));
    const h=Math.max(240, Math.floor(r.height*dpr));
    if(canvas.width!==w||canvas.height!==h){ canvas.width=w; canvas.height=h; }
    gl.viewport(0,0,canvas.width,canvas.height);
    return canvas.width/canvas.height;
  }

  function draw(){
    const aspect=resize();
    gl.enable(gl.DEPTH_TEST); gl.clearColor(state.light==='night'?0.10:0.93, state.light==='night'?0.11:0.91, state.light==='night'?0.13:0.88, 1);
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const yaw=state.yaw, pitch=state.pitch, dist=state.dist;
    const eye=[Math.cos(pitch)*Math.sin(yaw)*dist, 1.2 + Math.sin(pitch)*dist, Math.cos(pitch)*Math.cos(yaw)*dist];
    const center=[0,1.1,0];
    const proj=perspective(0.8, aspect, 0.1, 50);
    const view=lookAt(eye,center,[0,1,0]);
    const mvp=mul(proj,view);
    gl.uniformMatrix4fv(loc.mvp,false,new Float32Array(mvp));
    gl.uniformMatrix4fv(loc.model,false,new Float32Array(ident()));
    gl.uniform3fv(loc.light, state.light==='night' ? [2,4,3] : [4,5,4]);
    gl.uniform3fv(loc.eye, new Float32Array(eye));
    gl.uniform1f(loc.alpha, 1.0);
    gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.vertexAttribPointer(loc.pos,3,gl.FLOAT,false,36,0); gl.enableVertexAttribArray(loc.pos);
    gl.vertexAttribPointer(loc.norm,3,gl.FLOAT,false,36,12); gl.enableVertexAttribArray(loc.norm);
    gl.vertexAttribPointer(loc.col,3,gl.FLOAT,false,36,24); gl.enableVertexAttribArray(loc.col);
    gl.drawArrays(gl.TRIANGLES,0,count);
  }

  function applyView(name){
    if(name==='front'){ state.yaw=-0.15; state.pitch=0.18; state.dist=7.0; }
    if(name==='threeq'){ state.yaw=-0.65; state.pitch=0.28; state.dist=7.2; }
    if(name==='detail'){ state.yaw=-0.35; state.pitch=0.12; state.dist=4.8; }
    if(name==='top'){ state.yaw=-0.2; state.pitch=0.75; state.dist=7.5; }
  }

  function syncAndRender(){ rebuild(); draw(); }

  // controls
  function bind(id, ev, fn){ const el=document.getElementById(id); if(el) el.addEventListener(ev,fn); }
  bind('cfg-style','change',e=>{ state.style=e.target.value; syncAndRender(); });
  bind('cfg-material','change',e=>{ state.material=e.target.value; if(state.material==='timber') state.color='#a57a52'; if(state.material==='aluminum') state.color='#b8bcc2'; if(state.material==='painted') state.color='#d8d2c8'; const c=document.getElementById('cfg-color'); if(c) c.value=state.color; syncAndRender(); });
  bind('cfg-color','input',e=>{ state.color=e.target.value; syncAndRender(); });
  bind('cfg-windows','change',e=>{ state.windows=e.target.value; syncAndRender(); });
  bind('cfg-width','change',e=>{ state.width=e.target.value; syncAndRender(); });
  bind('cfg-light','change',e=>{ state.light=e.target.value; syncAndRender(); });
  bind('cfg-open','input',e=>{ state.open=Number(e.target.value)/100; syncAndRender(); });
  bind('cfg-view','change',e=>{ state.view=e.target.value; applyView(state.view); syncAndRender(); });
  bind('cfg-reset','click',()=>{ state.style='flush'; state.material='painted'; state.color='#d8d2c8'; state.windows='none'; state.width='double'; state.open=0; state.light='day'; state.view='threeq'; applyView('threeq');
    ['cfg-style','cfg-material','cfg-color','cfg-windows','cfg-width','cfg-light','cfg-open','cfg-view'].forEach(id=>{ const el=document.getElementById(id); if(!el) return; if(id==='cfg-color') el.value=state.color; else if(id==='cfg-open') el.value=0; else if(id==='cfg-view') el.value='threeq'; else if(id==='cfg-style') el.value='flush'; else if(id==='cfg-material') el.value='painted'; else if(id==='cfg-windows') el.value='none'; else if(id==='cfg-width') el.value='double'; else if(id==='cfg-light') el.value='day'; });
    syncAndRender(); });

  // pointer orbit
  canvas.addEventListener('pointerdown', e=>{ state.dragging=true; state.lastX=e.clientX; state.lastY=e.clientY; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e=>{ if(!state.dragging) return; const dx=e.clientX-state.lastX, dy=e.clientY-state.lastY; state.lastX=e.clientX; state.lastY=e.clientY; state.yaw -= dx*0.01; state.pitch = Math.max(-0.2, Math.min(1.1, state.pitch + dy*0.01)); draw(); });
  canvas.addEventListener('pointerup', ()=>{ state.dragging=false; });
  canvas.addEventListener('wheel', e=>{ e.preventDefault(); state.dist = Math.max(4, Math.min(12, state.dist + e.deltaY*0.01)); draw(); }, {passive:false});

  // keyboard
  canvas.tabIndex=0;
  canvas.addEventListener('keydown', e=>{
    if(e.key==='ArrowLeft') state.yaw -= 0.08;
    else if(e.key==='ArrowRight') state.yaw += 0.08;
    else if(e.key==='ArrowUp') state.pitch = Math.min(1.1,state.pitch+0.06);
    else if(e.key==='ArrowDown') state.pitch = Math.max(-0.2,state.pitch-0.06);
    else if(e.key==='+'||e.key==='=') state.dist=Math.max(4,state.dist-0.3);
    else if(e.key==='-') state.dist=Math.min(12,state.dist+0.3);
    else return;
    e.preventDefault(); draw();
  });

  window.addEventListener('resize', ()=>{ draw(); });
  applyView('threeq');
  rebuild(); draw();
  setStatus('Interactive 3D study loaded (original procedural geometry). Drag to orbit, scroll/pinch to zoom, arrow keys to adjust view.');
})();

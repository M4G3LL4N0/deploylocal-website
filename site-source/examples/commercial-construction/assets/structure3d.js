/* Stratum Construction Group — original conceptual WebGL construction progression + assembly explorer. No deps, conceptual geometry only (not BIM/engineering). */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const PHASES=['Site preparation','Foundation representation','Structural framework','Floor & roof assembly','Building envelope','Interior spatial development','Conceptual building completion'];
  function init(canvasId,statusId,fallbackId){
    const canvas=document.getElementById(canvasId), status=document.getElementById(statusId);
    if(!canvas) return null;
    const gl=canvas.getContext('webgl',{antialias:true,alpha:false})||canvas.getContext('experimental-webgl');
    if(!gl){ if(status) status.textContent='WebGL unavailable — static fallback shown.'; canvas.style.display='none'; const fb=document.getElementById(fallbackId); if(fb) fb.style.display='block'; return null; }
    const VS=`attribute vec3 aPos; attribute vec3 aNorm; attribute vec3 aCol; uniform mat4 uMVP; uniform mat4 uModel; varying vec3 vN; varying vec3 vC; varying vec3 vP;
      void main(){ vec4 wp=uModel*vec4(aPos,1.0); vP=wp.xyz; vN=mat3(uModel)*aNorm; vC=aCol; gl_Position=uMVP*vec4(aPos,1.0); }`;
    const FS=`precision mediump float; varying vec3 vN; varying vec3 vC; varying vec3 vP; uniform vec3 uLight; uniform vec3 uEye;
      void main(){ vec3 N=normalize(vN); vec3 L=normalize(uLight-vP); vec3 V=normalize(uEye-vP); vec3 H=normalize(L+V); float d=max(dot(N,L),0.0); float s=pow(max(dot(N,H),0.0),24.0);
        vec3 col=vC*(0.30+0.70*d)+vec3(1.0)*s*0.14+pow(1.0-max(dot(N,V),0.0),3.0)*vec3(0.08); gl_FragColor=vec4(col,1.0); }`;
    const mk=(t,src)=>{ const s=gl.createShader(t); gl.shaderSource(s,src); gl.compileShader(s); if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const prog=gl.createProgram(); gl.attachShader(prog,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(prog,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(prog); if(!gl.getProgramParameter(prog,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
    gl.useProgram(prog); const A={pos:gl.getAttribLocation(prog,'aPos'),norm:gl.getAttribLocation(prog,'aNorm'),col:gl.getAttribLocation(prog,'aCol')};
    const U={mvp:gl.getUniformLocation(prog,'uMVP'),model:gl.getUniformLocation(prog,'uModel'),light:gl.getUniformLocation(prog,'uLight'),eye:gl.getUniformLocation(prog,'uEye')};
    const buf=gl.createBuffer(); let count=0;
    function addBox(arr,cx,cy,cz,sx,sy,sz,color){
      const x=sx/2,y=sy/2,z=sz/2; const p=[[cx-x,cy-y,cz-z],[cx+x,cy-y,cz-z],[cx+x,cy+y,cz-z],[cx-x,cy+y,cz-z],[cx-x,cy-y,cz+z],[cx+x,cy-y,cz+z],[cx+x,cy+y,cz+z],[cx-x,cy+y,cz+z]];
      const faces=[[0,3,2,1],[5,6,7,4],[4,7,3,0],[1,2,6,5],[3,7,6,2],[4,0,1,5]];
      for(const [a,b,c,d] of faces){ const pts=[p[a],p[b],p[c],p[a],p[c],p[d]]; for(const v of pts) arr.push(v[0],v[1],v[2], color[0],color[1],color[2]); }
    }
    function addPlane(arr,y,size,z,color){ addBox(arr,0,y,z,size,0.04,size,color); }
    // shared conceptual building geometry definitions
    const C={ground:[0.20,0.21,0.19], site:[0.72,0.69,0.60], foundation:[0.50,0.50,0.46], column:[0.70,0.69,0.64], beam:[0.82,0.62,0.16], floor:[0.62,0.61,0.56], roof:[0.80,0.79,0.74], env:[0.33,0.35,0.34], glass:[0.48,0.64,0.72], interior:[0.88,0.86,0.78], yellow:[0.94,0.70,0.14]};
    let state={phase:0,explode:0,layer:'all',highlight:'none',structure:true,envelope:true,interior:true};
    function build(){
      const out=[]; const isExplore=canvasId==='struct3d'; const phase=isExplore?6:state.phase; const ex=(isExplore?state.explode:0)/100;
      const add=(part,fn)=>{ if(isExplore && state.layer!=='all'){ if(state.layer==='structure'&&!['columns','beams','floors','roof'].includes(part)) return; if(state.layer==='envelope'&&part!=='envelope') return; if(state.layer==='interior'&&part!=='interior') return; if(state.layer==='foundation'&&!['site','foundation'].includes(part)) return; } const hi=(isExplore&&state.highlight===part); const col=hi?C.yellow:null; fn((c)=>col||c); };
      const sh=(part)=>{ if(!ex) return 0; const map={site:0,foundation:0.1,columns:0.35,beams:0.7,floors:0.55,roof:1.1,envelope:0.9,interior:0.4}; return map[part]||0; };
      // site plate always
      add('site',(C0)=>{ addBox(out,0,-0.15,0,18,0.25,12,C0(C.site)); });
      if(phase>=1) add('foundation',(C0)=>{ const o=sh('foundation'); addBox(out,0,0+o,0,12,0.35,8,C0(C.foundation)); addBox(out,-4.5,0.25+o,-2.8,1.4,0.5,1.4,C0(C.foundation)); addBox(out,4.5,0.25+o,-2.8,1.4,0.5,1.4,C0(C.foundation)); });
      if(phase>=2 && (!isExplore || state.layer!=='envelope' && state.layer!=='interior' && state.layer!=='foundation')){
        if((isExplore? (state.layer==='all'||state.layer==='structure') : state.structure)){
          add('columns',(C0)=>{ const o=sh('columns'); [[-5,-3],[0,-3],[5,-3],[-5,0],[0,0],[5,0],[-5,3],[0,3],[5,3]].forEach(([x,z])=>addBox(out,x,1.9+o,z,0.35,3.2,0.35,C0(C.column))); });
          add('beams',(C0)=>{ const o=sh('beams'); [-3,0,3].forEach(z=>{ addBox(out,0,3.55+o,z,10.6,0.30,0.30,C0(C.beam)); }); [-5,0,5].forEach(x=>{ addBox(out,x,3.55+o,0,0.30,0.30,6.6,C0(C.beam)); }); });
        }
      }
      if(phase>=3){
        add('floors',(C0)=>{ const o=sh('floors'); addBox(out,0,3.8+o,0,10.4,0.22,6.4,C0(C.floor)); if(phase>=5||isExplore) addBox(out,0,7.1+o,0,10.4,0.22,6.4,C0(C.floor)); });
        add('roof',(C0)=>{ const o=sh('roof'); addBox(out,0,7.4+o,0,10.8,0.25,6.8,C0(C.roof)); addBox(out,0,7.85+o,-3.35,10.8,0.5,0.25,C0(C.roof)); addBox(out,0,7.85+o,3.35,10.8,0.5,0.25,C0(C.roof)); if(phase>=6||isExplore){ addBox(out,0,7.7+o,-4.6,4.2,0.12,1.6,C0(C.yellow)); } });
      }
      if(phase>=4){
        if((isExplore? (state.layer==='all'||state.layer==='envelope') : state.envelope)){
          add('envelope',(C0)=>{ const o=sh('envelope'); addBox(out,-5.15,3.8+o,0,0.18,3.2,6.4,C0(C.env)); addBox(out,5.15,3.8+o,0,0.18,3.2,6.4,C0(C.env)); addBox(out,0,3.8+o,-3.15,10.3,3.2,0.16,C0(C.env)); addBox(out,0,3.8+o,3.15,10.3,3.2,0.16,C0(C.env));
            // glazing bands + entrance
            addBox(out,-5.26,3.8+o,-0.8,0.05,2.2,4.2,C0(C.glass)); addBox(out,0,3.4+o,3.26,6.5,2.4,0.05,C0(C.glass)); addBox(out,0,1.9+o,3.26,2.6,2.6,0.06,C0(C.glass));
            if(phase>=5||isExplore){ addBox(out,0,7.3+o,3.28,10.1,1.1,0.16,C0(C.env)); addBox(out,0,0.15+o,3.9,6,0.12,1.2,C0(C.yellow)); }
          });
        }
      }
      if(phase>=5){
        if((isExplore? (state.layer==='all'||state.layer==='interior') : state.interior)){
          add('interior',(C0)=>{ const o=sh('interior'); addBox(out,-2.6,1.1+o,0.5,0.2,1.9,4.6,C0(C.interior)); addBox(out,1.8,1.1+o,-0.8,0.2,1.9,3.2,C0(C.interior)); addBox(out,3.4,1.1+o,1.6,2.6,1.9,1.6,C0(C.interior)); addBox(out,3.4,1.1+o,-1.2,2.6,1.9,1.6,C0(C.interior)); addBox(out,0,5.3+o,0,4.6,0.25,0.25,C0(C.yellow)); });
        }
      }
      if(phase>=6){ add('site',(C0)=>{ addBox(out,0,0.02,4.2,16,0.06,3.2,C0(C.ground)); }); }
      return new Float32Array(out);
    }
    function upload(){ const data=build(); count=data.length/6; gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,data,gl.DYNAMIC_DRAW); }
    function mul(a,b){ const o=new Array(16).fill(0); for(let r=0;r<0;r++){} for(let r=0;r<4;r++) for(let c=0;c<4;c++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+r]*b[c*4+k]; o[c*4+r]=s; } return o; }
    function persp(fov,asp,n,f){ const t=1/Math.tan(fov/2), nf=1/(n-f); return [t/asp,0,0,0,0,t,0,0,0,0,(f+n)*nf,-1,0,0,2*f*n*nf,0]; }
    function look(eye,ctr){ const z=[eye[0]-ctr[0],eye[1]-ctr[1],eye[2]-ctr[2]]; const zl=Math.hypot(...z); const zn=z.map(v=>v/zl); let x=[zn[2],0,-zn[0]]; const xl=Math.hypot(...x)||1; x=x.map(v=>v/xl); const y=[zn[1]*x[2]-zn[2]*x[1],zn[2]*x[0]-zn[0]*x[2],zn[0]*x[1]-zn[1]*x[0]]; return [x[0],x[1],x[2],0,y[0],y[1],y[2],0,zn[0],zn[1],zn[2],0,0,0,0,1].map((v,i)=>i%4===3?0:i%4===0?v:0).length? (()=>{ const m=[x[0],y[0],zn[0],0,x[1],y[1],zn[1],0,x[2],y[2],zn[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(zn[0]*eye[0]+zn[1]*eye[1]+zn[2]*eye[2]),1]; return m; })() : []; }
    const cam={yaw:-0.68,pitch:0.32,dist:23};
    function resize(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=canvas.getBoundingClientRect(); const w=Math.max(320,Math.floor(r.width*dpr)),h=Math.max(220,Math.floor(r.height*dpr)); if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;} gl.viewport(0,0,canvas.width,canvas.height); return canvas.width/canvas.height; }
    function draw(){
      const asp=resize(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK); gl.clearColor(0.145,0.15,0.14,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
      const eye=[Math.cos(cam.pitch)*Math.sin(cam.yaw)*cam.dist, 5+Math.sin(cam.pitch)*cam.dist, Math.cos(cam.pitch)*Math.cos(cam.yaw)*cam.dist]; const ctr=[0,3.2,0];
      const vp=mul(persp(0.72,asp,0.1,120),look(eye,ctr));
      gl.useProgram(prog); gl.uniformMatrix4fv(U.mvp,false,new Float32Array(vp)); gl.uniformMatrix4fv(U.model,false,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1])); gl.uniform3fv(U.light,new Float32Array([12,18,10])); gl.uniform3fv(U.eye,new Float32Array(eye));
      gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.vertexAttribPointer(A.pos,3,gl.FLOAT,false,24,0); gl.enableVertexAttribArray(A.pos); gl.vertexAttribPointer(A.norm,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.norm); gl.vertexAttribPointer(A.col,3,gl.FLOAT,false,24,12); gl.enableVertexAttribArray(A.col);
      gl.drawArrays(gl.TRIANGLES,0,count);
    }
    function rebuild(){ upload(); draw(); }
    function setView(v){ if(v==='front'){cam.yaw=0;cam.pitch=0.18;cam.dist=21;} if(v==='threeq'){cam.yaw=-0.68;cam.pitch=0.32;cam.dist=23;} if(v==='top'){cam.yaw=0;cam.pitch=1.25;cam.dist=25;} draw(); }
    canvas.tabIndex=0; let drag=false,lx=0,ly=0;
    canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.setPointerCapture(e.pointerId);});
    canvas.addEventListener('pointermove',e=>{ if(!drag) return; cam.yaw-=(e.clientX-lx)*0.009; cam.pitch=Math.max(-0.1,Math.min(1.35,cam.pitch+(e.clientY-ly)*0.008)); lx=e.clientX; ly=e.clientY; draw(); });
    const end=()=>{drag=false;}; canvas.addEventListener('pointerup',end); canvas.addEventListener('pointercancel',end);
    canvas.addEventListener('wheel',e=>{ e.preventDefault(); cam.dist=Math.max(12,Math.min(38,cam.dist+e.deltaY*0.02)); draw(); },{passive:false});
    canvas.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') cam.yaw-=0.1; else if(e.key==='ArrowRight') cam.yaw+=0.1; else if(e.key==='ArrowUp') cam.pitch=Math.max(-0.1,cam.pitch-0.08); else if(e.key==='ArrowDown') cam.pitch=Math.min(1.35,cam.pitch+0.08); else if(e.key==='+'||e.key==='=') cam.dist=Math.max(12,cam.dist-0.8); else if(e.key==='-') cam.dist=Math.min(38,cam.dist+0.8); else return; e.preventDefault(); draw(); });
    window.addEventListener('resize',()=>draw(),{passive:true});
    upload(); draw(); return {state,rebuild,draw,setView,get count(){return count;}};
  }

  // ---- Progression page ----
  const bld=init('bld3d','bld3d-status','bld3d-fallback');
  const phaseEl=document.getElementById('pr-phase'), lbl=document.getElementById('pr-label'), playBtn=document.getElementById('pr-play');
  if(bld && phaseEl){
    let timer=null;
    function apply(){ bld.state.phase=Number(phaseEl.value); if(lbl) lbl.textContent=(bld.state.phase+1)+' · '+PHASES[bld.state.phase]; bld.rebuild(); if(document.getElementById('bld3d-status')) document.getElementById('bld3d-status').textContent='Conceptual 3D progression loaded — phase '+(bld.state.phase+1)+' of 7 ('+PHASES[bld.state.phase]+'). Geometry rebuilt; illustrative only, not BIM.'; }
    phaseEl.addEventListener('input',apply);
    function stop(){ if(timer){ clearInterval(timer); timer=null; if(playBtn) playBtn.textContent='Play sequence'; } }
    if(playBtn) playBtn.addEventListener('click',()=>{ if(timer){ stop(); return; } if(reduce){ bld.state.phase=Math.min(6,bld.state.phase+1); phaseEl.value=bld.state.phase; apply(); return; } playBtn.textContent='Pause'; timer=setInterval(()=>{ bld.state.phase=(bld.state.phase+1)%7; phaseEl.value=bld.state.phase; apply(); },750); });
    const rs=document.getElementById('pr-reset'); if(rs) rs.addEventListener('click',()=>{ stop(); phaseEl.value=0; ['pr-struct','pr-env','pr-int'].forEach(id=>{const el=document.getElementById(id); if(el) el.checked=true;}); bld.state.structure=true;bld.state.envelope=true;bld.state.interior=true; bld.setView('threeq'); apply(); });
    const pv=document.getElementById('pr-view'); if(pv) pv.addEventListener('change',()=>bld.setView(pv.value));
    ['pr-struct','pr-env','pr-int'].forEach((id,i)=>{ const el=document.getElementById(id); if(el) el.addEventListener('change',()=>{ const k=['structure','envelope','interior'][i]; bld.state[k]=el.checked; bld.rebuild(); }); });
    if('IntersectionObserver' in window){ new IntersectionObserver((es)=>{ es.forEach(e=>{ if(!e.isIntersecting) stop(); }); },{threshold:0.01}).observe(document.getElementById('bld3d')); }
    apply();
  }
  // ---- Structure explorer ----
  const st=init('struct3d','struct3d-status','struct3d-fallback');
  if(st){
    const layer=document.getElementById('ex-layer'), ex=document.getElementById('ex-explode'), hi=document.getElementById('ex-highlight'), info=document.getElementById('ex-info'), rs=document.getElementById('ex-reset'), sv=document.getElementById('ex-view');
    const DESC={all:'All conceptual layers visible. Select a layer filter, exploded slider, or part to inspect relationships.',structure:'Structure only: columns, beams, floor assemblies, and roof deck (conceptual).',envelope:'Exterior envelope: illustrative wall panels, glazing bands, and entrance canopy.',interior:'Interior zones: conceptual partitions, core blocks, and overhead distribution.',foundation:'Site and foundation representation: slab and isolated pad concepts.',foundation2:'',none:'All layers visible. Use the controls to explore conceptual relationships.',columns:'Columns: illustrative vertical supports on a repeated grid. Not engineered sizes or load paths.',beams:'Beams: illustrative horizontal members tying columns. No structural calculations.',floors:'Floor assemblies: conceptual slab plates.',roof:'Roof: illustrative deck and parapet edges plus entrance canopy concept.',envelope:'Envelope: conceptual wall and glazing representation.',interior:'Interior zones: conceptual partitions and core volumes.'};
    function apply(){ st.state.layer=layer?layer.value:'all'; st.state.explode=ex?Number(ex.value):0; st.state.highlight=hi?hi.value:'none'; st.rebuild(); if(info) info.textContent = st.state.highlight!=='none' ? (DESC[st.state.highlight]||DESC.all) : (DESC[st.state.layer]||DESC.all); if(document.getElementById('struct3d-status')) document.getElementById('struct3d-status').textContent='Conceptual assembly explorer loaded — exploded '+(st.state.explode||0)+'%. Not an engineered structure.'; }
    [layer,ex,hi].forEach(el=>{ if(el) el.addEventListener('input',apply); if(el) el.addEventListener('change',apply); });
    if(rs) rs.addEventListener('click',()=>{ if(layer) layer.value='all'; if(ex) ex.value=0; if(hi) hi.value='none'; st.setView('threeq'); apply(); });
    if(sv) sv.addEventListener('change',()=>st.setView(sv.value));
    // add a view select dynamically? keep reset orbit only
    apply();
  }
  window.__STRATUM3D={get counts(){ return {progression:bld?bld.count:0,structure:st?st.count:0}; }};
})();

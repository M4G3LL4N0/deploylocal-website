/* AtriumGL — original procedural pavilion viewer. Zero dependencies, raw WebGL.
 * Geometry is generated in code (no downloads). MIT-style project ownership:
 * original work commissioned for this fictional demonstration.
 */
(function (global) {
  'use strict';
  var PARTS = ['plinth', 'barA', 'barB', 'roof', 'columns', 'walls', 'glazing'];
  var PALETTES = {
    concrete: { plinth: [0.62, 0.60, 0.56], barA: [0.78, 0.76, 0.70], barB: [0.55, 0.53, 0.49], roof: [0.16, 0.16, 0.15], columns: [0.85, 0.83, 0.78], walls: [0.72, 0.69, 0.62], glazing: [0.55, 0.72, 0.80] },
    timber: { plinth: [0.55, 0.52, 0.48], barA: [0.72, 0.55, 0.34], barB: [0.64, 0.47, 0.28], roof: [0.20, 0.18, 0.16], columns: [0.78, 0.60, 0.36], walls: [0.70, 0.54, 0.33], glazing: [0.55, 0.72, 0.80] },
    white: { plinth: [0.80, 0.79, 0.76], barA: [0.94, 0.93, 0.90], barB: [0.88, 0.87, 0.84], roof: [0.12, 0.12, 0.12], columns: [0.95, 0.94, 0.91], walls: [0.90, 0.89, 0.86], glazing: [0.45, 0.65, 0.78] }
  };
  var VIEWS = {
    aerial: { th: 0.7, ph: 0.9, d: 22 }, street: { th: 0.15, ph: 0.25, d: 15 },
    court: { th: 2.4, ph: 0.35, d: 13 }, roof: { th: 1.6, ph: 1.15, d: 18 }
  };
  function box(ar, cx, cy, cz, sx, sy, sz, col, part) {
    var x0 = cx - sx / 2, x1 = cx + sx / 2, y0 = cy - sy / 2, y1 = cy + sy / 2, z0 = cz - sz / 2, z1 = cz + sz / 2;
    var F = [
      [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [0, 0, 1]],
      [[x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [0, 0, -1]],
      [[x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], [0, 1, 0]],
      [[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], [0, -1, 0]],
      [[x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [1, 0, 0]],
      [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [-1, 0, 0]]
    ];
    F.forEach(function (f) {
      var base = ar.pos.length / 3, n = f[4];
      for (var i = 0; i < 4; i++) {
        ar.pos.push(f[i][0], f[i][1], f[i][2]); ar.nor.push(n[0], n[1], n[2]);
        ar.col.push(col[0], col[1], col[2]); ar.prt.push(part);
      }
      ar.idx.push(base, base + 1, base + 2, base, base + 2, base + 3);
    });
  }
  function build(palette) {
    var P = PALETTES[palette] || PALETTES.concrete;
    var ar = { pos: [], nor: [], col: [], prt: [], idx: [] };
    var I = { plinth: 0, barA: 1, barB: 2, roof: 3, columns: 4, walls: 5, glazing: 6 };
    box(ar, 0, 0.3, 0, 11, 0.6, 8.5, P.plinth, I.plinth);
    box(ar, -1.6, 1.9, 0.4, 6.2, 2.6, 2.6, P.barA, I.barA);
    box(ar, 2.8, 2.3, -0.6, 2.6, 3.4, 5.2, P.barB, I.barB);
    box(ar, 0, 4.9, 0, 9.6, 0.28, 7.4, P.roof, I.roof);
    [[-3.4, 2.6], [-0.6, 2.6], [2.2, 2.6], [-3.4, -2.2], [-0.6, -2.2], [2.2, -2.2]].forEach(function (p) {
      box(ar, p[0], 2.5, p[1], 0.26, 3.6, 0.26, P.columns, I.columns);
    });
    box(ar, -4.6, 1.7, 2.8, 0.3, 2.2, 4.4, P.walls, I.walls);
    box(ar, 4.2, 1.5, 2.4, 2.6, 1.8, 0.3, P.walls, I.walls);
    box(ar, -1.6, 1.9, 1.75, 5.6, 1.8, 0.08, P.glazing, I.glazing);
    box(ar, 4.15, 2.3, -0.6, 0.08, 2.2, 3.4, P.glazing, I.glazing);
    return ar;
  }
  var VS = 'attribute vec3 aP;attribute vec3 aN;attribute vec3 aC;attribute float aT;' +
    'uniform mat4 uM;uniform float uEx;varying vec3 vC;varying vec3 vN;varying float vT;' +
    'void main(){vec3 p=aP;p.y+=uEx*aT*0.9;vC=aC;vN=aN;vT=aT;gl_Position=uM*vec4(p,1.0);}';
  var FS = 'precision mediump float;varying vec3 vC;varying vec3 vN;varying float vT;' +
    'uniform vec3 uL;uniform int uHi;' +
    'void main(){float d=max(dot(normalize(vN),normalize(uL)),0.0);' +
    'vec3 c=vC*(0.38+0.62*d);if(int(vT+0.5)==uHi)c+=vec3(0.35,0.12,0.0);' +
    'gl_Float();gl_FragColor=vec4(c,1.0);}'.replace('gl_Float();', '');
  function mat4persp(fov, a, n, f) {
    var t = 1 / Math.tan(fov / 2), o = new Float32Array(16);
    o[0] = t / a; o[5] = t; o[10] = (f + n) / (n - f); o[11] = -1; o[14] = (2 * f * n) / (n - f);
    return o;
  }
  function mat4mul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) {
      o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    }
    return o;
  }
  function mat4look(eye, tgt) {
    var z = norm3([eye[0] - tgt[0], eye[1] - tgt[1], eye[2] - tgt[2]]);
    var x = norm3(cross([0, 1, 0], z)), y = cross(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0,
      -(x[0] * eye[0] + x[1] * eye[1] + x[2] * eye[2]), -(y[0] * eye[0] + y[1] * eye[1] + y[2] * eye[2]), -(z[0] * eye[0] + z[1] * eye[1] + z[2] * eye[2]), 1]);
  }
  function norm3(v) { var l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function AtriumGL(canvas, opts) {
    opts = opts || {};
    this.cv = canvas; this.onPart = opts.onPart || function () { };
    this.reduce = (typeof matchMedia === 'function') && matchMedia('(prefers-reduced-motion: reduce)').matches;
    this.cam = { th: 0.7, ph: 0.9, d: 22, tgt: [0, 2, 0] };
    this.goal = null; this.explode = 0; this.palette = 'concrete'; this.hi = -1;
    this.sun = [0.5, 0.8, 0.35]; this.running = false; this.raf = 0; this.gl = null; this.ready = false;
    this.fallback = opts.fallback;
    try { this.init(); } catch (e) { this.fail(); }
  }
  AtriumGL.prototype.fail = function () {
    this.ready = false;
    if (this.fallback) this.fallback.style.display = 'block';
    this.cv.style.display = 'none';
    if (typeof this.onPart === 'function') { try { this.onPart('__nogl__'); } catch (e) { } }
  };
  AtriumGL.prototype.init = function () {
    var gl = this.cv.getContext('webgl', { antialias: true }) || this.cv.getContext('experimental-webgl');
    if (!gl) { this.fail(); return; }
    this.gl = gl;
    function sh(t, s) { var h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h);
      if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error('shader'); return h; }
    var pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error('link');
    gl.useProgram(pr); this.pr = pr;
    this.aP = gl.getAttribLocation(pr, 'aP'); this.aN = gl.getAttribLocation(pr, 'aN');
    this.aC = gl.getAttribLocation(pr, 'aC'); this.aT = gl.getAttribLocation(pr, 'aT');
    this.uM = gl.getUniformLocation(pr, 'uM'); this.uEx = gl.getUniformLocation(pr, 'uEx');
    this.uL = gl.getUniformLocation(pr, 'uL'); this.uHi = gl.getUniformLocation(pr, 'uHi');
    gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE);
    this.upload();
    this.resize(); this.bind();
    this.ready = true;
    this.frame(0);
    if (!this.reduce) this.start();
    var self = this;
    if ('IntersectionObserver' in global) {
      new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { if (!self.reduce) self.start(); else self.frame(0); }
        else self.stop();
      }, { threshold: 0.05 }).observe(this.cv);
    }
  };
  AtriumGL.prototype.upload = function () {
    var gl = this.gl, ar = build(this.palette), self = this;
    [['pos', this.aP, 3], ['nor', this.aN, 3], ['col', this.aC, 3], ['prt', this.aT, 1]].forEach(function (a) {
      var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b);
      gl.bufferData(gl.ARRAY_BUFFER, a[1] === 1 ? new Float32Array(ar[a[0]]) : new Float32Array(ar[a[0]]), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(a[1]); gl.vertexAttribPointer(a[1], a[2], gl.FLOAT, false, 0, 0);
      (self.bufs = self.bufs || []).push(b);
    });
    var ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ar.idx), gl.STATIC_DRAW);
    (self.bufs = self.bufs || []).push(ib);
    this.count = ar.idx.length;
  };
  AtriumGL.prototype.resize = function () {
    var r = this.cv.getBoundingClientRect(), dpr = Math.min(global.devicePixelRatio || 1, 2);
    this.cv.width = Math.max(2, Math.round(r.width * dpr)); this.cv.height = Math.max(2, Math.round(r.height * dpr));
    this.gl.viewport(0, 0, this.cv.width, this.cv.height);
  };
  AtriumGL.prototype.eye = function () {
    var c = this.cam;
    return [c.tgt[0] + c.d * Math.cos(c.ph) * Math.cos(c.th), c.tgt[1] + c.d * Math.sin(c.ph), c.tgt[2] + c.d * Math.cos(c.ph) * Math.sin(c.th)];
  };
  AtriumGL.prototype.frame = function () {
    var gl = this.gl; if (!gl) return;
    if (this.goal && !this.reduce) {
      var c = this.cam, g = this.goal, k = 0.12, done = true;
      ['th', 'ph', 'd'].forEach(function (key) {
        var dv = g[key] - c[key];
        if (Math.abs(dv) > 0.002) { c[key] += dv * k; done = false; } else c[key] = g[key];
      });
      if (done) this.goal = null;
    } else if (this.goal) { this.cam.th = this.goal.th; this.cam.ph = this.goal.ph; this.cam.d = this.goal.d; this.goal = null; }
    var a = this.cv.width / Math.max(1, this.cv.height);
    var m = mat4mul(mat4persp(0.7, a, 0.1, 200), mat4look(this.eye(), this.cam.tgt));
    gl.clearColor(0.10, 0.10, 0.10, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(this.uM, false, m);
    gl.uniform1f(this.uEx, this.explode);
    gl.uniform3fv(this.uL, this.sun); gl.uniform1i(this.uHi, this.hi);
    gl.drawElements(gl.TRIANGLES, this.count, gl.UNSIGNED_SHORT, 0);
  };
  AtriumGL.prototype.loop = function () { if (!this.running) return; this.frame(); var self = this;
    this.raf = requestAnimationFrame(function () { self.loop(); }); };
  AtriumGL.prototype.start = function () { if (!this.gl || this.running || this.reduce) { if (this.gl && this.reduce) this.frame(); return; }
    this.running = true; this.loop(); };
  AtriumGL.prototype.stop = function () { this.running = false; cancelAnimationFrame(this.raf); };
  AtriumGL.prototype.destroy = function () {
    this.stop(); var gl = this.gl;
    if (gl) { try { (this.bufs || []).forEach(function (b) { gl.deleteBuffer(b); });
      gl.getExtension('WEBGL_lose_context').loseContext(); } catch (e) { } }
    this.gl = null; this.ready = false;
  };
  AtriumGL.prototype.setView = function (name) { if (VIEWS[name]) this.goal = { th: VIEWS[name].th, ph: VIEWS[name].ph, d: VIEWS[name].d }; };
  AtriumGL.prototype.setExplode = function (v) { this.explode = Math.max(0, Math.min(1, v)); if (!this.running) this.frame(); };
  AtriumGL.prototype.setPalette = function (name) { if (!PALETTES[name]) return; this.palette = name; this.upload(); if (!this.running) this.frame(); };
  AtriumGL.prototype.setSun = function (deg) { var a = deg * Math.PI / 180; this.sun = [Math.cos(a), 0.55 + 0.35 * Math.sin(a * 0.5), Math.sin(a)]; if (!this.running) this.frame(); };
  AtriumGL.prototype.highlight = function (part) { this.hi = PARTS.indexOf(part); if (!this.running) this.frame(); };
  AtriumGL.prototype.bind = function () {
    var self = this, cv = this.cv, drag = null, moved = 0, pinch = 0;
    cv.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, y: e.clientY }; moved = 0; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x, dy = e.clientY - drag.y; moved += Math.abs(dx) + Math.abs(dy);
      self.cam.th -= dx * 0.005; self.cam.ph = Math.max(0.08, Math.min(1.4, self.cam.ph + dy * 0.005));
      drag = { x: e.clientX, y: e.clientY }; self.goal = null;
      if (!self.running) self.frame();
    });
    cv.addEventListener('pointerup', function () { drag = null; });
    cv.addEventListener('wheel', function (e) { e.preventDefault();
      self.cam.d = Math.max(8, Math.min(40, self.cam.d * (1 + e.deltaY * 0.001))); self.goal = null;
      if (!self.running) self.frame(); }, { passive: false });
    cv.addEventListener('touchmove', function (e) {
      if (e.touches.length === 2) {
        var d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
        if (pinch) self.cam.d = Math.max(8, Math.min(40, self.cam.d * (pinch / d)));
        pinch = d; self.goal = null; if (!self.running) self.frame();
      }
    }, { passive: true });
    cv.addEventListener('touchend', function () { pinch = 0; });
    addEventListener('resize', function () { self.resize(); if (!self.running) self.frame(); });
  };
  AtriumGL.PARTS = PARTS; AtriumGL.VIEWS = Object.keys(VIEWS); AtriumGL.PALETTES = Object.keys(PALETTES);
  global.AtriumGL = AtriumGL;
})(typeof window !== 'undefined' ? window : this);

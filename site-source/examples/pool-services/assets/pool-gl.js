/* Wrenbury Pool Co. — pool-gl.js (OMEGA X 19)
 * Original zero-dependency raw-WebGL pool study. Techniques studied from
 * AtriumGL (017) at a distance — orbit, palettes, sun, annotations —
 * reimplemented independently for pools. atrium.js is NOT imported. */
(function () {
  'use strict';
  var PALETTES = {
    plaster: { water: [0.30, 0.72, 0.70], deep: [0.04, 0.36, 0.36] },
    pebble: { water: [0.16, 0.55, 0.55], deep: [0.03, 0.30, 0.30] },
    quartz: { water: [0.36, 0.78, 0.80], deep: [0.05, 0.40, 0.42] }
  };
  var COPING = { limestone: [0.93, 0.89, 0.78], travertine: [0.88, 0.80, 0.66], slate: [0.32, 0.34, 0.36] };
  function vs() {
    return 'attribute vec3 p;uniform mat4 m;uniform float t;uniform float wv;' +
      'varying float vD;varying float vW;' +
      'void main(){vec3 q=p;float w=sin(q.x*2.1+t)*cos(q.z*1.7+t*0.8)*wv;' +
      'q.y+=w;vW=w;vD=q.y;gl_Position=m*vec4(q,1.0);}';
  }
  function fs() {
    return 'precision mediump float;uniform vec3 cA;uniform vec3 cB;uniform float sun;' +
      'varying float vD;varying float vW;' +
      'void main(){vec3 c=mix(cB,cA,clamp(vD*1.4+0.45,0.0,1.0));' +
      'c+=vW*0.12;gl_FragColor=vec4(c*sun,1.0);}';
  }
  function flatFs() {
    return 'precision mediump float;uniform vec3 cA;uniform float sun;' +
      'void main(){gl_FragColor=vec4(cA*sun,1.0);}';
  }
  function sh(gl, type, src) {
    var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) return null; return s;
  }
  function prog(gl, vSrc, fSrc) {
    var v = sh(gl, gl.VERTEX_SHADER, vSrc), f = sh(gl, gl.FRAGMENT_SHADER, fSrc);
    if (!v || !f) return null;
    var p = gl.createProgram(); gl.attachShader(p, v); gl.attachShader(p, f); gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) return null; return p;
  }
  function matMul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) {
      o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    }
    return o;
  }
  function persp(f, a, n, fr) {
    var t = 1 / Math.tan(f / 2);
    return new Float32Array([t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (fr + n) / (n - fr), -1, 0, 0, 2 * fr * n / (n - fr), 0]);
  }
  function look(ex, ey, ez, tx, ty, tz) {
    var zx = ex - tx, zy = ey - ty, zz = ez - tz;
    var l = Math.hypot(zx, zy, zz); zx /= l; zy /= l; zz /= l;
    var xx = -zz, xy = 0, xz = zx; var il = Math.hypot(xx, xy, xz) || 1; xx /= il; xz /= il;
    var yx = zy * xz - zz * 0, yy = zz * xx - zx * xz, yz = zx * 0 - zy * xx;
    return new Float32Array([xx, yx, zx, 0, xy, yy, zy, 0, xz, yz, zz, 0,
      -(xx * ex + xy * ey + xz * ez), -(yx * ex + yy * ey + yz * ez), -(zx * ex + zy * ey + zz * ez), 1]);
  }
  function grid(gl, nx, nz, sx, sz, y, basin) {
    var v = [], idx = [];
    for (var j = 0; j <= nz; j++) for (var i = 0; i <= nx; i++) {
      var x = -sx / 2 + sx * i / nx, z = -sz / 2 + sz * j / nz;
      var yy = y;
      if (basin) yy = y - 0.55 + 0.55 * Math.pow(Math.abs(x) / (sx / 2), 2) * 0.4;
      v.push(x, yy, z);
      if (i < nx && j < nz) { var a = j * (nx + 1) + i, b = a + 1, c = a + nx + 1, d = c + 1; idx.push(a, c, b, b, c, d); }
    }
    var vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    var ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(idx), gl.STATIC_DRAW);
    return { vb: vb, ib: ib, n: idx.length };
  }
  function box(gl, w, h, d, x, y, z) {
    var v = [], c = [[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1], [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]];
    var f = [[0, 1, 2, 0, 2, 3], [4, 6, 5, 4, 7, 6], [0, 4, 5, 0, 5, 1], [3, 2, 6, 3, 6, 7], [1, 5, 6, 1, 6, 2], [0, 3, 7, 0, 7, 4]];
    f.forEach(function (q) { q.forEach(function (k) { v.push(x + c[k][0] * w / 2, y + c[k][1] * h / 2, z + c[k][2] * d / 2); }); });
    var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    return { vb: b, ib: null, n: v.length / 3 };
  }
  function draw(gl, P, geo, m, cA, cB, sun, t, wv) {
    gl.useProgram(P);
    gl.bindBuffer(gl.ARRAY_BUFFER, geo.vb);
    var lp = gl.getAttribLocation(P, 'p');
    gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 3, gl.FLOAT, false, 0, 0);
    gl.uniformMatrix4fv(gl.getUniformLocation(P, 'm'), false, m);
    gl.uniform3fv(gl.getUniformLocation(P, 'cA'), cA);
    var lb = gl.getUniformLocation(P, 'cB'); if (lb) gl.uniform3fv(lb, cB || cA);
    gl.uniform1f(gl.getUniformLocation(P, 'sun'), sun);
    var tw = gl.getUniformLocation(P, 't'); if (tw) gl.uniform1f(tw, t || 0);
    var ww = gl.getUniformLocation(P, 'wv'); if (ww) gl.uniform1f(ww, wv || 0);
    if (geo.ib) { gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, geo.ib); gl.drawElements(gl.TRIANGLES, geo.n, gl.UNSIGNED_SHORT, 0); }
    else gl.drawArrays(gl.TRIANGLES, 0, geo.n);
  }
  window.WrenPoolGL = function (canvas, opts) {
    opts = opts || {};
    var S = {
      yaw: 0.8, pitch: 0.95, dist: 13,
      finish: opts.finish || 'plaster', coping: opts.coping || 'limestone',
      spa: opts.spa !== false, sun: 1.0, labels: true
    };
    var gl = canvas.getContext('webgl', { antialias: true });
    if (!gl) return null;
    var PW = prog(gl, vs(), fs()), PF = prog(gl, vs(), flatFs());
    if (!PW || !PF) return null;
    var water = grid(gl, 26, 18, 5.6, 3.4, 0, false);
    var basin = grid(gl, 26, 18, 5.6, 3.4, 0, true);
    var deck = grid(gl, 2, 2, 11, 8, -0.42, false);
    var spa = box(gl, 1.8, 0.7, 1.8, 3.4, -0.1, -1.9);
    var spaW = grid(gl, 8, 8, 1.5, 1.5, 0.32, false);
    var lg1 = box(gl, 0.8, 0.25, 1.9, -2.2, -0.28, 2.6);
    var lg2 = box(gl, 0.8, 0.25, 1.9, -1.1, -0.28, 2.6);
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var t = 0, running = !reduce, dead = false;
    function frame() {
      if (dead) return;
      t += 0.025;
      var w = canvas.clientWidth, h = canvas.clientHeight;
      if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.clearColor(0.965, 0.949, 0.91, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.DEPTH_TEST);
      var ex = S.dist * Math.cos(S.pitch) * Math.cos(S.yaw), ey = S.dist * Math.sin(S.pitch), ez = S.dist * Math.cos(S.pitch) * Math.sin(S.yaw);
      var m = matMul(persp(0.7, w / Math.max(1, h), 0.1, 60), look(ex, ey, ez, 0, -0.3, 0));
      var pal = PALETTES[S.finish] || PALETTES.plaster;
      var cop = COPING[S.coping] || COPING.limestone;
      draw(gl, PF, deck, m, [cop[0] * 0.94, cop[1] * 0.94, cop[2] * 0.94], null, S.sun);
      draw(gl, PF, basin, m, [0.55, 0.62, 0.58], null, S.sun * 0.9);
      draw(gl, PW, water, m, pal.water, pal.deep, S.sun, reduce ? 0 : t, reduce ? 0 : 0.06);
      if (S.spa) {
        draw(gl, PF, spa, m, cop, null, S.sun);
        var m2 = matMul(m, new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 3.4, 0, -1.9, 1]));
        draw(gl, PW, spaW, m2, pal.water, pal.deep, S.sun, reduce ? 0 : t, reduce ? 0 : 0.03);
      }
      draw(gl, PF, lg1, m, [0.72, 0.6, 0.42], null, S.sun);
      draw(gl, PF, lg2, m, [0.72, 0.6, 0.42], null, S.sun);
      if (running) requestAnimationFrame(frame);
    }
    var drag = null;
    canvas.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, y: e.clientY }; canvas.setPointerCapture(e.pointerId); });
    canvas.addEventListener('pointermove', function (e) {
      if (!drag) return;
      S.yaw += (e.clientX - drag.x) * 0.008; S.pitch += (e.clientY - drag.y) * 0.006;
      S.pitch = Math.max(0.25, Math.min(1.25, S.pitch)); drag = { x: e.clientX, y: e.clientY };
      if (reduce) { running = true; frame(); running = false; }
    });
    canvas.addEventListener('pointerup', function () { drag = null; });
    canvas.addEventListener('wheel', function (e) {
      e.preventDefault(); S.dist = Math.max(5, Math.min(16, S.dist + e.deltaY * 0.01));
      if (reduce) { running = true; frame(); running = false; }
    }, { passive: false });
    canvas.tabIndex = 0;
    canvas.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') S.yaw -= 0.1; else if (e.key === 'ArrowRight') S.yaw += 0.1;
      else if (e.key === 'ArrowUp') S.pitch = Math.min(1.25, S.pitch + 0.08);
      else if (e.key === 'ArrowDown') S.pitch = Math.max(0.25, S.pitch - 0.08);
      else if (e.key === '0') { S.yaw = 0.8; S.pitch = 0.95; S.dist = 13; }
      else return;
      e.preventDefault();
      if (reduce) { running = true; frame(); running = false; }
    });
    canvas.addEventListener('webglcontextlost', function (e) { e.preventDefault(); dead = true; });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        if (reduce) return;
        if (en[0].isIntersecting) { if (!running) { running = true; frame(); } }
        else running = false;
      }, { threshold: 0.05 }).observe(canvas);
    }
    document.addEventListener('visibilitychange', function () {
      if (reduce) return;
      if (document.hidden) running = false; else if (!running) { running = true; frame(); }
    });
    frame(); if (reduce) running = false;
    return {
      set: function (k, v) { S[k] = v; if (reduce) { running = true; frame(); running = false; } },
      reset: function () { S.yaw = 0.8; S.pitch = 0.95; S.dist = 13; S.sun = 1.0; if (reduce) { running = true; frame(); running = false; } },
      state: S
    };
  };
})();

/* Common Grounds Coffee - original interaction layer (OMEGA X 11)
   Hand-written. No libraries. Every module is guarded by its markup. */
(function () {
  'use strict';
  var doc = document;
  var q = function (s, r) { return (r || doc).querySelector(s); };
  var qa = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var money = function (n) { return '$' + n.toFixed(2); };
  var clamp = function (n, a, b) { return Math.max(a, Math.min(b, n)); };
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- mobile nav ---------- */
  var menuBtn = q('.menu-btn'), navLinks = q('#primary-navigation');
  if (menuBtn && navLinks) {
    menuBtn.addEventListener('click', function () {
      var open = navLinks.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    qa('a', navLinks).forEach(function (a) {
      a.addEventListener('click', function () { navLinks.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); });
    });
  }

  /* ---------- reveal on scroll ---------- */
  if ('IntersectionObserver' in window && !reduced) {
    doc.documentElement.classList.add('js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    qa('.rv').forEach(function (el) { io.observe(el); });
  }

  /* ---------- menu tabs ---------- */
  qa('[data-menu-tabs]').forEach(function (group) {
    var tabs = qa('[role="tab"]', group);
    var panels = tabs.map(function (t) { return doc.getElementById(t.getAttribute('aria-controls')); });
    function select(i) {
      tabs.forEach(function (t, j) { t.setAttribute('aria-selected', String(i === j)); t.tabIndex = i === j ? 0 : -1; });
      panels.forEach(function (p, j) { if (p) p.hidden = i !== j; });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (ev) {
        var n = ev.key === 'ArrowRight' ? i + 1 : ev.key === 'ArrowLeft' ? i - 1 : null;
        if (n === null) return;
        ev.preventDefault();
        var next = (n + tabs.length) % tabs.length;
        tabs[next].focus(); select(next);
      });
    });
    select(0);
  });

  /* ---------- counter ticket builder ---------- */
  qa('[data-ticket]').forEach(function (root) {
    var itemsEl = q('[data-ticket-items]', root);
    var totalEl = q('[data-ticket-total]', root);
    var stateEl = q('[data-ticket-state]', root);
    var sendBtn = q('[data-ticket-send]', root);
    var resetBtn = q('[data-ticket-reset]', root);
    var numEl = q('[data-ticket-num]', root);
    var orderNo = 100 + Math.floor(Math.random() * 800);
    if (numEl) numEl.textContent = '#' + orderNo;
    var groups = qa('[data-group]', root);
    var selections = {};
    groups.forEach(function (g) {
      var key = g.getAttribute('data-group');
      var chips = qa('.chip', g);
      selections[key] = chips[0] ? chips[0].getAttribute('data-value') : '';
      chips[0] && chips[0].setAttribute('aria-pressed', 'true');
      chips.forEach(function (c) {
        c.addEventListener('click', function () {
          chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === c)); });
          selections[key] = c.getAttribute('data-value');
          render();
        });
      });
    });
    function render() {
      if (!itemsEl) return;
      var rows = groups.map(function (g) {
        var chips = qa('.chip', g);
        var picked = chips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })[0];
        if (!picked) return '';
        var price = parseFloat(picked.getAttribute('data-price') || '0');
        return '<div class="t-row"><span>' + picked.getAttribute('data-label') + '</span><span>' + money(price) + '</span></div>';
      });
      itemsEl.innerHTML = rows.join('') || '<div class="t-row"><span>Nothing yet</span><span>$0.00</span></div>';
      var total = 0;
      groups.forEach(function (g) {
        var picked = qa('.chip', g).filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })[0];
        if (picked) total += parseFloat(picked.getAttribute('data-price') || '0');
      });
      if (totalEl) totalEl.textContent = money(total);
      if (stateEl) { stateEl.setAttribute('data-state', 'draft'); stateEl.textContent = 'Draft · not sent · 0 min'; }
    }
    render();
    if (sendBtn) sendBtn.addEventListener('click', function () {
      if (!stateEl) return;
      stateEl.setAttribute('data-state', 'sent');
      stateEl.textContent = 'Sent to barista (simulated) · ready in ~4 min · no payment taken';
      sendBtn.disabled = true;
    });
    if (resetBtn) resetBtn.addEventListener('click', function () {
      groups.forEach(function (g) {
        qa('.chip', g).forEach(function (c, i) { c.setAttribute('aria-pressed', String(i === 0)); });
      });
      if (sendBtn) sendBtn.disabled = false;
      render();
    });
  });

  /* ---------- brew lab ---------- */
  qa('[data-brew-lab]').forEach(function (lab) {
    var canvas = q('canvas', lab);
    var grind = q('[data-grind]'), ratio = q('[data-ratio]'), temp = q('[data-temp]');
    var go = q('[data-grind-out]'), ro = q('[data-ratio-out]'), to = q('[data-temp-out]');
    var body = q('[data-p-body]'), bodyM = q('[data-p-body-meter]');
    var sweet = q('[data-p-sweet]'), sweetM = q('[data-p-sweet-meter]');
    var acid = q('[data-p-acid]'), acidM = q('[data-p-acid-meter]');
    var timeEl = q('[data-brew-time]'), doseEl = q('[data-dose]'), waterEl = q('[data-water]');
    if (!canvas) return;
    var ctx = canvas.getContext('2d');
    function state() {
      return { g: Number(grind.value), r: Number(ratio.value), t: Number(temp.value) };
    }
    function profile(s) {
      var idealG = 50, idealR = 55, idealT = 65;
      var gDelta = (s.g - idealG) / 50, rDelta = (s.r - idealR) / 45, tDelta = (s.t - idealT) / 35;
      var body = clamp(62 + gDelta * 28 + rDelta * 14, 8, 98);
      var sweetv = clamp(66 - Math.abs(gDelta) * 34 - Math.abs(rDelta) * 16 + (1 - Math.abs(tDelta)) * 12, 6, 98);
      var acidv = clamp(52 + (idealG - s.g) * 0.55 + (idealT - s.t) * 0.4, 4, 98);
      return { body: body, sweet: sweetv, acid: acidv };
    }
    function draw() {
      var s = state(), p = profile(s);
      var w = canvas.width, h = canvas.height, dpr = window.devicePixelRatio || 1;
      if (canvas.clientWidth) {
        w = canvas.width = Math.round(canvas.clientWidth * dpr);
        h = canvas.height = Math.round(210 * dpr);
        canvas.style.height = '210px';
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var W = w / dpr, H = h / dpr;
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = '#f7f1e6'; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = '#231a1320'; ctx.lineWidth = 1;
      for (var x = 40; x < W - 20; x += 40) { ctx.beginPath(); ctx.moveTo(x, 14); ctx.lineTo(x, H - 28); ctx.stroke(); }
      for (var y = 22; y < H - 28; y += 34) { ctx.beginPath(); ctx.moveTo(34, y); ctx.lineTo(W - 16, y); ctx.stroke(); }
      ctx.strokeStyle = '#231a1352';
      ctx.beginPath(); ctx.moveTo(34, H - 28); ctx.lineTo(W - 16, H - 28); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(34, 14); ctx.lineTo(34, H - 28); ctx.stroke();
      function curve(peak, color, spread) {
        ctx.beginPath();
        for (var i = 0; i <= 140; i++) {
          var t = i / 140;
          var v = Math.exp(-Math.pow((t - peak) / spread, 2)) * 0.86 + Math.exp(-Math.pow((t - (peak + 0.18)) / (spread * 1.5), 2)) * 0.2;
          var px = 34 + t * (W - 50);
          var py = (H - 28) - v * (H - 52);
          i ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
        }
        ctx.strokeStyle = color; ctx.lineWidth = 2.5; ctx.stroke();
        ctx.lineTo(W - 16, H - 28); ctx.lineTo(34, H - 28); ctx.closePath();
        ctx.fillStyle = color + '18'; ctx.fill();
      }
      curve(clamp(0.34 + (p.acid - 50) / 220, 0.12, 0.8), '#c4552f', 0.14);
      curve(clamp(0.5 + (p.sweet - 50) / 260, 0.2, 0.85), '#e9a227', 0.2);
      curve(clamp(0.66 + (p.body - 50) / 260, 0.25, 0.9), '#5c6b46', 0.24);
      ctx.fillStyle = '#4a2f1f'; ctx.font = '10px "SF Mono", Menlo, monospace';
      ctx.fillText('ACIDITY', 38, 22); ctx.fillStyle = '#e9a227'; ctx.fillText('SWEETNESS', 100, 22); ctx.fillStyle = '#5c6b46'; ctx.fillText('BODY', 178, 22);
      ctx.fillStyle = '#6d5a49'; ctx.fillText('0:00', 34, H - 10); ctx.fillText('BREW TIME →', W - 104, H - 10);
      if (go) go.textContent = grind.value + ' μm';
      if (ro) ro.textContent = '1:' + ratio.value;
      if (to) to.textContent = temp.value + '°C';
      if (body) body.textContent = Math.round(p.body);
      if (sweet) sweet.textContent = Math.round(p.sweet);
      if (acid) acid.textContent = Math.round(p.acid);
      if (bodyM) bodyM.style.width = p.body + '%';
      if (sweetM) sweetM.style.width = p.sweet + '%';
      if (acidM) acidM.style.width = p.acid + '%';
      var dose = 18, water = Math.round(dose * (Number(ratio.value) / 10));
      if (timeEl) timeEl.textContent = (2.4 + (60 - Number(grind.value)) / 40).toFixed(1) + ' min';
      if (doseEl) doseEl.textContent = dose + ' g';
      if (waterEl) waterEl.textContent = water + ' g';
    }
    [grind, ratio, temp].forEach(function (el) { el && el.addEventListener('input', draw); });
    window.addEventListener('resize', draw);
    draw();
  });

  /* ---------- loyalty ---------- */
  qa('[data-loyalty]').forEach(function (card) {
    var stamps = qa('.stamp', card);
    var note = q('[data-loyalty-note]', card);
    var buy = q('[data-loyalty-buy]'), reset = q('[data-loyalty-reset]');
    var filled = 0;
    function render() {
      stamps.forEach(function (s, i) {
        s.classList.toggle('on', i < filled);
        s.classList.toggle('reward', i === stamps.length - 1 && filled >= stamps.length - 1);
        s.textContent = i === stamps.length - 1 ? (filled >= stamps.length - 1 ? 'Reward' : 'Free cup') : (i < filled ? '✓' : String(i + 1));
      });
      if (note) note.textContent = filled >= stamps.length - 1
        ? '9 of 9 · reward unlocked: one free house cup (simulated, no real redemption)'
        : filled + ' of 9 · ' + (9 - filled) + ' more simulated purchase' + (9 - filled === 1 ? '' : 's') + ' to a reward';
    }
    if (buy) buy.addEventListener('click', function () { if (filled < stamps.length - 1) filled++; render(); });
    if (reset) reset.addEventListener('click', function () { filled = 0; render(); });
    render();
  });

  /* ---------- event capacity filter ---------- */
  qa('[data-event-filter]').forEach(function (bar) {
    var buttons = qa('button', bar);
    var events = qa('[data-event]');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        var f = b.getAttribute('data-filter');
        events.forEach(function (ev) {
          var kind = ev.getAttribute('data-event');
          ev.hidden = !(f === 'all' || f === kind);
        });
      });
    });
  });

  /* ---------- dashboard order rail ---------- */
  qa('[data-dash]').forEach(function (dash) {
    var states = ['queued', 'brewing', 'ready', 'picked'];
    var labels = { queued: 'Queued', brewing: 'Brewing', ready: 'Ready', picked: 'Picked up' };
    qa('.order', dash).forEach(function (row) {
      var btn = q('button', row);
      if (!btn) return;
      btn.addEventListener('click', function () {
        var i = states.indexOf(row.getAttribute('data-state'));
        if (i < states.length - 1) {
          var next = states[i + 1];
          row.setAttribute('data-state', next);
          q('.state', row).textContent = labels[next];
          btn.textContent = i + 1 < states.length - 1 ? 'Advance' : 'Done';
          if (next === 'picked') btn.disabled = true;
          var counter = q('[data-dash-ready]');
          if (counter) {
            var ready = qa('.order[data-state="ready"]', dash).length;
            counter.textContent = ready;
          }
        }
      });
    });
  });

  /* ---------- coffee flavor explorer ---------- */
  qa('[data-bean-explorer]').forEach(function (root) {
    var cards = qa('[data-bean]', root);
    var search = q('[data-bean-search]', root);
    var chips = qa('[data-bean-filter]', root);
    var active = 'all';
    function apply() {
      var term = (search && search.value || '').toLowerCase().trim();
      var visible = 0;
      cards.forEach(function (c) {
        var text = c.textContent.toLowerCase();
        var ok = (active === 'all' || c.getAttribute('data-bean').split(' ').indexOf(active) >= 0) && (!term || text.indexOf(term) >= 0);
        c.hidden = !ok;
        if (ok) visible++;
      });
      var count = q('[data-bean-count]', root);
      if (count) count.textContent = visible + ' of ' + cards.length + ' coffees';
    }
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === c)); });
        active = c.getAttribute('data-bean-filter');
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
    apply();
  });

  /* ---------- subscription planner ---------- */
  qa('[data-sub-planner]').forEach(function (root) {
    var bags = q('[data-sub-bags]'), freq = q('[data-sub-freq]'), grindSel = q('[data-sub-grind]');
    var out = q('[data-sub-total]'), per = q('[data-sub-per]'), grindOut = q('[data-sub-grind-out]');
    var discountEl = q('[data-sub-discount]');
    function calc() {
      var n = Number(bags.value), f = Number(freq.value);
      var unit = 19.5, discount = n >= 2 ? 0.1 : 0.05, deliveries = 30 / f;
      var each = unit * (1 - discount);
      var monthly = n * each * deliveries;
      if (out) out.textContent = money(monthly) + '/mo';
      if (per) per.textContent = money(n * each) + ' per delivery · every ' + f + ' days';
      if (discountEl) discountEl.textContent = Math.round(discount * 100) + '% subscriber discount';
      if (grindOut) grindOut.textContent = grindSel.options[grindSel.selectedIndex].text;
    }
    [bags, freq, grindSel].forEach(function (el) { el && el.addEventListener('change', calc); });
    calc();
  });

  /* ---------- capacity calculator ---------- */
  qa('[data-calculator]').forEach(function (root) {
    var inputs = qa('input,select', root);
    var out = {};
    qa('[data-out]', root).forEach(function (el) { out[el.getAttribute('data-out')] = el; });
    function fmt(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
    function calc() {
      var ticket = Number(q('[name="ticket"]', root).value);
      var orders = Number(q('[name="orders"]', root).value);
      var days = Number(q('[name="days"]', root).value);
      var admin = Number(q('[name="admin"]', root).value);
      var rate = Number(q('[name="rate"]', root).value);
      var members = Number(q('[name="members"]', root).value);
      var rev = ticket * orders * days * 4.33;
      var labour = admin * rate * 4.33;
      var loyalty = members * 1.6;
      var cardFee = rev * 0.029 + orders * days * 4.33 * 0.1;
      var net = rev - labour - loyalty - cardFee;
      var margin = rev > 0 ? (net / rev) * 100 : 0;
      if (out.revenue) out.revenue.textContent = fmt(rev);
      if (out.labour) out.labour.textContent = fmt(labour);
      if (out.loyalty) out.loyalty.textContent = fmt(loyalty);
      if (out.fees) out.fees.textContent = fmt(cardFee);
      if (out.net) out.net.textContent = fmt(net);
      if (out.net2) out.net2.textContent = fmt(net);
      if (out.margin) out.margin.textContent = margin.toFixed(1) + '%';
      var bar = q('[data-margin-bar]', root);
      if (bar) bar.style.width = clamp(margin, 0, 100) + '%';
    }
    inputs.forEach(function (el) { el.addEventListener('input', calc); });
    calc();
  });

  /* ---------- generic simulated forms ---------- */
  qa('form[data-form]').forEach(function (form) {
    var status = q('[data-form-status]', form);
    form.noValidate = true;
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = true;
      qa('[required]', form).forEach(function (field) {
        var wrap = field.closest('.field');
        var err = wrap && q('.err', wrap);
        var valid = field.value.trim() !== '' && (!field.type || field.type !== 'email' || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(field.value));
        if (wrap) wrap.classList.toggle('invalid', !valid);
        if (err) err.textContent = valid ? '' : (field.type === 'email' ? 'Enter a valid email.' : 'This field is required.');
        if (!valid) ok = false;
      });
      if (!ok) { if (status) { status.className = 'form-status warn'; status.textContent = 'Check the highlighted fields.'; } return; }
      if (status) {
        status.className = 'form-status ok';
        status.textContent = (form.getAttribute('data-success') || 'Saved locally. This is a simulated form - nothing was sent, booked, charged or stored on a server.') + ' (' + new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' }) + ')';
      }
      form.reset();
    });
  });

  /* ---------- journal filter ---------- */
  qa('[data-journal-filter]').forEach(function (bar) {
    var buttons = qa('button', bar), posts = qa('[data-post]');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        var f = b.getAttribute('data-filter');
        posts.forEach(function (p) { p.hidden = !(f === 'all' || p.getAttribute('data-post') === f); });
      });
    });
  });
})();

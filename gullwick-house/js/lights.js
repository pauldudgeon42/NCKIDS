/* Works the lamps and the weather. Candles flicker, old lamps hum, stutter and give up for a second or two, the fire breathes, the lighthouse
   goes round and lightning lights the room through its windows. Nothing here ever flashes more than three times a second, a lamp that goes out
   always comes back, and with "reduce motion" switched on everything simply stays lit. */
(function () {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, rnd = (a, b) => a + Math.random() * (b - a), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const wob = (t, k, s) => (Math.sin(t * k + s) + Math.sin(t * k * 1.73 + s * 2.1) * .7 + Math.sin(t * k * 2.91 + s * .7) * .4) / 2.1;   // a smooth wander between -1 and 1

  /* How each kind of light behaves: its steady glow, how often something happens to it, and what. A trick is a list of [level, seconds]. */
  const KIND = {
    base: {},
    candle: { glow: (t, s) => .94 + .045 * wob(t, 6.5, s) + .03 * wob(t, 1.7, s + 4), gap: [5, 15], tricks: [[[.62, .28], [.9, .25]], [[.72, .22], [.96, .3], [.78, .25]]] },
    lamp: { glow: (t, s) => .985 + .015 * wob(t, 2.6, s), gap: [35, 80], tricks: [[[.7, .4], [.94, .3], [.82, .3]]] },
    buzz: { glow: (t, s) => .93 + .05 * wob(t, 7, s) + .03 * wob(t, .8, s), gap: [6, 17], tricks: [[[.35, .2], [.95, .2], [.5, .2], [1, .3]], [[.4, .2], [.85, .22], [0, 1.5], [.35, .22], [.1, .2], [.8, .3]], [[.55, 1.1], [1, .25], [.7, .3]], [[0, 2.3], [.25, .5], [.6, .4], [1.0, .4]]] },
    fire: { glow: (t, s) => .84 + .11 * wob(t, 1.5, s) + .06 * wob(t, 5, s), gap: [6, 14], tricks: [[[1, .35], [.7, .3]]] },
    pool: { glow: (t, s) => .88 + .12 * wob(t, .9, s) },
    beam: {}, bolt: {},
  };
  /* Weather and small movements, in the 1600 x 900 units of the picture. drip: [x, from, to]. glint: a stretch of moving water [x, y, w, h, colour]. */
  const FX = {
    gallery: { drip: [[919, 0, 646]] }, hall: { drip: [[1356, 0, 698]] }, kitchen: { steam: [[727, 392]] }, library: { sparks: [[800, 560, 90]] }, study: {},
    attic: { drip: [[668, 40, 655]] }, conservatory: { glint: [[640, 590, 290, 50, '150,255,205'], [705, 497, 180, 14, '150,255,205']], falls: [[724, 508, 612], [776, 516, 628], [838, 516, 628], [868, 508, 612]], drip: [[1180, 0, 800]] },
    boathouse: { glint: [[470, 470, 660, 130, '190,235,240']], drip: [[1010, 0, 850], [420, 0, 800]] }, title: { glint: [[0, 625, 470, 260, '190,235,240'], [900, 700, 330, 180, '255,214,140']] },
  };
  let room = null, lays = [], els = {}, off = {}, stage, cv, g, sky = [], shafts = [], rain = [], dust = [], strike = null, next = 6, fork = null, clock = 0, last = 0, onThunder = () => {};

  function show(id, box, info) {
    if (room === id) { for (const q of lays) { q.el = box.querySelector('.lay-' + q.l); q.el.style.opacity = q.l === 'bolt' && calm ? 0 : off[id + q.l] ? 0 : q.v; } return; }   // the same room with a drawer open: carry on as you were
    room = id; stage = document.getElementById('stage'); cv = document.getElementById('rain'); g = cv.getContext('2d'); stage.dataset.room = id;
    lays = info.layers.filter(l => l !== 'base').map((l, i) => ({ l, el: box.querySelector('.lay-' + l), s: i * 2.7 + id.length, v: 1, due: clock + rnd(2, 9), run: null })); els = Object.fromEntries(lays.map(q => [q.l, q]));
    sky = info.sky || []; shafts = info.shaft || []; const size = P => { const x = P.map(p => p[0]), y = P.map(p => p[1]); return [Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)]; };
    rain = calm ? [] : sky.flatMap((P, i) => { const [a, b, c, d] = size(P); return Array.from({ length: Math.round(clamp((c - a) * (d - b) / 2600 + 10, 0, 130)) }, () => ({ i, a, b, w: c - a, h: d - b, x: Math.random(), y: Math.random(), v: rnd(.7, 1.4), k: Math.random() })); });
    dust = calm ? [] : shafts.flatMap(([P, , lay], i) => { const [a, b, c, d] = size(P); return Array.from({ length: 16 }, () => ({ i, lay, a, b, w: c - a, h: d - b, x: Math.random(), y: Math.random(), r: rnd(.8, 2.4), s: Math.random() * 9 })); });
    g.clearRect(0, 0, 1600, 900); for (const q of lays) q.el.style.opacity = q.l === 'bolt' ? 0 : off[id + q.l] ? 0 : 1; next = clock + rnd(5, 11);
  }
  /* A lamp the player can switch. Says whether it is now lit. */
  function toggle(l) { const k = room + l; off[k] = !off[k]; if (calm && els[l]) els[l].el.style.opacity = off[k] ? 0 : 1; return !off[k]; }

  function lamp(q, t, dt) {
    const K = KIND[q.l] || KIND.lamp; let to = K.glow ? K.glow(t, q.s) : 1, quick = 14;
    if (q.l === 'beam') { const a = t * (room === 'title' ? .42 : .7); if (room === 'title') { q.el.style.transform = `scaleX(${Math.cos(a).toFixed(3)})`; to = .72 + .28 * Math.abs(Math.sin(a)); } else to = .04 + .96 * Math.pow(Math.max(0, Math.cos(a)), 5); quick = 30; }
    if (q.l === 'bolt') { if (!strike) { if (q.v) { q.v = 0; q.el.style.opacity = 0; } return; } const s = t - strike; to = s < .07 ? .95 : s < .3 ? .22 : s < .42 ? .7 : 0; quick = s < .5 ? 26 : 6; if (s > 1.4) { strike = null; to = 0; q.v = 0; } }
    else if (K.gap) {
      if (!q.run && t > q.due) { q.run = K.tricks[Math.floor(Math.random() * K.tricks.length)].slice(); q.till = t + q.run[0][1]; }
      if (q.run) { if (t > q.till) { q.run.shift(); if (q.run.length) q.till = t + q.run[0][1]; else { q.run = null; q.due = t + rnd(...K.gap); } } if (q.run) { to = Math.min(to + .06, q.run[0][0]); quick = 22; } }
    }
    if (off[room + q.l]) to = 0;
    q.v += (to - q.v) * Math.min(1, dt * quick); q.el.style.opacity = q.v.toFixed(3);
  }
  function path(P) { g.beginPath(); P.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); }
  function branch(x, y, len, a, w, out) { const P = [[x, y]]; for (let i = 0; i < len; i++) { const b = a + rnd(-.8, .8), l = rnd(14, 34); x += Math.cos(b) * l; y += Math.sin(b) * l; P.push([x, y]); if (w > 1.2 && Math.random() < .2) branch(x, y, len * rnd(.25, .5), a + rnd(.4, .8) * (Math.random() < .5 ? -1 : 1), w * .5, out); } out.push([P, w]); return out; }
  function weather(t, dt) {
    const F = FX[room] || {}; g.clearRect(0, 0, 1600, 900); g.lineCap = 'round';
    sky.forEach((P, i) => {
      g.save(); path(P); g.clip();
      if (fork && strike && t - strike < .5) { g.strokeStyle = `rgba(235,244,255,${(1 - (t - strike) * 1.7).toFixed(2)})`; g.shadowColor = '#bcd8ff'; g.shadowBlur = 22; for (const [Q, w] of fork) { g.lineWidth = w; g.beginPath(); Q.forEach((p, k) => k ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); } g.shadowBlur = 0; }
      g.strokeStyle = 'rgba(196,224,238,.30)'; g.lineWidth = 1.5; g.beginPath();
      for (const d of rain) { if (d.i !== i) continue; d.y += dt * d.v * 1050 / d.h; if (d.y > 1.05) { d.y = -.05; d.x = Math.random(); } const X = d.a + d.x * d.w * 1.05, Y = d.b + d.y * d.h, L = 14 + 14 * d.k; g.moveTo(X, Y); g.lineTo(X - L * .18, Y + L); }
      g.stroke(); g.restore();
    });
    for (const d of dust) {   // dust, seen only where a shaft of light catches it
      const [P, c] = shafts[d.i], q = els[d.lay], lit = d.lay === 'base' ? 1 : q ? q.v : 0; d.x += dt * .006 * Math.sin(t * .3 + d.s); d.y += dt * .010 * (.4 + Math.sin(t * .23 + d.s * 2)); if (d.y > 1) d.y = 0; d.x = (d.x + 1) % 1; const X = d.a + d.x * d.w, Y = d.b + d.y * d.h; if (lit < .1) continue;
      path(P); if (!g.isPointInPath(X, Y)) continue; g.fillStyle = `rgba(${c.map(k => Math.round(150 + 105 * k)).join(',')},${(lit * (.16 + .16 * Math.sin(t * .9 + d.s))).toFixed(3)})`; g.beginPath(); g.arc(X, Y, d.r, 0, 7); g.fill();
    }
    (F.drip || []).forEach(([x, a, b], i) => { const T = 2.9 + i * .8, u = (t + i * 1.3) % T, fall = u / .62; if (fall < 1) { const y = a + (b - a) * fall * fall; g.strokeStyle = 'rgba(190,226,236,.75)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - 6 - 12 * fall); g.stroke(); } else if (u < 1.3) { const k = (u - .62) / .68; g.strokeStyle = `rgba(190,226,236,${(.5 * (1 - k)).toFixed(3)})`; g.lineWidth = 1.5; g.beginPath(); g.ellipse(x, b, 5 + 26 * k, 1.5 + 7 * k, 0, 0, 7); g.stroke(); } });
    (F.glint || []).forEach(([x, y, w, h, c], n) => { for (let i = 0; i < Math.min(46, w * h / 1500 + 6); i++) { const s = i * 7.31 + n, v = (Math.sin(s * 12.9) + 1) / 2, k = clamp(Math.sin(t * (.8 + v * .9) + s * 5)), Y = y + h * ((Math.sin(s * 78.2) + 1) / 2), X = x + w * v + 9 * Math.sin(t * .6 + s); if (k > .1) { g.fillStyle = `rgba(${c},${(k * .24).toFixed(3)})`; g.beginPath(); g.ellipse(X, Y, 7 + 11 * v, 1.4, 0, 0, 7); g.fill(); } } });
    (F.falls || []).forEach(([x, a, b], n) => { g.lineWidth = 1.6; for (let i = 0; i < 4; i++) { const u = (t * 1.5 + i / 4 + n * .17) % 1, y = a + (b - a) * u * u; g.strokeStyle = `rgba(205,255,232,${(.55 * (1 - u * .5)).toFixed(3)})`; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 9 + 10 * u); g.stroke(); } });
    (F.steam || []).forEach(([x, y]) => { for (let i = 0; i < 6; i++) { const u = (t * .26 + i / 6) % 1, r = 5 + 24 * u; const q = g.createRadialGradient(x + 16 * u * Math.sin(i * 2 + t * .7) + 18 * u, y - 84 * u, 0, x + 16 * u * Math.sin(i * 2 + t * .7) + 18 * u, y - 84 * u, r); q.addColorStop(0, `rgba(206,222,216,${(.12 * Math.sin(Math.PI * u)).toFixed(3)})`); q.addColorStop(1, 'rgba(206,222,216,0)'); g.fillStyle = q; g.fillRect(x - 60, y - 140, 150, 170); } });
    (F.sparks || []).forEach(([x, y, w]) => { for (let i = 0; i < 7; i++) { const s = i * 3.7, u = (t * (.22 + .05 * (i % 3)) + s) % 1; g.fillStyle = `rgba(255,${Math.round(170 - 80 * u)},70,${(.8 * (1 - u) * (els.fire ? els.fire.v : 1)).toFixed(3)})`; g.beginPath(); g.arc(x + w * Math.sin(s * 9) * .5 + 8 * Math.sin(t * 2 + s), y - 110 * u, 1.5, 0, 7); g.fill(); } });
  }
  function tick(ms) {
    if (!room || calm) return; const dt = Math.min(.08, (ms - last) / 1000); last = ms; clock = ms / 1000; for (const q of lays) lamp(q, clock, dt);
    if (clock > next && !strike) { next = clock + rnd(16, 42); if (els.bolt) { strike = clock; const P = sky[0]; fork = null; if (P) { const x = P.map(p => p[0]), a = Math.min(...x), b = Math.max(...x); fork = branch(rnd(a + (b - a) * .1, b - (b - a) * .1), Math.min(...P.map(p => p[1])), room === 'title' ? 13 : 7, 1.6, room === 'title' ? 3.4 : 2.4, []); } onThunder(); } }
    weather(clock, dt); const on = lays.filter(q => !['bolt', 'beam', 'pool'].includes(q.l)); stage.style.setProperty('--lum', (on.reduce((s, q) => s + q.v, 0) / (on.length || 1)).toFixed(2));
  }
  window.Lights = { show, tick, toggle, lit: l => !off[room + l], calm, set thunder(f) { onThunder = f; }, get levels() { return Object.fromEntries(lays.map(q => [q.l, q.v])); } };
})();

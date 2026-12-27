/* The five locks. Each one draws itself into a box and calls done() when it's solved. */
(function () {
  const { INK, p, r, c, e, l, at, rep, rnd, svg } = Art;
  const esc = s => String(s).replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
  const TITLES = { code: ['The locked drawer', 'Three numbers will open it.'], letter: ['Torn to pieces', 'Tap two pieces to swap them until the note reads true.'], cipher: ['The scrambled note', 'Turn the wheel until each line makes sense.'], piano: ['The singing lock', 'The right tune opens a panel inside the piano.'], wires: ['The fuse box', 'Turn the wires to carry the power from the left to the bulb on the right.'] };

  function code(box, C, has, done) {
    const n = [0, 0, 0];
    const note = has('item:code') ? `<div class="slip"><b>The note says:</b><ol>${C.codeRooms.map(k => `<li>${D.COUNTS[k].what}</li>`).join('')}</ol><p>So: how many of each? Go and count them.</p></div>` : '<div class="slip"><b>No numbers yet.</b><p>Somebody must have written down a reminder. Look around the house for it.</p></div>';
    box.innerHTML = `${note}<div class="dials">${n.map((_, i) => `<div class="dial"><button data-d="${i}" data-s="1" aria-label="Number ${i + 1} up">▲</button><output id="dial${i}">0</output><button data-d="${i}" data-s="-1" aria-label="Number ${i + 1} down">▼</button></div>`).join('')}</div><button class="btn main" id="tryit">Try the lock</button>`;
    box.querySelectorAll('[data-d]').forEach(b => b.onclick = () => { const i = +b.dataset.d; n[i] = (n[i] + +b.dataset.s + 10) % 10; box.querySelector('#dial' + i).textContent = n[i]; Sound.play('click'); });
    box.querySelector('#tryit').onclick = () => { if (n.every((v, i) => v === C.code[i])) done(); else { Sound.play('nope'); const d = box.querySelector('.dials'); d.classList.remove('shake'); void d.offsetWidth; d.classList.add('shake'); } };
  }

  function letter(box, C, has, done, lines) {
    const R = rnd(C.tear % 1e6 + 1); let order;
    do { order = [...Array(9).keys()]; for (let i = 8; i > 0; i--) { const j = Math.floor(R() * (i + 1));[order[i], order[j]] = [order[j], order[i]]; } } while (order.filter((v, i) => v === i).length > 2);
    let pick = null, over = false;
    const w = lines.map(t => t.split(' '));
    const page = `<div class="page"><p>${esc(w[0].join(' '))}</p><hr><p>${esc(w[1].join(' '))}</p><i>tear this up!</i></div>`;
    const jag = i => { const Q = rnd(C.tear % 9999 + i * 13), j = () => (Q() * 5).toFixed(1); let s = []; for (let k = 0; k <= 6; k++) s.push(`${k / 6 * 100}% ${j()}%`); for (let k = 1; k <= 6; k++) s.push(`${100 - j()}% ${k / 6 * 100}%`); for (let k = 5; k >= 0; k--) s.push(`${k / 6 * 100}% ${100 - j()}%`); for (let k = 5; k >= 1; k--) s.push(`${j()}% ${k / 6 * 100}%`); return `polygon(${s.join(',')})`; };
    const draw = () => {
      box.innerHTML = `<div class="torn ${over ? 'whole' : ''}">${order.map((v, i) => `<button class="bit ${pick === i ? 'on' : ''}" data-i="${i}" aria-label="Piece ${i + 1}" style="${over ? '' : `clip-path:${jag(v)};transform:rotate(${(v % 3 - 1) * 1.3}deg)`}"><span style="left:${-(v % 3) * 100}%;top:${-Math.floor(v / 3) * 100}%">${page}</span></button>`).join('')}</div>`;
      box.querySelectorAll('.bit').forEach(b => b.onclick = () => {
        if (over) return; const i = +b.dataset.i; Sound.play('paper');
        if (pick === null) pick = i; else { [order[pick], order[i]] = [order[i], order[pick]]; pick = null; if (order.every((v, k) => v === k)) { over = true; setTimeout(done, 900); } }
        draw(); const f = box.querySelector(`[data-i="${i}"]`); if (f) f.focus();
      });
    }; draw();
  }

  function cipher(box, C, has, done, lines) {
    const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', rot = [0, 0]; let cur = 0, over = false;
    const enc = lines.map((t, i) => t.replace(/[A-Z]/g, ch => A[(A.indexOf(ch) + C.cipher[i]) % 26]));
    const ring = (R, size, f, inner) => c(0, 0, R, f, 4) + rep(26, i => { const a = i / 26 * Math.PI * 2; return `<text x="${(R - 15) * Math.sin(a)}" y="${-(R - 15) * Math.cos(a) + size * .34}" text-anchor="middle" font-size="${size}" transform="rotate(${i / 26 * 360} ${(R - 15) * Math.sin(a)} ${-(R - 15) * Math.cos(a)})">${A[i]}</text>`; }) + (inner || '');
    box.innerHTML = `<div class="cipher"><div class="lines">${lines.map((_, i) => `<button class="cline" data-l="${i}"><small>Line ${i + 1}</small><b></b></button>`).join('')}</div><div class="wheel"><button class="btn" data-t="-1" aria-label="Turn left">◀</button>${svg(ring(118, 17, '#c9a25a') + `<g id="inner">${ring(88, 14, '#f0e4c6')}</g>` + c(0, 0, 40, '#7d2436', 4) + p('M0 -126L9 -108H-9Z', '#b3303f', 3) + c(0, 0, 8, 'url(#brass)', 3), '-126 -130 252 256')}<button class="btn" data-t="1" aria-label="Turn right">▶</button></div></div>`;
    const inner = box.querySelector('#inner'); inner.style.transition = 'transform .15s';
    const draw = () => { lines.forEach((_, i) => { const t = enc[i].replace(/[A-Z]/g, ch => A[(A.indexOf(ch) - rot[i] + 26) % 26]), b = box.querySelectorAll('.cline')[i], ok = rot[i] === C.cipher[i]; b.querySelector('b').textContent = t; b.classList.toggle('on', cur === i && !over); b.classList.toggle('ok', ok); }); inner.setAttribute('transform', `rotate(${-rot[cur] / 26 * 360})`); };
    box.querySelectorAll('.cline').forEach(b => b.onclick = () => { cur = +b.dataset.l; draw(); });
    box.querySelectorAll('[data-t]').forEach(b => b.onclick = () => {
      if (over) return; rot[cur] = (rot[cur] + +b.dataset.t + 26) % 26; Sound.play('click');
      if (rot[cur] === C.cipher[cur]) { Sound.play('clue'); const o = 1 - cur; if (rot[o] === C.cipher[o]) { over = true; setTimeout(done, 1000); } else { const was = cur; setTimeout(() => { if (cur === was && !over && rot[was] === C.cipher[was]) { cur = o; draw(); } }, 700); } }
      draw();
    });
    draw();
  }

  function piano(box, C, has, done) {
    const N = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C'], sheet = has('item:sheet'); let pos = 0, over = false, played = [];
    const staff = svg(r(4, 4, 492, 152, '#f3e7c8', 4) + rep(5, i => l(`M20 ${48 + i * 16}H480`, INK, 2)) + `<text x="26" y="112" font-size="84" font-family="serif">𝄞</text>` + C.tune.map((n, i) => { const x = 120 + i * 62, y = 128 - n * 8; return (n === 0 ? l(`M${x - 18} 128H${x + 18}`, INK, 2.5) : '') + e(x, y, 11, 8, '#7d2436', 2.5) + (n < 6 ? l(`M${x + 10} ${y}V${y - 46}`, INK, 3.5) : l(`M${x - 10} ${y}V${y + 46}`, INK, 3.5)) + `<text x="${x}" y="32" text-anchor="middle" font-size="19" font-family="Alegreya,serif" font-weight="700">${N[n]}${n === 7 ? '↑' : ''}</text>`; }).join(''), '0 0 500 160', 'staff');
    box.innerHTML = `${sheet ? staff : '<div class="slip"><b>No tune yet.</b><p>There’s a page missing from the music stand. Find it, and it might tell you what to play.</p></div>'}<div class="prog">${rep(6, () => '<i></i>')}</div><div class="keys">${N.map((n, i) => `<button data-k="${i}">${n}${i === 7 ? '↑' : ''}</button>`).join('')}</div>`;
    const dots = box.querySelectorAll('.prog i');
    box.querySelectorAll('[data-k]').forEach(b => b.onclick = () => {
      if (over) return; const k = +b.dataset.k; Sound.play('key', k); b.classList.add('down'); setTimeout(() => b.classList.remove('down'), 140);
      if (!sheet) return;
      played = [...played, k].slice(-6); for (pos = played.length; pos && !played.slice(-pos).every((n, i) => n === C.tune[i]); pos--);
      dots.forEach((d, i) => d.classList.toggle('on', i < pos));
      if (pos === 6) { over = true; setTimeout(done, 700); }
    });
  }

  function wires(box, C, has, done) {
    const W = 5, H = 4, R = rnd(C.wires % 1e6 + 7), DX = [0, 1, 0, -1], DY = [-1, 0, 1, 0];   // N E S W
    const T = { I: [0, 2], L: [0, 1], T: [0, 1, 2] };
    let path; const r0 = R.i(0, H - 1), r1 = R.i(0, H - 1);
    (function walk() { for (;;) { const seen = new Set([r0 * W]); let x = 0, y = r0; path = [[0, r0]]; for (let k = 0; k < 40; k++) { if (x === W - 1 && y === r1) return; const o = [0, 1, 2, 3].filter(d => { const a = x + DX[d], b = y + DY[d]; return a >= 0 && a < W && b >= 0 && b < H && !seen.has(b * W + a); }); if (!o.length) break; const d = R.of(o); x += DX[d]; y += DY[d]; seen.add(y * W + x); path.push([x, y]); } } })();
    const cell = {}; path.forEach(([x, y], i) => { const din = i ? dirTo(path[i], path[i - 1]) : 3, dout = i < path.length - 1 ? dirTo(path[i], path[i + 1]) : 1; cell[y * W + x] = { t: (din + 2) % 4 === dout ? 'I' : 'L' }; });
    function dirTo(a, b) { return [0, 1, 2, 3].find(d => a[0] + DX[d] === b[0] && a[1] + DY[d] === b[1]); }
    for (let i = 0; i < W * H; i++) { cell[i] = cell[i] || { t: R.of(['I', 'L', 'L', 'T']) }; cell[i].r = R.i(0, 3); }
    let over = false; const ports = i => T[cell[i].t].map(d => (d + cell[i].r) % 4);
    const flow = () => { const lit = new Set(), q = []; if (ports(r0 * W).includes(3)) { lit.add(r0 * W); q.push(r0 * W); } while (q.length) { const i = q.pop(), x = i % W, y = Math.floor(i / W); for (const d of ports(i)) { const a = x + DX[d], b = y + DY[d], j = b * W + a; if (a >= 0 && a < W && b >= 0 && b < H && !lit.has(j) && ports(j).includes((d + 2) % 4)) { lit.add(j); q.push(j); } } } return lit; };
    if (flow().has(r1 * W + W - 1)) cell[r0 * W].r = (cell[r0 * W].r + 1) % 4;
    const shape = { I: 'M50 0V100', L: 'M50 0V50H100', T: 'M50 0V100M50 50H100' };
    box.innerHTML = `<div class="fuse"><div class="term" style="grid-row:${r0 + 1};grid-column:1">${svg(p('M54 6L26 56H46L38 94L76 40H54Z', '#e8b03f', 4), '0 0 100 100')}</div>${rep(W * H, i => `<button class="tile" data-i="${i}" style="grid-row:${Math.floor(i / W) + 1};grid-column:${i % W + 2}" aria-label="Wire ${i + 1}">${svg(l(shape[cell[i].t], INK, 26) + `<path class="w" d="${shape[cell[i].t]}" fill="none" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>`, '0 0 100 100')}</button>`)}<div class="term bulb" style="grid-row:${r1 + 1};grid-column:${W + 2}">${Art.icon('height', 'tall')}</div></div>`;
    const turns = {}; const draw = () => { const lit = flow(); box.querySelectorAll('.tile').forEach((b, i) => { turns[i] = turns[i] === undefined ? cell[i].r : turns[i]; b.firstElementChild.style.transform = `rotate(${turns[i] * 90}deg)`; b.classList.toggle('lit', lit.has(i)); }); const end = r1 * W + W - 1, ok = lit.has(end) && ports(end).includes(1); box.querySelector('.bulb').classList.toggle('lit', ok); return ok; };
    box.querySelectorAll('.tile').forEach(b => b.onclick = () => { if (over) return; const i = +b.dataset.i; cell[i].r = (cell[i].r + 1) % 4; turns[i]++; Sound.play('click'); if (draw()) { over = true; setTimeout(done, 900); } }); draw();
  }

  window.Puzzles = { TITLES, open: { code, letter, cipher, piano, wires } };
})();

/* Builds a random case from a seed, and works out what a set of clues proves.
   No drawing or page code in here, so tests can run it in Node. */
(function (root) {
  const D = typeof module !== 'undefined' ? require('./data.js') : root.D;

  function rng(str) {
    let h = 1779033703 ^ str.length;
    for (let i = 0; i < str.length; i++) { h = Math.imul(h ^ str.charCodeAt(i), 3432918353); h = (h << 13) | (h >>> 19); }
    const f = () => { h |= 0; h = (h + 0x6d2b79f5) | 0; let t = Math.imul(h ^ (h >>> 15), 1 | h); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    f.int = (a, b) => a + Math.floor(f() * (b - a + 1));
    f.pick = a => a[Math.floor(f() * a.length)];
    f.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(f() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    return f;
  }
  const newSeed = () => { const c = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; let s = ''; for (let i = 0; i < 6; i++) s += c[Math.floor(Math.random() * c.length)]; return s; };

  const NIGHTS = 5;
  const COST = { move: 5, look: 3, ask: 4, watch: 2, search: 20, force: 20, wrong: 30, think: 5 };
  const START = 21 * 60 + 30;               // 9.30 pm
  const allSlots = () => Object.entries(D.SPOTS).flatMap(([room, s]) => Object.entries(s).filter(([, v]) => v.kind === 'slot').map(([id, v]) => ({ room, id, near: v.near })));
  const roomOf = puzzle => Object.keys(D.SPOTS).find(r => Object.values(D.SPOTS[r]).some(s => s.puzzle === puzzle));

  /* Who could have heard what. Nobody in the attic or outside the house can hear the music room. */
  const EARSHOT = ['hall', 'kitchen', 'library', 'study'];
  const heardWay = level => level === 'up' ? [...EARSHOT, 'attic'] : EARSHOT;

  /* The five nights belong together. One guest is the Magpie, who pushes a different guest into stealing on each of the first four nights
     and has to do the fifth job alone. Thieves who've been caught are gone for good, and everybody's height, hair, hand, scent
     and weak spot stay the same all week. */
  const runs = {};
  function week(seed) {
    if (runs[seed]) return runs[seed];
    for (const k in runs) if (Object.keys(runs).length > 40) delete runs[k];
    for (let t = 0; ; t++) { const w = plan(seed, t); if (w) return runs[seed] = w; }
  }
  function plan(seed, t) {
    const R = rng(`${seed}/week/${t}`), all = R.shuffle(Object.keys(D.SUSPECTS)), magpie = all[0], thieves = all.slice(1, 5), final = all.slice(5), who = {};
    for (const s of all) who[s] = { hair: D.SUSPECTS[s].hair, height: D.SUSPECTS[s].height, hand: R.pick(D.TRAITS.hand.values), scent: R.pick(D.TRAITS.scent.values), worry: R.pick(['money', 'past', 'future']) };
    // Who stays away on the first three nights. Not the Magpie, not that night's thief, and at most one of the last night's innocents.
    const spare = R() < .5 ? [R.pick(final)] : [], away = { 1: [], 2: [], 3: [], 4: [], 5: [] };
    for (const [n, k] of [[1, 3], [2, 1], [3, 1]]) { const can = R.shuffle([...thieves.slice(n), ...spare]); if (can.length < k) return null; away[n] = can.slice(0, k); }
    const casts = {}; for (let n = 1; n <= 5; n++) casts[n] = R.shuffle(all.filter(s => !thieves.slice(0, n - 1).includes(s) && !away[n].includes(s)));
    const order = R.shuffle(['hair', 'height', 'hand', 'scent']);
    const fits = final.filter(s => order.every(a => who[s][a] === who[magpie][a])); if (fits.length) return null;   // the four timers can name the Magpie
    if (final.some(s => order.slice(0, 1).every(a => who[s][a] !== who[magpie][a])) && final.every(s => who[s][order[0]] !== who[magpie][order[0]])) return null;   // but the first one can't
    const grand = R.pick(Object.keys(D.GRAND)), here = final.filter(s => !spare.includes(s));
    const w = { seed, magpie, thieves, final, who, away, casts, timers: order, grand, talk: { 1: { not: here[0] }, 2: { not: away[2].includes(thieves[3]) ? thieves[2] : thieves[3] }, 3: { not: here[1] }, 4: { fate: D.GRAND[grand].fate } }, nights: {} };
    const used = { liars: [], hide: null, tool: null };
    for (let n = 1; n <= 5; n++) { const c = build(w, n, used); if (!c) return null; w.nights[n] = c; if (c.liar) used.liars.push(c.liar); used.hide = c.hide; used.tool = c.tool; }
    return w;
  }
  const make = (seed, night) => week(seed).nights[night];

  function build(w, night, used) {
    const { seed } = w, last = night === 5, R = rng(`${seed}/${night}`), pool = Object.keys(D.TWISTS).filter(t => !(last && t === 'planted'));
    const twists = night === 1 ? [] : night === 2 ? [R.pick(['blackout', 'ferry', 'locked', 'restless'])] : last ? R.shuffle(pool).slice(0, 2) : [R.pick(pool)];
    const planted = twists.includes('planted'), cast = w.casts[night], culprit = last ? w.magpie : w.thieves[night - 1], inn = R.shuffle(cast.filter(s => s !== culprit));

    /* 1. The marks the thief leaves behind. On the last night there are only two, and they don't settle it on their own. */
    let tr, marks;
    for (let tries = 0; ; tries++) {
      if (tries > 150) return null;
      tr = {}; for (const s of cast) tr[s] = { ...w.who[s], shoes: R.pick(D.TRAITS.shoes.values) };
      marks = R.shuffle(Object.keys(D.TRAITS)).slice(0, last ? 2 : planted ? 4 : 3).map(t => ({ trait: t, value: tr[culprit][t] }));
      if (planted) { const fake = marks[R.int(0, 3)], others = [...new Set(cast.map(s => tr[s][fake.trait]))].filter(v => v !== fake.value); if (!others.length) continue; fake.value = R.pick(others); fake.fake = true; }
      const need = planted ? 2 : 1, miss = s => marks.filter(m => tr[s][m.trait] !== m.value).length, left = inn.filter(s => miss(s) < need).length;
      if (last ? !left : left) continue;
      if (marks.some(m => cast.filter(s => tr[s][m.trait] === m.value).length < 2)) continue;   // no single mark gives it away
      break;
    }

    /* 2. How it was done, where the loot went, and where everybody was at nine.
          Nobody innocent is ever in the hiding room, and the two witnesses are always somewhere they could hear from. */
    const treasure = rng(`${seed}/treasures`).shuffle(Object.keys(D.TREASURES))[night - 1];
    let tool, hide, alibi, state, liar, truth, ears, feet, dump;
    for (let tries = 0; ; tries++) {
      if (tries > 150) return null;
      tool = R.pick(Object.keys(D.TOOLS).filter(t => t !== used.tool)); hide = R.pick(Object.keys(D.HIDES).filter(h => h !== used.hide && !(D.HIDES[h].slim && D.TREASURES[treasure].big)));
      const den = D.HIDES[hide].room, rooms = R.shuffle(Object.keys(D.ROOMS).filter(r => r !== 'gallery' && r !== den)), all = rooms.slice();
      alibi = {}; state = {}; liar = truth = dump = null;
      const take = () => rooms.pop(), pair = (a, b) => { const r = take(); alibi[a] = { room: r, with: b }; alibi[b] = { room: r, with: a }; state[r] = 'occupied'; };
      const cr = take(); alibi[culprit] = { room: cr, lie: true }; state[cr] = 'empty';
      let rest = inn.slice();
      if (night > 1) { liar = rest.find(s => !used.liars.includes(s)); if (!liar) return null; rest = rest.filter(s => s !== liar); const lr = take(); truth = take(); alibi[liar] = { room: lr, lie: true, truth }; state[lr] = 'empty'; state[truth] = 'occupied'; }
      pair(rest[0], rest[1]); rest = rest.slice(2);
      if (rest.length === 2 && R() < .5) { pair(rest[0], rest[1]); rest = []; }
      rest.forEach((s, i) => { const r = take(); alibi[s] = { room: r }; state[r] = i === 0 && night > 1 && !last ? 'unclear' : 'occupied'; });
      if (den !== 'gallery') state[den] = 'passed';
      if (rooms.length) { dump = take(); state[dump] = 'passed'; }   // the thief ducked in here too, to get rid of something
      for (const r of all) state[r] = state[r] || 'unclear';
      const at = s => alibi[s].truth || alibi[s].room, W = R.shuffle(inn), level = D.HIDES[hide].level;
      feet = W.find(s => at(s) === 'hall') || W.find(s => heardWay(level).includes(at(s)));
      ears = W.filter(s => s !== feet && EARSHOT.includes(at(s))).slice(0, night === 1 ? 2 : 1);
      if (feet && ears.length) break;
    }
    const T = D.TOOLS[tool], H = D.HIDES[hide], why = last ? null : R.pick(Object.keys(D.WHYS).filter(y => D.WHYS[y].topic === w.who[culprit].worry));
    const missing = [tool, ...R.shuffle(Object.keys(D.TOOLS).filter(t => t !== tool)).slice(0, night === 1 ? 1 : 2)];

    /* 3. Put the clues in the house. Locks and codes guard the Magpie's written orders; the thief's leavings are just lying about. */
    const hard = R.shuffle(['code', 'piano']), soft = R.shuffle(['letter', 'cipher']), clue = {}, slotClue = {}, puzzles = {};
    const orders = R.shuffle([...(last ? ['grudge'] : ['size']), 'metal', ...(night > 1 && !last ? ['tone'] : [])]);
    const active = orders.length === 2 ? [hard[0], soft[0]] : R() < .3 ? [...hard, soft[0]] : [hard[0], ...soft];
    const add = c => (clue[c.id] = c, c.id);
    let free = R.shuffle(allSlots());
    const locked = twists.includes('locked') ? R.pick(['library', 'study', 'attic', 'kitchen', 'conservatory', 'boathouse']) : null;
    const place = (c, ...tests) => { let i = -1; for (const ok of [...tests, () => true]) if ((i = free.findIndex(ok)) >= 0) break; const s = free.splice(i, 1)[0]; c.room = s.room; c.near = s.near; slotClue[`${s.room}.${s.id}`] = add(c); return c; };

    if (liar) place({ id: `secret:${liar}`, type: 'secret', who: liar }, s => s.room === truth);
    if (locked) place({ id: 'item:key', type: 'item', item: 'key', opens: locked }, s => s.room !== locked && s.room !== 'gallery');
    marks = R.shuffle(marks).map((c, i) => ({ id: `trait:${c.trait}`, type: 'trait', ...c, i }));
    marks.forEach((c, i) => place(c, ...(i === 0 ? [s => s.room === 'gallery'] : i === 1 && dump ? [s => s.room === dump] : []), s => s.room !== 'gallery'));
    place({ id: 'touch', type: 'touch', value: H.touch }, s => s.room !== 'gallery' && s.room !== H.room);
    if (night > 1 && !last) place({ id: 'topic', type: 'topic', value: D.WHYS[why].topic }, s => s.room !== 'gallery');
    const what = { size: { value: T.size }, metal: { value: H.metal }, tone: { value: why && D.WHYS[why].tone }, grudge: { value: D.GRAND[w.grand].grudge } };
    orders.forEach((o, i) => { puzzles[active[i]] = add({ id: o, type: o, ...what[o], room: roomOf(active[i]) }); });
    if (last) { puzzles.wires = add({ id: 'fate', type: 'fate', value: D.GRAND[w.grand].fate, room: 'boathouse' }); w.timers.forEach((a, i) => add({ id: `mag:${a}`, type: 'mag', trait: a, value: w.who[w.magpie][a], night: i + 1 })); }
    else puzzles.wires = add({ id: `mag:${w.timers[night - 1]}`, type: 'mag', trait: w.timers[night - 1], value: w.who[w.magpie][w.timers[night - 1]], night, room: 'boathouse' });
    if (last) for (const s of inn) { const n = [1, 2, 3].find(k => w.away[k].includes(s)); if (n) add({ id: `absent:${s}`, type: 'absent', who: s, night: n }); const t = [1, 2, 3].find(k => w.talk[k].not === s); if (t) add({ id: `not:${s}`, type: 'not', who: s, by: w.thieves[t - 1] }); }
    const counts = {};
    for (const [r, c] of Object.entries(D.COUNTS)) counts[r] = R.int(c.min, c.max);
    const codeRooms = R.shuffle(Object.keys(D.COUNTS)).slice(0, 3);
    if (puzzles.code) place({ id: 'item:code', type: 'item', item: 'code', rooms: codeRooms });
    const tune = [...Array(6)].map(() => R.int(0, 7));
    if (puzzles.piano) place({ id: 'item:sheet', type: 'item', item: 'sheet', tune });

    add({ id: 'mark', type: 'mark', value: T.mark, room: 'gallery' });
    add({ id: 'level', type: 'level', value: H.level, room: 'hall' });
    for (const r of Object.keys(state)) add({ id: `state:${r}`, type: 'state', room: r, value: state[r] });
    for (const t of Object.keys(D.TOOLS)) add({ id: `tool:${t}`, type: 'tool', tool: t, value: missing.includes(t) ? 'gone' : 'there', room: Object.keys(D.SPOTS).find(r => Object.values(D.SPOTS[r]).some(s => s.tool === t)) });

    /* 4. What everyone says. Everyone is truthful about what they saw, what they heard and what's worrying them; some lie about where they were. */
    for (const s of cast) {
      add({ id: `alibi:${s}`, type: 'alibi', who: s, room: alibi[s].room, with: alibi[s].with });
      add({ id: `watch:${s}`, type: 'watch', who: s, ...tr[s] });
      add({ id: `worry:${s}`, type: 'worry', who: s, value: tr[s].worry });
      if (ears.includes(s)) add({ id: `heard:${s}`, type: 'noise', who: s, value: T.noise });
      else if (s === feet) add({ id: `heard:${s}`, type: 'way', who: s, value: H.level });
      else add({ id: `heard:${s}`, type: 'gossip', who: s, about: R.pick(cast.filter(x => x !== s)) });
      if (s === liar) add({ id: `confront:${s}`, type: 'confession', who: s, truth });
      if (s === culprit) add({ id: `confront:${s}`, type: 'caught', who: s });
    }

    const minutes = [0, 205, 215, 215, 210, 190][night] - (twists.includes('ferry') ? 30 : 0);
    const perm = R.shuffle(Object.keys(D.ROOMS));
    const homes = p => { const Q = rng(`${seed}/${night}/walk${p}`); const o = p ? Q.shuffle(Object.keys(D.ROOMS)) : perm; const m = {}; cast.forEach((s, i) => { m[o[i]] = s; }); return m; };
    return { seed, night, last, week: w, twists, planted, cast, culprit, tool, hide, treasure, why: last ? w.grand : why, traits: tr, alibi, state, liar, truth, dump, missing, puzzles, slotClue, clue, counts, codeRooms, code: codeRooms.map(r => counts[r]), tune, locked, minutes, homes,
      cipher: [R.int(3, 23), R.int(3, 23)], wires: R.int(1, 1e9), tear: R.int(1, 1e9) };
  }
  /* The reasons on offer tonight. The first night is a warm-up without that question. */
  const reasons = c => c.night === 1 ? null : c.last ? D.GRAND : D.WHYS;

  /* Everything that happened, in order, and which clues prove each step. */
  function timeline(c) {
    const S = D.SUSPECTS[c.culprit], n = S.name, T = D.TOOLS[c.tool], H = D.HIDES[c.hide], t = D.TREASURES[c.treasure].name, room = r => D.ROOMS[r].in, he = S.they;
    const all = f => Object.keys(c.clue).filter(k => f(c.clue[k])), P = 'the ' + 'Magpie', toolRoom = c.clue[`tool:${c.tool}`].room, marks = all(k => k.type === 'trait').map(k => c.clue[k]);
    const out = [];
    out.push({ at: 'Supper', text: `${n} slips away from the table and borrows ${T.a} from ${D.ROOMS[toolRoom].the}. ${c.last ? `Then ${he} goes down to the boathouse and winds a clockwork timer in the fuse box.` : `Down in the boathouse, ${P} winds a clockwork timer in the fuse box.`}`, proof: [`tool:${c.tool}`, ...all(k => k.type === 'size'), ...(c.last ? ['fate'] : [c.puzzles.wires])] });
    out.push({ at: '9.00', text: 'The timer runs down and every light in the house goes out.', proof: [] });
    out.push({ at: '9.01', text: `${cap(he)} ${{ prised: 'bends the frame of the case until it springs open', picked: 'scratches away at the lock until it gives', clean: 'opens the lock without leaving a mark' }[T.mark]}. ${T.noise === 'loud' ? 'It makes a noise.' : 'It doesn’t make a sound.'}`, proof: ['mark', ...all(k => k.type === 'noise')] });
    out.push({ at: '9.03', text: `${cap(he)} runs through the hall and ${{ up: 'up the stairs', ground: 'keeps to the ground floor', out: 'out of the front door into the storm' }[H.level]}.`, proof: ['level', ...all(k => k.type === 'way')] });
    out.push({ at: '9.05', text: `${cap(t)} goes into ${H.a}, just as the lights come back.`, proof: ['touch', 'metal', ...(c.state[H.room] === 'passed' ? [`state:${H.room}`] : [])] });
    const drops = {}; marks.forEach(m => { (drops[m.room] = drops[m.room] || []).push(m); });
    out.push({ at: '9.10', text: `${cap(he)} gets rid of everything ${he} touched, a piece at a time: ${list(Object.keys(drops).map(room), 'and')}.${c.planted ? ` One piece, ${D.TRAITS[marks.find(m => m.fake).trait].title[marks.find(m => m.fake).value].toLowerCase()}, is a fake, meant for somebody else.` : ''}`, proof: marks.map(m => m.id) });
    out.push({ at: '9.30', text: `You arrive. ${n} tells you ${he} was ${room(c.alibi[c.culprit].room)} at nine. Nobody was.`, proof: [`alibi:${c.culprit}`, `state:${c.alibi[c.culprit].room}`] });
    return out;
  }

  /* Who can still be the Magpie, and why the others can't. facts: ids of what's been learnt so far. */
  function magpieBoard(c, facts, met) {
    const w = c.week, out = {}, F = new Set(facts);
    w.thieves.slice(0, c.night - 1).forEach((s, i) => { out[s] = { why: 'caught', night: i + 1 }; });
    for (const s of Object.keys(w.who)) {
      if (out[s]) continue;
      const n = [1, 2, 3, 4].find(k => k < c.night && w.away[k].includes(s)); if (n) { out[s] = { why: 'away', night: n }; continue; }
      if (F.has(`not:${s}`)) { out[s] = { why: 'word' }; continue; }
      const m = w.timers.find(a => F.has(`mag:${a}`) && (a === 'hair' || a === 'height' || met.includes(s)) && w.who[s][a] !== w.who[w.magpie][a]); if (m) out[s] = { why: 'mark', trait: m };
    }
    return { out, left: Object.keys(w.who).filter(s => !out[s]) };
  }

  /* What do these clues prove? Returns the options still standing, and a reason for each one ruled out. */
  function infer(c, known, searched = {}) {
    const has = id => known.has(id), all = [...known].map(id => c.clue[id]).filter(Boolean);
    const Y = reasons(c), out = { who: {}, how: {}, where: {}, why: {} };
    const traits = all.filter(k => k.type === 'trait'), need = c.planted ? 2 : 1;
    for (const s of c.cast) {
      const a = c.clue[`alibi:${s}`];
      const seen = t => t === 'hair' || t === 'height' || has(`watch:${s}`);
      const miss = traits.filter(k => seen(k.trait) && c.traits[s][k.trait] !== k.value);
      if (miss.length >= need) out.who[s] = `trait:${miss[0].trait}`;
      const w = all.find(k => k.type === 'topic' && has(`worry:${s}`) && c.traits[s].worry !== k.value); if (w) out.who[s] = 'topic';
      if (c.last) { const m = all.find(k => k.type === 'mag' && seen(k.trait) && c.traits[s][k.trait] !== k.value); if (m) out.who[s] = m.id; for (const x of ['absent', 'not']) if (has(`${x}:${s}`)) out.who[s] = `${x}:${s}`; }
      if (has(a.id)) {
        if (a.with && has(`alibi:${a.with}`)) out.who[s] = `alibi:${a.with}`;
        if (has(`state:${a.room}`) && c.state[a.room] === 'occupied') out.who[s] = `state:${a.room}`;
        if (has(`secret:${s}`)) out.who[s] = `secret:${s}`;
      }
      if (has(`confront:${s}`) && c.clue[`confront:${s}`].type === 'confession') out.who[s] = `confront:${s}`;
    }
    for (const k of all) {
      if (k.type === 'mark' || k.type === 'size' || k.type === 'noise') for (const [t, v] of Object.entries(D.TOOLS)) if (v[k.type] !== k.value) out.how[t] = out.how[t] || k.id;
      if (k.type === 'tool' && k.value === 'there') out.how[k.tool] = k.id;
      const f = { level: 'level', way: 'level', touch: 'touch', metal: 'metal' }[k.type];
      if (f) for (const [h, v] of Object.entries(D.HIDES)) if (v[f] !== k.value) out.where[h] = out.where[h] || k.id;
      if (Y && ['tone', 'topic', 'fate', 'grudge'].includes(k.type)) for (const [y, v] of Object.entries(Y)) if (v[k.type] !== k.value) out.why[y] = out.why[y] || k.id;
    }
    for (const h of Object.keys(searched)) if (h !== c.hide) out.where[h] = 'search'; else for (const x of Object.keys(D.HIDES)) if (x !== h) out.where[x] = 'search';
    const left = { who: c.cast.filter(s => !out.who[s]), how: Object.keys(D.TOOLS).filter(t => !out.how[t]), where: Object.keys(D.HIDES).filter(h => !out.where[h]), why: Y ? Object.keys(Y).filter(y => !out.why[y]) : [null] };
    return { out, left, solved: left.who.length === 1 && left.how.length === 1 && left.where.length === 1 && left.why.length === 1 };
  }

  const list = (a, w = 'or') => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ` ${w} ` + a[a.length - 1];
  const cap = s => s[0].toUpperCase() + s.slice(1);

  /* Pin two clues together. Returns null if there's nothing between them, otherwise what it means:
     { id, title, text, cross: [[column, id]], tick: [[column, id]], lie, clear } */
  function relate(c, idA, idB) {
    if (idA === idB) return null;
    const a = c.clue[idA], b = c.clue[idB]; if (!a || !b) return null;
    const id = [idA, idB].sort().join('+');
    const nm = s => D.SUSPECTS[s].name;
    const pairOf = (x, y) => a.type === x && b.type === y ? [a, b] : a.type === y && b.type === x ? [b, a] : null;
    const res = (title, text, more = {}) => ({ id, a: idA, b: idB, title, text, cross: [], tick: [], ...more });
    let p;
    if ((p = pairOf('alibi', 'state')) && p[0].room === p[1].room) {
      const [s, r] = p;
      if (r.value === 'empty') return res(`${nm(s.who)} lied`, `${nm(s.who)} claims to have been ${D.ROOMS[r.room].in} at nine. The room says otherwise: it was empty. Ask them about it.`, { lie: s.who });
      if (r.value === 'occupied') return res(`${nm(s.who)}’s alibi holds`, `Somebody was ${D.ROOMS[r.room].in} at nine, just as ${nm(s.who)} says.${s.with ? ` That covers ${nm(s.with)} too.` : ''}`, { clear: s.who, cross: [['who', s.who], ...(s.with ? [['who', s.with]] : [])] });
      return res('No proof either way', `${nm(s.who)} may well have been ${D.ROOMS[r.room].in}, but nothing there can prove it.`);
    }
    if (a.type === 'alibi' && b.type === 'alibi' && a.with === b.who && b.with === a.who)
      return res('Two stories, one room', `${nm(a.who)} and ${nm(b.who)} vouch for each other, and their stories match.`, { clear: a.who, cross: [['who', a.who], ['who', b.who]] });
    if ((p = pairOf('alibi', 'secret')) && p[0].who === p[1].who)
      return res(`${nm(p[0].who)}’s little secret`, `${nm(p[0].who)} wasn’t ${D.ROOMS[p[0].room].in} at all, but ${D.ROOMS[c.truth].in}. Embarrassing, but it isn’t a crime.`, { clear: p[0].who, cross: [['who', p[0].who]] });
    if ((p = pairOf('state', 'secret')) && p[0].room === c.truth)
      return res('So that’s who it was', `Somebody was ${D.ROOMS[c.truth].in} at nine, and it was ${nm(p[1].who)}. Not stealing. Just embarrassed.`, { clear: p[1].who, cross: [['who', p[1].who]] });
    // Somebody who heard the music room can't have been out of earshot, whatever they say.
    for (const kind of ['noise', 'way']) if ((p = pairOf('alibi', kind)) && p[0].who === p[1].who) {
      const [s, h] = p, ok = (kind === 'noise' ? EARSHOT : heardWay(h.value)).includes(s.room);
      return ok ? res('That adds up', `${nm(s.who)} could have heard that from ${D.ROOMS[s.room].the}. It doesn’t prove they were there.`) : res(`${nm(s.who)} lied`, `You can’t hear the inside of the house from ${D.ROOMS[s.room].the}, not in this storm. So ${nm(s.who)} wasn’t where they said. Ask them about it.`, { lie: s.who });
    }
    if ((p = pairOf('state', 'trait')) && p[0].room === p[1].room && p[0].value === 'passed')
      return res('In and out', `Somebody came into ${D.ROOMS[p[0].room].the} soon after nine and left something behind: ${D.TRAITS[p[1].trait].title[p[1].value].toLowerCase()}. That was the thief. They may have hidden the treasure here too, or they may only have been tidying up.`);
    for (const kind of ['level', 'way', 'touch', 'metal']) if ((p = pairOf('state', kind)) && p[0].value === 'passed') {
      const [st, k] = p, h = Object.keys(D.HIDES).find(x => D.HIDES[x].room === st.room), H = D.HIDES[h], fits = H[kind === 'way' ? 'level' : kind] === k.value;
      return fits ? res(`${H.name}?`, `Somebody was in and out of ${D.ROOMS[st.room].the} soon after nine, and that fits ${H.a}. It could well be the hiding place.`)
        : res(`Not ${H.a}`, `Somebody was in and out of ${D.ROOMS[st.room].the} soon after nine, but that doesn’t fit ${H.a}. They must have been getting rid of something.`, { cross: [['where', h]] });
    }
    if ((p = pairOf('topic', 'worry'))) {
      const [t, s] = p, V = D.SUSPECTS[s.who];
      return s.value === t.value ? res(`${V.name} fits`, `${D.TOPIC[t.value].list}, and that’s what’s on ${V.name}’s mind: ${V.thing[s.value]}. Keep them on the list.`)
        : res(`Not ${V.name}`, `${D.TOPIC[t.value].list}. But ${V.name} is worrying about ${D.TOPIC[s.value].on}, so the Magpie was writing to somebody else.`, { cross: [['who', s.who]] });
    }
    if ((p = pairOf('mag', 'watch')) && c.last) {
      const [m, s] = p, say = D.TRAITS[m.trait].say;
      return s[m.trait] === m.value ? res(`${nm(s.who)} fits`, `${D.TIMER[m.trait].short(m.value)}. That matches ${nm(s.who)}. It isn’t proof, but keep them on the list.`)
        : res(`Not ${nm(s.who)}`, `${D.TIMER[m.trait].short(m.value)}. ${nm(s.who)}: ${say[s[m.trait]]}. It wasn’t them.`, { cross: [['who', s.who]] });
    }
    if ((p = pairOf('trait', 'watch'))) {
      const [t, s] = p, ok = s[t.trait] === t.value, say = D.TRAITS[t.trait].say;
      if (ok) return res(`${nm(s.who)} fits`, `${D.TRAITS[t.trait].list(t.value)}. That matches ${nm(s.who)}. It isn’t proof, but keep them on the list.`);
      return c.planted ? res(`${nm(s.who)} doesn’t match`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. But one mark tonight is a fake, so it takes two mismatches to rule anybody out.`, { strike: s.who })
        : res(`Not ${nm(s.who)}`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. It wasn’t them.`, { cross: [['who', s.who]] });
    }
    if (a.type === 'trait' && b.type === 'trait')
      return res('A picture of the thief', `${D.TRAITS[a.trait].list(a.value)} and ${D.TRAITS[b.trait].list(b.value).replace('The thief ', '')}. Look the guests over and see who matches.`);
    const Y = reasons(c), reason = k => ['tone', 'topic', 'fate', 'grudge'].includes(k.type);
    if (Y && reason(a) && reason(b)) {
      const no = Object.keys(Y).filter(y => Y[y][a.type] !== a.value || Y[y][b.type] !== b.value), yes = Object.keys(Y).filter(y => !no.includes(y));
      return res(c.last ? 'What the Magpie wanted' : 'So that’s the reason', `Put those together and there’s only one answer. ${c.last ? 'The Magpie did all this' : 'The thief did it'} ${list(yes.map(y => Y[y].a))}.`, { cross: no.map(y => ['why', y]) });
    }
    const how = k => ['mark', 'noise', 'size', 'tool'].includes(k.type), where = k => ['level', 'way', 'touch', 'metal'].includes(k.type);
    if (how(a) && how(b)) {
      if (a.type === 'tool' && b.type === 'tool') return null;
      if ((p = a.type === 'tool' ? [a, b] : b.type === 'tool' ? [b, a] : null)) {
        const [t, k] = p, T = D.TOOLS[t.tool], fits = T[k.type] === k.value;
        const why = { mark: D.MARKS[k.value] && D.MARKS[k.value].short, noise: k.value === 'loud' ? 'It was a noisy job' : 'It was a silent job', size: D.SIZE[k.value] && D.SIZE[k.value].short }[k.type];
        if (t.value === 'there') return res(`Not ${T.a}`, `${cap(T.a)} hasn’t been moved tonight.`, { cross: [['how', t.tool]] });
        return fits ? res(`${cap(T.a)} fits`, `${why}, and ${T.a} is missing. It could be the one.`) : res(`Not ${T.a}`, `${why}. That can’t be ${T.a}.`, { cross: [['how', t.tool]] });
      }
      const no = Object.keys(D.TOOLS).filter(t => D.TOOLS[t][a.type] !== a.value || D.TOOLS[t][b.type] !== b.value), yes = Object.keys(D.TOOLS).filter(t => !no.includes(t));
      return res('Narrowing down the tool', `Put those together and it has to be ${list(yes.map(t => D.TOOLS[t].a))}.`, { cross: no.map(t => ['how', t]) });
    }
    if (where(a) && where(b)) {
      const f = { level: 'level', way: 'level', touch: 'touch', metal: 'metal' };
      const no = Object.keys(D.HIDES).filter(h => D.HIDES[h][f[a.type]] !== a.value || D.HIDES[h][f[b.type]] !== b.value), yes = Object.keys(D.HIDES).filter(h => !no.includes(h));
      return res('Narrowing down the hiding place', `Put those together and it has to be ${list(yes.map(h => D.HIDES[h].a))}.`, { cross: no.map(h => ['where', h]) });
    }
    return null;
  }

  /* The most useful pair of clues the player holds but hasn't pinned yet. */
  function hint(c, known, pins, marks) {
    const ids = [...known]; let best = null, score = 0;
    for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) {
      const r = relate(c, ids[i], ids[j]);
      if (!r || pins[r.id]) continue;
      const fresh = r.cross.filter(([col, id]) => marks[`${col}.${id}`] !== 'x').length;
      const v = (r.lie ? 4 : 0) + (r.clear && fresh ? 3 : 0) + fresh + (r.strike ? 2 : 0);
      if (v > score) { score = v; best = r; }
    }
    return best;
  }

  const api = { rng, newSeed, make, week, reasons, timeline, magpieBoard, EARSHOT, heardWay, infer, relate, hint, NIGHTS, COST, START, allSlots, roomOf, list, cap };
  if (typeof module !== 'undefined') module.exports = api; else root.Case = api;
})(this);

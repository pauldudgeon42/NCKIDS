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

  const cache = {};
  function make(seed, night) {
    const key = `${seed}/${night}`;
    if (!cache[key]) { const away = [night - 1, night - 2].filter(n => n > 0).map(n => make(seed, n).culprit); if (Object.keys(cache).length > 60) for (const k in cache) delete cache[k]; cache[key] = build(seed, night, away); }
    return cache[key];
  }
  function build(seed, night, away) {
    const R = rng(`${seed}/${night}`);
    const pool = Object.keys(D.TWISTS);
    const twists = night === 1 ? [] : night === 2 ? [R.pick(['blackout', 'ferry', 'locked', 'restless'])]
      : night < 5 ? [R.pick(pool)] : R.shuffle(pool).slice(0, 2);
    const planted = twists.includes('planted'), hasLiar = night >= 2, n = night === 1 ? 5 : 6;

    /* 1. Who is here, who did it, and what tonight's traits are. Re-roll until the marks left behind point to exactly one guest. */
    let cast, culprit, tr, clues;
    for (let tries = 0; ; tries++) {
      cast = R.shuffle(Object.keys(D.SUSPECTS).filter(s => !away.includes(s))).slice(0, n);
      culprit = R.pick(cast);
      tr = {};
      for (const s of cast) tr[s] = { hair: D.SUSPECTS[s].hair, height: D.SUSPECTS[s].height, hand: R.pick(D.TRAITS.hand.values), shoes: R.pick(D.TRAITS.shoes.values), scent: R.pick(D.TRAITS.scent.values) };
      const types = R.shuffle(Object.keys(D.TRAITS)).slice(0, planted ? 4 : 3);
      clues = types.map(t => ({ trait: t, value: tr[culprit][t] }));
      if (planted) {
        const fake = clues[R.int(0, 3)];
        const others = [...new Set(cast.map(s => tr[s][fake.trait]))].filter(v => v !== fake.value);
        if (!others.length) continue;
        fake.value = R.pick(others); fake.fake = true;
      }
      const need = planted ? 2 : 1;
      const miss = s => clues.filter(c => tr[s][c.trait] !== c.value).length;
      if (cast.some(s => s !== culprit && miss(s) < need)) continue;
      if (clues.some(c => cast.filter(s => tr[s][c.trait] === c.value).length < 2)) continue;   // no single mark gives it away
      break;
    }

    /* 2. Where everyone was at nine. */
    const rooms = R.shuffle(Object.keys(D.ROOMS).filter(r => r !== 'gallery'));
    const inn = R.shuffle(cast.filter(s => s !== culprit));
    const alibi = {}, state = {};
    for (const r of rooms) state[r] = 'unclear';
    const take = () => rooms.pop();
    const pr = take(); alibi[inn[0]] = { room: pr, with: inn[1] }; alibi[inn[1]] = { room: pr, with: inn[0] };
    state[pr] = 'occupied';
    const cr = take(); alibi[culprit] = { room: cr, lie: true }; state[cr] = 'empty';
    let liar = null, truth = null;
    let rest = inn.slice(2);
    if (hasLiar) { liar = rest.pop(); const lr = take(); truth = take(); alibi[liar] = { room: lr, lie: true, truth }; state[lr] = 'empty'; state[truth] = 'occupied'; }
    rest.forEach((s, i) => { const r = take(); alibi[s] = { room: r }; state[r] = i === 0 && hasLiar ? 'unclear' : 'occupied'; });

    /* 3. How it was done and where the loot went. */
    const tool = R.pick(Object.keys(D.TOOLS)), hide = R.pick(Object.keys(D.HIDES)), treasure = rng(`${seed}/treasures`).shuffle(Object.keys(D.TREASURES))[night - 1];
    const T = D.TOOLS[tool], H = D.HIDES[hide];
    const missing = [tool, ...R.shuffle(Object.keys(D.TOOLS).filter(t => t !== tool)).slice(0, night === 1 ? 1 : 2)];

    /* 4. Put the clues in the house. */
    const boxes = R.shuffle(['code', 'piano', 'wires']), notes = R.shuffle(['letter', 'cipher']);
    const active = R() < 0.35 ? [boxes[0], boxes[1], notes[0]] : [boxes[0], notes[0], notes[1]];
    const puzzles = {};
    const slotClue = {}, clue = {};
    const add = c => (clue[c.id] = c, c.id);
    let free = R.shuffle(allSlots());
    const locked = twists.includes('locked') ? R.pick(['library', 'study', 'attic', 'kitchen', 'conservatory', 'boathouse']) : null;
    const place = (c, ok = () => true) => { const i = free.findIndex(ok); const s = free.splice(i, 1)[0]; c.room = s.room; c.near = s.near; slotClue[`${s.room}.${s.id}`] = add(c); return c; };

    if (hasLiar) place({ id: `secret:${liar}`, type: 'secret', who: liar }, s => s.room === truth);
    if (locked) place({ id: 'item:key', type: 'item', item: 'key', opens: locked }, s => s.room !== locked && s.room !== 'gallery');
    clues = R.shuffle(clues).map((c, i) => ({ id: `trait:${c.trait}`, type: 'trait', ...c, i }));
    clues[0].room = roomOf(active[0]); clues[0].near = { code: 'in the locked drawer', piano: 'inside the piano', wires: 'behind the fuse box' }[active[0]];
    puzzles[active[0]] = add(clues[0]);
    place(clues[1], s => s.room === 'gallery');
    clues.slice(2).forEach(c => place(c, s => s.room !== 'gallery'));
    place({ id: 'touch', type: 'touch', value: H.touch }, s => s.room !== 'gallery' && s.room !== H.room);
    const [pa, pb] = R.shuffle(active.slice(1));
    puzzles[pa] = add({ id: 'size', type: 'size', value: T.size, room: roomOf(pa) });
    puzzles[pb] = add({ id: 'metal', type: 'metal', value: H.metal, room: roomOf(pb) });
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

    /* 5. What everyone says. Everyone is truthful about what they saw and heard; some lie about where they were. */
    const witness = R.shuffle(inn);
    const nNoise = night === 1 ? 2 : 1;
    for (const s of cast) {
      add({ id: `alibi:${s}`, type: 'alibi', who: s, room: alibi[s].room, with: alibi[s].with });
      add({ id: `watch:${s}`, type: 'watch', who: s, ...tr[s] });
      add({ id: `motive:${s}`, type: 'motive', who: s });
      const k = witness.indexOf(s);
      if (k >= 0 && k < nNoise) add({ id: `heard:${s}`, type: 'noise', who: s, value: T.noise });
      else if (k === nNoise) add({ id: `heard:${s}`, type: 'way', who: s, value: H.level });
      else add({ id: `heard:${s}`, type: 'gossip', who: s, about: R.pick(cast.filter(x => x !== s)) });
      if (s === liar) add({ id: `confront:${s}`, type: 'confession', who: s, truth });
      if (s === culprit) add({ id: `confront:${s}`, type: 'caught', who: s });
    }

    let minutes = [0, 195, 195, 190, 185, 180][night] - (twists.includes('ferry') ? 30 : 0);
    const perm = R.shuffle(Object.keys(D.ROOMS));
    const homes = p => { const Q = rng(`${seed}/${night}/walk${p}`); const o = p ? Q.shuffle(Object.keys(D.ROOMS)) : perm; const m = {}; cast.forEach((s, i) => { m[o[i]] = s; }); return m; };
    return { seed, night, twists, planted, cast, culprit, tool, hide, treasure, traits: tr, alibi, state, liar, truth, missing, puzzles, slotClue, clue, counts, codeRooms, code: codeRooms.map(r => counts[r]), tune, locked, minutes, homes,
      cipher: [R.int(3, 23), R.int(3, 23)], wires: R.int(1, 1e9), tear: R.int(1, 1e9) };
  }

  /* What do these clues prove? Returns the options still standing, and a reason for each one ruled out. */
  function infer(c, known, searched = {}) {
    const has = id => known.has(id), all = [...known].map(id => c.clue[id]).filter(Boolean);
    const out = { who: {}, how: {}, where: {} };
    const traits = all.filter(k => k.type === 'trait'), need = c.planted ? 2 : 1;
    for (const s of c.cast) {
      const a = c.clue[`alibi:${s}`];
      const seen = t => t === 'hair' || t === 'height' || has(`watch:${s}`);
      const miss = traits.filter(k => seen(k.trait) && c.traits[s][k.trait] !== k.value);
      if (miss.length >= need) out.who[s] = `trait:${miss[0].trait}`;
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
    }
    for (const h of Object.keys(searched)) if (h !== c.hide) out.where[h] = 'search'; else for (const x of Object.keys(D.HIDES)) if (x !== h) out.where[x] = 'search';
    const left = { who: c.cast.filter(s => !out.who[s]), how: Object.keys(D.TOOLS).filter(t => !out.how[t]), where: Object.keys(D.HIDES).filter(h => !out.where[h]) };
    return { out, left, solved: left.who.length === 1 && left.how.length === 1 && left.where.length === 1 };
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
    if ((p = pairOf('trait', 'watch'))) {
      const [t, s] = p, ok = s[t.trait] === t.value, say = D.TRAITS[t.trait].say;
      if (ok) return res(`${nm(s.who)} fits`, `${D.TRAITS[t.trait].list(t.value)}. That matches ${nm(s.who)}. It isn’t proof, but keep them on the list.`);
      return c.planted ? res(`${nm(s.who)} doesn’t match`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. But one mark tonight is a fake, so it takes two mismatches to rule anybody out.`, { strike: s.who })
        : res(`Not ${nm(s.who)}`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. It wasn’t them.`, { cross: [['who', s.who]] });
    }
    if (a.type === 'trait' && b.type === 'trait')
      return res('A picture of the thief', `${D.TRAITS[a.trait].list(a.value)} and ${D.TRAITS[b.trait].list(b.value).replace('The thief ', '')}. Look the guests over and see who matches.`);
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

  const api = { rng, newSeed, make, infer, relate, hint, NIGHTS, COST, START, allSlots, roomOf, list, cap };
  if (typeof module !== 'undefined') module.exports = api; else root.Case = api;
})(this);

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
  /* What gives the Magpie away. A timer in the fuse box shows one of these each night. */
  const SIGNS = ['hair', 'height', 'hand', 'scent', 'place'];
  /* Who could still be the Magpie at the start of night n, for somebody who found everything on the nights before. */
  const standing = (w, n) => Object.keys(w.who).filter(s => !w.thieves.slice(0, n - 1).includes(s) && ![1, 2, 3, 4].some(k => k < n && (w.away[k].includes(s) || (w.nights[k] && toldOn(w.nights[k], s)))) && w.timers.slice(0, n - 1).every(a => w.who[s][a] === w.who[w.magpie][a]));
  const toldOn = (c, s) => { const k = c.clue[`heard:${s}`]; return !!k && k.type === 'gossip' && k.about === c.culprit; };

  function plan(seed, t) {
    const R = rng(`${seed}/week/${t}`), V = D.SUSPECTS, magpie = rng(`${seed}/magpie`).pick(Object.keys(V)), others = R.shuffle(Object.keys(V).filter(s => s !== magpie)), same = (s, a) => V[s][a] === V[magpie][a], who = {}, grand = R.pick(Object.keys(D.GRAND));
    // One of the last night's innocents, the twin, matches every timer but the last, so the week never gives the Magpie away before the last night.
    // Somebody else, the third, matches the first three, so there's more than one other name on the Magpie's page until late in the week.
    const LOOKS = ['hair', 'height', 'place'], pairs = SIGNS.flatMap(a => others.filter(s => LOOKS.every(b => same(s, b) === (a !== b))).map(s => [a, s])); if (!pairs.length) return null;
    const lastSign = R.pick([...new Set(pairs.map(q => q[0]))]), twin = R.pick(pairs.filter(q => q[0] === lastSign))[1], timers = [...R.shuffle(SIGNS.filter(a => a !== lastSign)), lastSign], early = timers.slice(0, 3);
    const third = others.find(s => s !== twin && LOOKS.every(a => !early.includes(a) || same(s, a))); if (!third) return null;
    // Hands and scents are dealt out like cards, so they always tell some guests from others.
    const deal = a => {
      const n = R.shuffle(D.TRAITS[a].values), pack = R.shuffle([magpie, ...others].map((_, i) => n[i % n.length])), out = {}, draw = ok => { const i = pack.findIndex(ok); return i < 0 ? null : pack.splice(i, 1)[0]; };
      const mine = out[magpie] = draw(() => true); out[twin] = draw(v => (v === mine) === (a !== lastSign)); out[third] = draw(v => !early.includes(a) || v === mine); for (const s of others) if (!(s in out)) out[s] = draw(() => true); return out;
    };
    const hand = deal('hand'), scent = deal('scent'); if ([hand, scent].some(x => Object.values(x).includes(null))) return null;
    for (const s of [magpie, ...others]) who[s] = { hair: V[s].hair, height: V[s].height, place: V[s].place, hand: hand[s], scent: scent[s], worry: R.pick(['money', 'past', 'future']) };
    who[magpie].worry = grand === 'profit' ? 'money' : R.pick(['past', 'future']);   // what's on the Magpie's mind fits what the Magpie wants
    const rest = others.filter(s => s !== twin && s !== third), queue = R() < .5 ? [...rest.slice(0, 3), third, ...rest.slice(3)] : [...rest, third], thieves = queue.slice(0, 4), spare = queue.slice(4), final = R.shuffle([twin, ...spare]), all = [magpie, ...others];
    const w = { seed, magpie, thieves, final, who, grand, twin, third, timers, away: { 1: [], 2: [], 3: [], 4: [], 5: [] }, casts: {}, talk: {}, nights: {} };
    // Who stays away on the first three nights: never the Magpie, never that night's thief, and never that lookalike.
    const roomy = () => standing(w, 2).length > 3 && standing(w, 3).length > 2 && standing(w, 4).length > 2;   // enough names left on the Magpie's page to keep the week interesting
    for (let k = 0; ; k++) {
      if (k > 20) return null;
      for (const [n, k] of [[1, 3], [2, 1], [3, 1]]) w.away[n] = R.shuffle([...thieves.slice(n), ...spare]).slice(0, k);
      if (!(w.away[1].includes(thieves[1]) && R() < .85) && roomy()) break;   // a thief who only just arrived shouldn't be the rule
    }
    for (let n = 1; n <= 5; n++) w.casts[n] = R.shuffle(all.filter(s => !thieves.slice(0, n - 1).includes(s) && !w.away[n].includes(s)));
    const used = { liars: [], hide: null, tool: null };
    for (let n = 1; n <= 5; n++) { const c = build(w, n, used); if (!c) return null; w.nights[n] = c; if (c.liar) used.liars.push(c.liar); used.hide = c.hide; used.tool = c.tool; }
    if (!roomy()) return null;   // gossip can clear people too
    // What a thief will tell you if you let them talk: somebody it can't be, who's still on the page and was there that night, or something they noticed,
    // or a head start on the next night. None of it ever rules out the lookalike, or the last night would be over before it began.
    // The fourth knows what the Magpie has against Lady Gullwick.
    for (const n of [1, 2, 3]) { const said = Object.values(w.talk).map(x => x.not), page = standing(w, n + 1).filter(s => !said.includes(s)), not = page.length > [0, 4, 3, 2][n] && R.shuffle(page).find(s => s !== twin && s !== magpie && w.casts[n].includes(s)); const a = w.timers[4], sign = !Object.values(w.talk).some(x => x.sign) && who[twin][a] === who[magpie][a];
      w.talk[n] = not ? { not } : sign ? { sign: a } : { next: Object.values(w.talk).filter(x => x.next).length % 2 === (rng(seed)() < .5 ? 0 : 1) ? 'size' : 'metal' };
      const k = w.talk[n].next, c = w.nights[n + 1]; if (k) c.clue['tip:next'] = { id: 'tip:next', type: k, value: k === 'size' ? D.TOOLS[c.tool].size : D.HIDES[c.hide].metal, from: 'tip', by: thieves[n - 1] }; }
    w.talk[4] = { grudge: D.GRAND[grand].grudge };
    for (const s of spare) { const n = [1, 2, 3, 4].find(k => toldOn(w.nights[k], s)); if (n) { const c = w.nights[5]; c.clue[`pointed:${s}`] = { id: `pointed:${s}`, type: 'pointed', who: s, night: n }; } }
    for (const n of [1, 2, 3]) { const s = w.talk[n].not; if (s && final.includes(s)) w.nights[5].clue[`not:${s}`] = { id: `not:${s}`, type: 'not', who: s, by: thieves[n - 1] }; }
    return w;
  }
  const make = (seed, night) => week(seed).nights[night];

  function build(w, night, used) {
    const { seed } = w, last = night === 5, R = rng(`${seed}/${night}`), pool = Object.keys(D.TWISTS).filter(t => !(last && t === 'planted'));
    const twists = night === 1 ? [] : night === 2 ? [R.pick(['blackout', 'ferry', 'locked', 'restless'])] : last ? R.shuffle(pool).slice(0, 2) : [R.pick(pool)];
    const planted = twists.includes('planted'), cast = w.casts[night], culprit = last ? w.magpie : w.thieves[night - 1], inn = R.shuffle(cast.filter(s => s !== culprit));
    const locked = twists.includes('locked') ? R.pick(['library', 'study', 'attic', 'kitchen', 'conservatory', 'boathouse']) : null;

    /* 1. The marks the thief leaves behind. On the last night there are only two, and they don't settle it on their own. */
    let tr, marks;
    for (let tries = 0; ; tries++) {
      if (tries > 150) return null;
      tr = {}; for (const s of cast) tr[s] = { ...w.who[s], shoes: R.pick(D.SUSPECTS[s].shoes) };
      marks = R.shuffle(Object.keys(D.TRAITS)).slice(0, last ? 2 : planted ? 4 : 3).map(t => ({ trait: t, value: tr[culprit][t] }));
      if (planted) { const fake = marks[R.int(0, 3)], others = [...new Set(cast.map(s => tr[s][fake.trait]))].filter(v => v !== fake.value); if (!others.length) continue; fake.value = R.pick(others); fake.fake = true; }
      const need = planted ? 2 : 1, miss = s => marks.filter(m => tr[s][m.trait] !== m.value).length, left = inn.filter(s => miss(s) < need);
      if (last ? !left.length || left.some(s => w.timers.every(a => tr[s][a] === tr[culprit][a])) : left.length) continue;
      if (marks.some(m => cast.filter(s => tr[s][m.trait] === m.value).length < 2)) continue;   // no single mark gives it away
      break;
    }
    marks = R.shuffle(marks).map((c, i) => ({ id: `trait:${c.trait}`, type: 'trait', ...c, i }));

    /* 2. How it was done, where the loot went, and where everybody was at nine.
          Nobody innocent is ever in the hiding room, the two witnesses are always somewhere they could hear from,
          and the thief's leavings only turn up in rooms where nothing says otherwise. */
    const treasure = rng(`${seed}/treasures`).shuffle(Object.keys(D.TREASURES))[night - 1];
    let tool, hide, alibi, state, liar, truth, ears, feet, dump, free, slotClue, laid;
    const lay = (c, ...tests) => { let i = -1; for (const ok of tests) if ((i = free.findIndex(ok)) >= 0) break; if (i < 0) return false; const s = free.splice(i, 1)[0]; c.room = s.room; c.near = s.near; slotClue[`${s.room}.${s.id}`] = c.id; laid.push(c); return true; };
    for (let tries = 0; ; tries++) {
      if (tries > 300) return null;
      tool = R.pick(Object.keys(D.TOOLS).filter(t => t !== used.tool)); hide = R.pick(Object.keys(D.HIDES).filter(h => h !== used.hide && !(D.HIDES[h].slim && D.TREASURES[treasure].big)));
      const den = D.HIDES[hide].room, level = D.HIDES[hide].level, rooms = R.shuffle(Object.keys(D.ROOMS).filter(r => r !== 'gallery' && r !== den)), all = rooms.slice();
      alibi = {}; state = {}; liar = truth = dump = null; laid = []; slotClue = {}; free = R.shuffle(allSlots());
      const take = not => { const i = rooms.findIndex(r => r !== not); return rooms.splice(i, 1)[0]; }, pair = (a, b) => { const r = take(); alibi[a] = { room: r, with: b }; alibi[b] = { room: r, with: a }; state[r] = 'occupied'; };
      let rest = inn.slice();
      // Everybody but the thief tells the truth about nine o'clock, apart from one guest a night with something silly to hide. Never the Magpie: that would stand out later.
      if (night > 1) {
        const can = rest.filter(s => s !== w.magpie && !used.liars.includes(s) && (last || s !== w.twin)); liar = can[0]; if (!liar) return null;
        rest = rest.filter(s => s !== liar); const lr = take(); truth = take('hall'); alibi[liar] = { room: lr, lie: true, truth }; state[lr] = 'empty'; state[truth] = 'occupied';
      }
      pair(rest[0], rest[1]); rest = rest.slice(2);
      if (rest.length === 2 && R() < .5) { pair(rest[0], rest[1]); rest = []; }
      rest.forEach((s, i) => { const r = take(); alibi[s] = { room: r }; state[r] = night === 1 ? (i === 0 && R() < .6 ? 'unclear' : 'occupied') : i === 0 || night === 2 ? 'unclear' : 'occupied'; });
      // The thief's lie. Sometimes it's an empty room; sometimes they name a companion, who says otherwise; sometimes they've heard something nobody could hear from there.
      const cr = take(), bluff = night === 1 && !rest.length || R() < .35, chatty = R() < .45, mate = bluff && R.pick(inn.filter(s => s !== liar && alibi[s].room !== cr));
      const outed = !!mate || (chatty && !EARSHOT.includes(cr));
      alibi[culprit] = { room: cr, lie: true, ...(mate ? { with: mate } : {}) }; state[cr] = outed && Object.values(state).includes('unclear') && R() < .5 ? 'unclear' : 'empty';   // never the only guest whose story can't be checked
      // The harmless fibber may name a companion too, so a story two people disagree about isn't always the thief's.
      const chum = liar && R() < .4 && R.pick(inn.filter(s => s !== liar && s !== mate && alibi[s].room !== alibi[liar].room)); if (chum) alibi[liar].with = chum;
      if (den !== 'gallery') state[den] = 'passed';
      if (rooms.length) { dump = take(); state[dump] = 'passed'; }   // the thief ducked in here too, to get rid of something
      if (den === 'gallery' && rooms.length > 1) state[take()] = 'passed';
      for (const r of all) state[r] = state[r] || 'unclear';
      const at = s => alibi[s].truth || alibi[s].room, W = R.shuffle(inn);
      if (night === 4) W.sort((a, b) => (a === w.third) - (b === w.third));   // so the third is free to drop a hint, just when it helps
      feet = W.find(s => at(s) === 'hall') || W.find(s => heardWay(level).includes(at(s)));
      ears = W.filter(s => s !== feet && EARSHOT.includes(at(s))).slice(0, night === 1 && !chatty ? 2 : 1);
      if (!feet || !ears.length) continue; if (chatty) ears.push(culprit);
      // Where things turned up. `open` rooms are the ones a thief could have been through soon after nine.
      const open = s => s.room === 'gallery' || state[s.room] === 'passed' || state[s.room] === 'unclear', passed = R.shuffle(Object.keys(state).filter(r => state[r] === 'passed'));
      if (liar && !lay({ id: `secret:${liar}`, type: 'secret', who: liar }, s => s.room === truth)) continue;
      if (locked && !lay({ id: 'item:key', type: 'item', item: 'key', opens: locked }, s => open(s) && s.room !== locked && s.room !== 'gallery')) continue;
      if (!lay({ id: 'touch', type: 'touch', value: D.HIDES[hide].touch }, s => state[s.room] === 'unclear', s => s.room === 'gallery' && den !== 'gallery')) continue;
      if (!marks.every((c, i) => lay(c, ...(i === 0 ? [s => s.room === 'gallery'] : i === 1 && (passed.length > 1 || R() < .5) ? [s => s.room === passed[0]] : []), s => open(s) && s.room !== 'gallery', open))) continue;
      if (night > 1 && !last && !lay({ id: 'topic', type: 'topic', value: w.who[culprit].worry }, s => open(s) && s.room !== 'gallery', open)) continue;
      break;
    }
    const T = D.TOOLS[tool], H = D.HIDES[hide], why = last ? null : R.pick(Object.keys(D.WHYS).filter(y => D.WHYS[y].topic === w.who[culprit].worry));
    const missing = [tool, ...R.shuffle(Object.keys(D.TOOLS).filter(t => t !== tool)).slice(0, night === 1 ? 1 : 2)];

    /* 3. Locks and codes guard the Magpie's written orders. */
    const hard = R.shuffle(['code', 'piano']), soft = R.shuffle(['letter', 'cipher']), clue = {}, puzzles = {}, grand = D.GRAND[w.grand];
    const orders = R.shuffle([...(last ? ['grudge'] : ['size']), 'metal', ...(night > 1 && !last ? ['tone'] : [])]);
    const active = orders.length === 2 ? [hard[0], soft[0]] : R() < .3 ? [...hard, soft[0]] : [hard[0], ...soft];
    const add = c => (clue[c.id] = c, c.id), place = c => { lay(c, () => true); };
    const what = { size: { value: T.size }, metal: { value: H.metal }, tone: { value: why && D.WHYS[why].tone }, grudge: { value: grand.grudge } };
    orders.forEach((o, i) => { puzzles[active[i]] = add({ id: o, type: o, ...what[o], room: roomOf(active[i]) }); });
    const sign = n => ({ id: `mag:${w.timers[n - 1]}`, type: 'mag', trait: w.timers[n - 1], value: w.who[w.magpie][w.timers[n - 1]], night: n, room: 'boathouse', ...(n === 4 ? { wedge: grand.fate } : {}) });
    if (last) {
      puzzles.wires = add({ id: 'fate', type: 'fate', value: grand.fate, room: 'boathouse', sign: `mag:${w.timers[4]}` }); for (let n = 1; n <= 5; n++) add(sign(n));
      add({ id: 'hint:fate', type: 'fate', value: grand.fate, from: 'page' }); add({ id: 'tip:grudge', type: 'grudge', value: grand.grudge, from: 'tip', by: w.thieves[3] });
      for (const s of inn) { const n = [1, 2, 3].find(k => w.away[k].includes(s)); if (n) add({ id: `absent:${s}`, type: 'absent', who: s, night: n }); }
    } else puzzles.wires = add(sign(night));
    const counts = {};
    for (const [r, c] of Object.entries(D.COUNTS)) counts[r] = R.int(c.min, c.max);
    const codeRooms = R.shuffle(Object.keys(D.COUNTS)).slice(0, 3), tune = [...Array(6)].map(() => R.int(0, 7));
    if (puzzles.code) place({ id: 'item:code', type: 'item', item: 'code', rooms: codeRooms });
    if (puzzles.piano) place({ id: 'item:sheet', type: 'item', item: 'sheet', tune });
    laid.forEach(add);

    add({ id: 'mark', type: 'mark', value: T.mark, room: 'gallery' });
    add({ id: 'level', type: 'level', value: H.level, room: 'hall' });
    for (const r of Object.keys(state)) add({ id: `state:${r}`, type: 'state', room: r, value: state[r], ...(state[r] === 'occupied' && cast.some(s => s !== culprit && alibi[s].with && alibi[s].room === r) ? { two: true } : {}) });
    for (const t of Object.keys(D.TOOLS)) add({ id: `tool:${t}`, type: 'tool', tool: t, value: missing.includes(t) ? 'gone' : 'there', room: Object.keys(D.SPOTS).find(r => Object.values(D.SPOTS[r]).some(s => s.tool === t)) });

    /* 4. What everyone says. Everyone is truthful about what they saw, what they heard and what's worrying them; some lie about where they were.
          The Magpie never points at the real thief, and neither does the lookalike. Now and then somebody else does. */
    const quiet = cast.filter(s => ![culprit, w.magpie, w.twin].includes(s) && !ears.includes(s) && s !== feet), tonight = w.timers[night - 1];
    const sharp = last || R() < (night === 4 ? .1 : .4) ? null : quiet.find(s => standing(w, night).includes(s) && w.who[s][tonight] === w.who[w.magpie][tonight]) || (R() < .35 ? quiet[0] : null);
    for (const s of R.shuffle(cast)) {
      add({ id: `alibi:${s}`, type: 'alibi', who: s, room: alibi[s].room, with: alibi[s].with });
      add({ id: `watch:${s}`, type: 'watch', who: s, ...tr[s] });
      add({ id: `worry:${s}`, type: 'worry', who: s, value: tr[s].worry });
      if (ears.includes(s)) add({ id: `heard:${s}`, type: 'noise', who: s, value: T.noise });
      else if (s === feet) add({ id: `heard:${s}`, type: 'way', who: s, value: H.level });
      else add({ id: `heard:${s}`, type: 'gossip', who: s, about: s === sharp ? culprit : R.pick(cast.filter(x => x !== s && x !== culprit)) });
      if (s === liar) add({ id: `confront:${s}`, type: 'confession', who: s, truth });
      if (s === culprit) add({ id: `confront:${s}`, type: 'caught', who: s });
      if (s === alibi[culprit].with || (liar && s === alibi[liar].with)) add({ id: `confront:${s}`, type: 'firm', who: s });
    }

    const minutes = [0, 205, 215, 215, 210, 200][night] - (twists.includes('ferry') ? 30 : 0);
    const perm = R.shuffle(Object.keys(D.ROOMS).filter(r => r !== locked));
    const homes = p => { const Q = rng(`${seed}/${night}/walk${p}`); const o = p ? Q.shuffle(perm) : perm; const m = {}; cast.forEach((s, i) => { m[o[i]] = s; }); return m; };
    return { seed, night, last, week: w, twists, planted, cast, culprit, tool, hide, treasure, why: last ? w.grand : why, traits: tr, alibi, state, liar, truth, dump, missing, puzzles, slotClue, clue, counts, codeRooms, code: codeRooms.map(r => counts[r]), tune, locked, minutes, homes,
      cipher: [R.int(3, 23), R.int(3, 23)], wires: R.int(1, 1e9), tear: R.int(1, 1e9) };
  }
  /* The reasons on offer tonight. The first night is a warm-up without that question. */
  const reasons = c => c.night === 1 ? null : c.last ? D.GRAND : D.WHYS;

  /* Everything that happened, in order, and which clues prove each step. */
  function timeline(c) {
    const S = D.SUSPECTS[c.culprit], n = S.name, T = D.TOOLS[c.tool], H = D.HIDES[c.hide], t = D.TREASURES[c.treasure].name, room = r => D.ROOMS[r].in, he = S.they, lie = c.alibi[c.culprit];
    const all = f => Object.keys(c.clue).filter(k => f(c.clue[k])), toolRoom = c.clue[`tool:${c.tool}`].room, marks = all(k => k.type === 'trait').map(k => c.clue[k]);
    const out = [];
    out.push({ at: 'Supper', text: `${n} slips away during supper and borrows ${T.a} from ${D.ROOMS[toolRoom].the}. ${!c.last ? `${toolRoom === 'boathouse' ? 'Later, when the boathouse is empty again' : 'Down in the boathouse'}, the Magpie wires a clockwork timer to the fuse box.` : toolRoom === 'boathouse' ? `While ${he}’s there, ${he} wires a clockwork timer to the fuse box.` : `Then ${he} goes down to the boathouse and wires a clockwork timer to the fuse box.`}`, proof: [`tool:${c.tool}`, ...all(k => k.type === 'size'), c.puzzles.wires] });
    out.push({ at: '9.00', text: 'The timer runs down and every light in the house goes out.', proof: [] });
    out.push({ at: '9.01', text: `${cap(he)} ${{ prised: 'bends the frame of the case until it springs open', picked: 'scratches away at the lock until it gives', clean: 'opens the lock without leaving a mark' }[T.mark]}. ${T.noise === 'loud' ? 'It makes a noise.' : 'It doesn’t make a sound.'}`, proof: ['mark', ...all(k => k.type === 'noise')] });
    out.push({ at: '9.03', text: H.room === 'gallery' ? `${cap(he)} runs out into the hall, hears voices, and doubles back into the music room.` : `${cap(he)} runs through the hall ${{ up: 'and up the stairs', ground: 'and keeps to the ground floor', out: 'and out of the front door into the storm' }[H.level]}.`, proof: ['level', ...all(k => k.type === 'way')] });
    out.push({ at: '9.05', text: `${cap(t)} goes into ${H.a}, just as the lights come back.`, proof: ['touch', 'metal', ...(c.state[H.room] === 'passed' ? [`state:${H.room}`] : [])] });
    const left = [...marks, ...all(k => ['touch', 'topic'].includes(k.type) && k.room).map(k => c.clue[k])], drops = [...new Set(left.map(m => m.room))];
    out.push({ at: '9.10', text: `The lights are back, and everybody is calling out to everybody else. In the muddle, ${he} gets rid of everything that could give ${he === 'he' ? 'him' : 'her'} away, a piece at a time: ${list(drops.map(room), 'and')}.${c.planted ? ` One of them, ${D.TRAITS[marks.find(m => m.fake).trait].thing}, has been tampered with, to point at somebody else.` : ''}`, proof: left.map(m => m.id) });
    out.push({ at: '9.30', text: `You arrive. ${n} tells you ${he} was ${room(lie.room)} at nine${lie.with ? `, with ${D.SUSPECTS[lie.with].name}` : ''}. It isn’t true.`, proof: [`alibi:${c.culprit}`, ...(c.state[lie.room] === 'empty' ? [`state:${lie.room}`] : []), ...(lie.with ? [`alibi:${lie.with}`] : [])] });
    return out;
  }

  const plain = a => a === 'hair' || a === 'height' || a === 'place';   // you can tell without looking somebody over

  /* Who can still be the Magpie, and why the others can't. facts: ids of what's been learnt so far. */
  function magpieBoard(c, facts, met) {
    const w = c.week, out = {}, F = new Set(facts);
    w.thieves.slice(0, c.night - 1).forEach((s, i) => { out[s] = { why: 'caught', night: i + 1 }; });
    for (const s of Object.keys(w.who)) {
      if (out[s]) continue;
      const n = [1, 2, 3, 4].find(k => k < c.night && w.away[k].includes(s)); if (n) { out[s] = { why: 'away', night: n }; continue; }
      if (F.has(`not:${s}`)) { out[s] = { why: 'word' }; continue; }
      const p = [1, 2, 3, 4].find(k => k < c.night && F.has(`pointed:${s}:${k}`)); if (p) { out[s] = { why: 'pointed', night: p }; continue; }
      const m = w.timers.find(a => F.has(`mag:${a}`) && (plain(a) || met.includes(s)) && w.who[s][a] !== w.who[w.magpie][a]); if (m) out[s] = { why: 'mark', trait: m };
    }
    return { out, left: Object.keys(D.SUSPECTS).filter(s => !out[s]) };   // always in the same order, so the list itself gives nothing away
  }

  /* What do these clues prove? Returns the options still standing, and a reason for each one ruled out. */
  function infer(c, known, searched = {}) {
    const has = id => known.has(id), all = [...known].map(id => c.clue[id]).filter(Boolean);
    const Y = reasons(c), out = { who: {}, how: {}, where: {}, why: {} };
    const traits = all.filter(k => k.type === 'trait'), need = c.planted ? 2 : 1;
    for (const s of c.cast) {
      const a = c.clue[`alibi:${s}`];
      const seen = t => plain(t) || has(`watch:${s}`);
      const miss = traits.filter(k => seen(k.trait) && c.traits[s][k.trait] !== k.value);
      if (miss.length >= need) out.who[s] = `trait:${miss[0].trait}`;
      const w = all.find(k => k.type === 'topic' && has(`worry:${s}`) && c.traits[s].worry !== k.value); if (w) out.who[s] = 'topic';
      if (c.last) { const m = all.find(k => k.type === 'mag' && seen(k.trait) && c.traits[s][k.trait] !== k.value); if (m) out.who[s] = m.id; for (const x of ['absent', 'not', 'pointed']) if (has(`${x}:${s}`)) out.who[s] = `${x}:${s}`; }
      if (has(a.id)) {
        if (a.with && has(`alibi:${a.with}`) && c.clue[`alibi:${a.with}`].with === s) out.who[s] = `alibi:${a.with}`;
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
    const nm = s => D.SUSPECTS[s].name, he = s => D.SUSPECTS[s].they, him = s => he(s) === 'he' ? 'him' : 'her';
    const pairOf = (x, y) => a.type === x && b.type === y ? [a, b] : a.type === y && b.type === x ? [b, a] : null;
    const res = (title, text, more = {}) => ({ id, a: idA, b: idB, title, text, cross: [], tick: [], ...more });
    let p;
    if ((p = pairOf('alibi', 'state')) && p[0].room === p[1].room) {
      const [s, r] = p;
      if (r.value === 'empty') return res(`${nm(s.who)} lied`, `${nm(s.who)} claims to have been ${D.ROOMS[r.room].in} at nine. The room says otherwise: it was empty. Ask ${him(s.who)} about it.`, { lie: s.who });
      if (r.value === 'occupied') return res(`${nm(s.who)}’s alibi holds`, `${r.two ? 'Two people were' : 'Somebody was'} ${D.ROOMS[r.room].in} at nine, just as ${nm(s.who)} says.${s.with ? ` That covers ${nm(s.with)} too.` : ''}`, { clear: s.who, cross: [['who', s.who], ...(s.with ? [['who', s.with]] : [])] });
      return res('No proof either way', `${nm(s.who)} may well have been ${D.ROOMS[r.room].in}, but nothing there can prove it.`);
    }
    if (a.type === 'alibi' && b.type === 'alibi' && a.with === b.who && b.with === a.who)
      return res('Two stories, one room', `${nm(a.who)} and ${nm(b.who)} each remember the conversation differently, but they agree on the room and the time.`, { clear: a.who, cross: [['who', a.who], ['who', b.who]] });
    if (a.type === 'alibi' && b.type === 'alibi' && (a.with === b.who || b.with === a.who)) {
      const [x, y] = a.with === b.who ? [a, b] : [b, a];
      return res('They can’t both be right', `${nm(x.who)} says they were together ${D.ROOMS[x.room].in}. ${nm(y.who)} says otherwise. One of them is lying. Ask them both about it.`, { lie: [x.who, y.who] });
    }
    if ((p = pairOf('alibi', 'secret')) && p[0].who === p[1].who)
      return res(`${nm(p[0].who)}’s little secret`, `${nm(p[0].who)} wasn’t ${D.ROOMS[p[0].room].in} at all, but ${D.ROOMS[c.truth].in}. Embarrassing, but it isn’t a crime.`, { clear: p[0].who, cross: [['who', p[0].who]] });
    if ((p = pairOf('state', 'secret')) && p[0].room === c.truth)
      return res('So that’s who it was', `Somebody was ${D.ROOMS[c.truth].in} at nine, and it was ${nm(p[1].who)}. Not stealing. Just embarrassed.`, { clear: p[1].who, cross: [['who', p[1].who]] });
    // Somebody who heard the music room can't have been out of earshot, whatever they say.
    for (const kind of ['noise', 'way']) if ((p = pairOf('alibi', kind)) && p[0].who === p[1].who) {
      const [s, h] = p, ok = (kind === 'noise' ? EARSHOT : heardWay(h.value)).includes(s.room);
      return ok ? res('That adds up', `${nm(s.who)} could have heard that from ${D.ROOMS[s.room].the}. It doesn’t prove ${he(s.who)} was there.`) : res(`${nm(s.who)} lied`, `You can’t hear the music room from ${D.ROOMS[s.room].the}, not in this storm. So ${nm(s.who)} wasn’t where ${he(s.who)} said. Ask ${him(s.who)} about it.`, { lie: s.who });
    }
    if ((p = pairOf('state', 'trait')) && p[0].room === p[1].room && p[0].value === 'passed')
      return res('In and out', `Somebody came into ${D.ROOMS[p[0].room].the} soon after nine and left something behind: ${D.TRAITS[p[1].trait].thing}. That was the thief. They may have hidden the treasure here too, or they may only have been tidying up.`);
    for (const kind of ['trait', 'touch', 'topic']) if ((p = pairOf('state', kind)) && p[0].room === p[1].room && p[0].value === 'unclear')
      return res('Dropped in passing', `The thief left this ${D.ROOMS[p[0].room].in}, so they came through some time after nine. But nothing in the room can tell you more than that.`);
    for (const kind of ['level', 'way', 'touch', 'metal']) if ((p = pairOf('state', kind)) && p[0].value === 'passed') {
      const [st, k] = p, h = Object.keys(D.HIDES).find(x => D.HIDES[x].room === st.room), H = D.HIDES[h], fits = H[kind === 'way' ? 'level' : kind] === k.value;
      return fits ? res(`${H.name}?`, `Somebody was in and out of ${D.ROOMS[st.room].the} soon after nine, and that fits ${H.a}. It could well be the hiding place.`)
        : res(`Not ${H.a}`, `Somebody was in and out of ${D.ROOMS[st.room].the} soon after nine, but that doesn’t fit ${H.a}. They must have been getting rid of something.`, { cross: [['where', h]] });
    }
    if ((p = pairOf('topic', 'worry'))) {
      const [t, s] = p, V = D.SUSPECTS[s.who];
      return s.value === t.value ? res(`${V.name} fits`, `${D.TOPIC[t.value].list}, and that’s what’s on ${V.name}’s mind: ${V.thing[s.value]}. Keep ${him(s.who)} on the list.`)
        : res(`Not ${V.name}`, `${D.TOPIC[t.value].list}. But ${V.name} is ${D.TOPIC[s.value].mind}, so the Magpie was writing to somebody else.`, { cross: [['who', s.who]] });
    }
    if ((p = pairOf('mag', 'watch')) && c.last) {
      const [m, s] = p, say = (D.TRAITS[m.trait] || D.PLACE).say;
      return s[m.trait] === m.value ? res(`${nm(s.who)} fits`, `${D.TIMER[m.trait].short(m.value)}. That matches ${nm(s.who)}. It isn’t proof, but keep ${him(s.who)} on the list.`)
        : res(`Not ${nm(s.who)}`, `${D.TIMER[m.trait].short(m.value)}. ${nm(s.who)}: ${say[s[m.trait]]}. It wasn’t ${him(s.who)}.`, { cross: [['who', s.who]] });
    }
    if ((p = pairOf('trait', 'watch'))) {
      const [t, s] = p, ok = s[t.trait] === t.value, say = D.TRAITS[t.trait].say;
      if (ok) return res(`${nm(s.who)} fits`, `${D.TRAITS[t.trait].list(t.value)}. That matches ${nm(s.who)}. It isn’t proof, but keep ${him(s.who)} on the list.`);
      return c.planted ? res(`${nm(s.who)} doesn’t match`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. But one mark tonight is a fake, so it takes two mismatches to rule anybody out.`, { strike: s.who })
        : res(`Not ${nm(s.who)}`, `${D.TRAITS[t.trait].list(t.value)}. ${nm(s.who)}: ${say[s[t.trait]]}. It wasn’t ${him(s.who)}.`, { cross: [['who', s.who]] });
    }
    if (a.type === 'trait' && b.type === 'trait')
      return res('A picture of the thief', `${D.TRAITS[a.trait].list(a.value)} and ${D.TRAITS[b.trait].list(b.value).replace('The thief ', '')}. Look the guests over and see who matches.${c.planted ? ' Unless one of those is the fake.' : ''}`);
    const Y = reasons(c), reason = k => ['tone', 'topic', 'fate', 'grudge'].includes(k.type);
    if (Y && reason(a) && a.type === b.type) return res('The same story twice', 'Two different finds, and they say the same thing. That settles it.');
    if (Y && reason(a) && reason(b)) {
      const no = Object.keys(Y).filter(y => Y[y][a.type] !== a.value || Y[y][b.type] !== b.value), yes = Object.keys(Y).filter(y => !no.includes(y));
      return res(c.last ? 'What the Magpie wanted' : 'So that’s the reason', `Put those together and there’s only one answer. ${c.last ? 'The Magpie did all this' : 'The thief did it'} ${list(yes.map(y => Y[y].a.replace(/\{their\}/g, 'their').replace(/\{them\}/g, 'them')))}.`, { cross: no.map(y => ['why', y]) });
    }
    if (a.type === b.type && (a.from || b.from)) return res('The same orders twice', 'What you found and what you were told agree. That settles it.');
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
    if (a.type === 'gossip' || b.type === 'gossip') { const g = a.type === 'gossip' ? a : b, o = g === a ? b : a; if (o.type !== 'gossip' && [g.who, g.about].includes(o.who)) return res('Only talk', `${nm(g.who)} may be right about ${nm(g.about)}, or may be making mischief. Talk isn’t proof. But it’s worth remembering who points at whom.`); }
    if ((a.type === 'mag' || b.type === 'mag') && !c.last) return res('One for the Magpie’s page', 'That timer is about the Magpie, not tonight’s thief. It’s written up on the Magpie’s page, and you’ll need it on the last night.');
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

  const api = { rng, newSeed, make, week, standing, toldOn, reasons, timeline, magpieBoard, EARSHOT, heardWay, infer, relate, hint, NIGHTS, COST, START, allSlots, roomOf, list, cap };
  if (typeof module !== 'undefined') module.exports = api; else root.Case = api;
})(this);

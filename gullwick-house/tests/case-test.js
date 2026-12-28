/* Checks thousands of random cases: every one must have exactly one answer, and enough time to find it.
   Run: node tests/case-test.js [how many seeds] [starting at] */
const Case = require('../js/case.js'), D = require('../js/data.js'), assert = require('assert');
const N = +process.argv[2] || 500, FROM = +process.argv[3] || 0;
const times = { 1: [], 2: [], 3: [], 4: [], 5: [] }, tally = { who: {}, how: {}, where: {}, why: {}, magpie: {}, wanted: {} };
const levelOf = r => D.ROOMS[r].level;

/* A plodding detective: looks at everything in each room, asks everything, and solves puzzles once they can be solved. */
function play(c, R) {
  const known = new Set(), done = new Set(); let t = 0, room = 'gallery', needBack = new Set();
  const learn = id => id && known.add(id);
  const solvable = p => p === 'code' ? known.has('item:code') && c.codeRooms.every(r => seen.has(r)) : p === 'piano' ? known.has('item:sheet') : true;
  const seen = new Set();
  const visit = r => {
    seen.add(r);
    for (const [id, s] of Object.entries(D.SPOTS[r])) {
      const k = r + '.' + id; if (done.has(k) || s.kind === 'hide' || s.kind === 'count') continue;
      if (s.kind === 'puzzle') { if (!c.puzzles[s.puzzle]) { done.add(k); t += 3; continue; } if (!solvable(s.puzzle)) { needBack.add(r); continue; } done.add(k); t += 3; learn(c.puzzles[s.puzzle]); continue; }
      done.add(k); t += 3;
      learn(s.kind === 'state' ? `state:${r}` : s.kind === 'tool' ? `tool:${s.tool}` : s.kind === 'mark' ? 'mark' : s.kind === 'level' ? 'level' : c.slotClue[k]);
    }
    const who = c.homes(0)[r];
    if (who && !known.has(`alibi:${who}`)) { t += 10; learn(`alibi:${who}`); learn(`heard:${who}`); learn(`watch:${who}`); learn(`worry:${who}`); t += 2; }
  };
  visit('gallery');
  let order = R.shuffle(Object.keys(D.ROOMS).filter(r => r !== 'gallery')), guard = 0;
  while (!Case.infer(c, known).solved && guard++ < 40) {
    let next = order.find(r => !seen.has(r) && (r !== c.locked || known.has('item:key')));
    if (!next) next = [...needBack].find(r => Object.values(D.SPOTS[r]).some(s => s.puzzle && c.puzzles[s.puzzle] && solvable(s.puzzle) && !known.has(c.puzzles[s.puzzle])));
    if (!next) break;
    t += 5; visit(next);
  }
  return { t, r: Case.infer(c, known), known };
}

/* Does the story hold together? None of this shows up as a wrong answer, but a careful player would notice. */
function story(c, tag) {
  const at = s => c.alibi[s].truth || c.alibi[s].room, inn = c.cast.filter(s => s !== c.culprit), den = D.HIDES[c.hide].room, way = D.HIDES[c.hide].level;
  assert(!inn.some(s => at(s) === den), tag + ': somebody was sitting in the hiding room');
  assert(den === 'gallery' || c.state[den] === 'passed', tag + ': the hiding room shows no sign of the thief');
  assert(!inn.some(s => at(s) === 'gallery'), tag + ': a witness in the music room');
  for (const s of inn) {
    const h = c.clue['heard:' + s];
    if (h.type === 'noise') assert(Case.EARSHOT.includes(at(s)), tag + ': heard a noise from too far away');
    if (h.type === 'way') assert(Case.heardWay(way).includes(at(s)), tag + ': noticed the thief from too far away');
    if (h.type === 'gossip') assert(c.cast.includes(h.about) && h.about !== s, tag + ': gossip about somebody who is not here');
  }
  const hall = inn.find(s => at(s) === 'hall'); if (hall) assert(inn.some(s => at(s) === 'hall' && c.clue['heard:' + s].type === 'way'), tag + ': the thief ran past somebody who never mentioned it');
  assert(!(D.TREASURES[c.treasure].big && D.HIDES[c.hide].slim), tag + ': the treasure does not fit');
  if (c.liar) assert(c.clue['secret:' + c.liar].room === c.truth, tag + ': the secret is in the wrong room');
  if (c.night > 1 && !c.last) assert.strictEqual(D.WHYS[c.why].topic, c.traits[c.culprit].worry, tag + ': the reason does not suit the thief');
}
/* And does the week? */
function week(w, tag) {
  const caught = w.thieves; assert.strictEqual(new Set([...caught, w.magpie]).size, 5, tag + ': the same thief twice');
  for (let n = 1; n <= 5; n++) {
    const c = w.nights[n], p = w.nights[n - 1];
    assert(!caught.slice(0, n - 1).some(s => c.cast.includes(s)), tag + ': a caught thief came back'); assert(c.cast.includes(w.magpie), tag + ': the Magpie was not there to wind the timer');
    for (const s of c.cast) for (const t of ['hand', 'scent', 'hair', 'height', 'worry']) assert.strictEqual(c.traits[s][t], w.who[s][t], tag + ': somebody changed overnight');
    const tip = w.talk[n] && w.talk[n].not; if (tip) assert(c.cast.includes(tip) && tip !== w.magpie, tag + ': a tip about somebody who was not there');
    if (p) assert(p.hide !== c.hide && p.tool !== c.tool, tag + ': same again'); if (c.liar) assert(![1, 2, 3, 4].some(k => k < n && w.nights[k].liar === c.liar), tag + ': the same secret twice');
    const b = Case.magpieBoard(c, w.timers.slice(0, n).map(a => 'mag:' + a), c.cast); assert(b.left.includes(w.magpie), tag + ': ruled out the Magpie'); if (n === 1) assert(b.left.length > 1, tag + ': the first timer gives it away');
    assert(Case.timeline(c).flatMap(e => e.proof).every(id => c.clue[id]), tag + ': a step with no such clue');
  }
}
for (let i = FROM; i < FROM + N; i++) for (let night = 1; night <= 5; night++) {
  if (night === 1) week(Case.week('T' + i), 'seed T' + i);
  const c = Case.make('T' + i, night), tag = `seed T${i} night ${night}`;
  const all = Case.infer(c, new Set(Object.keys(c.clue).filter(k => !k.startsWith('confront'))));
  assert(all.solved, tag + ' has no single answer');
  assert.deepStrictEqual([all.left.who[0], all.left.how[0], all.left.where[0], all.left.why[0]], [c.culprit, c.tool, c.hide, night === 1 ? null : c.why], tag + ' points to the wrong answer');
  // The marks on their own are enough to name the thief, without any alibis. On the last night it takes the week's work on the Magpie as well,
  // or the alibis, so nobody is stuck if they skipped the fuse box.
  const only = re => Case.infer(c, new Set(Object.keys(c.clue).filter(k => re.test(k)))).left.who;
  if (night < 5) assert.deepStrictEqual(only(/^(trait|watch)/), [c.culprit], tag + ' marks');
  else { assert(only(/^(trait|watch)/).length > 1, tag + ' marks alone are not enough'); assert.deepStrictEqual(only(/^(trait|watch|mag)/), [c.culprit], tag + ' marks and timers'); assert.deepStrictEqual(only(/^(alibi|state|secret)/), [c.culprit], tag + ' alibis'); }
  story(c, tag);
  // Nothing true ever rules out the right answer, whatever order the clues come in.
  const R = Case.rng(tag), ids = R.shuffle(Object.keys(c.clue)), part = new Set();
  for (const id of ids) { part.add(id); const f = Case.infer(c, part); assert(f.left.who.includes(c.culprit) && f.left.how.includes(c.tool) && f.left.where.includes(c.hide) && (night === 1 || f.left.why.includes(c.why)), tag + ' ruled out the truth'); }
  for (const a of ids) for (const b of ids) if (a < b) { const r = Case.relate(c, a, b); if (r) for (const [col, id] of r.cross) assert(id !== { who: c.culprit, how: c.tool, where: c.hide, why: c.why }[col], `${tag} pin ${r.id} crosses out the truth`); }
  assert(!c.locked || c.clue['item:key'].room !== c.locked, tag + ' key locked in its own room');
  const lied = c.cast.filter(s => c.state[c.alibi[s].room] === 'empty');
  assert.deepStrictEqual(lied.sort(), [c.culprit, c.liar].filter(Boolean).sort(), tag + ' liars');
  assert.strictEqual(JSON.stringify(Case.make('T' + i, night).clue), JSON.stringify(c.clue), 'same seed, same case');
  const p = play(c, R); assert(p.r.solved, tag + ' plodder stuck'); times[night].push([p.t, c.minutes]);
  for (const [k, v] of [['who', c.culprit], ['how', c.tool], ['where', c.hide], [night === 5 ? 'wanted' : 'why', c.why], ...(night === 5 ? [['magpie', c.culprit]] : [])]) tally[k][v] = (tally[k][v] || 0) + 1;
}
console.log(`${N * 5} cases checked: one answer each, all solvable, and every story holds together.`);
for (const n in times) { const t = times[n].map(x => x[0]).sort((a, b) => a - b), q = p => t[Math.floor(p * t.length)]; console.log(`night ${n}: plodding detective needs ${q(.1)} / ${q(.5)} / ${q(.9)} min; in time ${(100 * times[n].filter(([a, b]) => a <= b).length / t.length).toFixed(0)}% of nights`); }
for (const k in tally) console.log(`${k}:`, Object.entries(tally[k]).sort().map(([a, b]) => `${a} ${(100 * b / Object.values(tally[k]).reduce((x, y) => x + y, 0)).toFixed(0)}%`).join(', '));

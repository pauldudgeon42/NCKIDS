/* Checks thousands of random cases: every one must have exactly one answer, and enough time to find it.
   Run: node tests/case-test.js [how many seeds] [starting at] */
const Case = require('../js/case.js'), D = require('../js/data.js'), assert = require('assert');
const N = +process.argv[2] || 500, FROM = +process.argv[3] || 0;
const times = { 1: [], 2: [], 3: [], 4: [], 5: [] }, tally = { who: {}, how: {}, where: {} };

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
    if (who && !known.has(`alibi:${who}`)) { t += 10; learn(`alibi:${who}`); learn(`heard:${who}`); learn(`watch:${who}`); }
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

for (let i = FROM; i < FROM + N; i++) for (let night = 1; night <= 5; night++) {
  const c = Case.make('T' + i, night), tag = `seed T${i} night ${night}`;
  const all = Case.infer(c, new Set(Object.keys(c.clue).filter(k => !k.startsWith('confront'))));
  assert(all.solved, tag + ' has no single answer');
  assert.deepStrictEqual([all.left.who[0], all.left.how[0], all.left.where[0]], [c.culprit, c.tool, c.hide], tag + ' points to the wrong answer');
  // The marks on their own are enough to name the thief, without any alibis.
  const marks = Case.infer(c, new Set(Object.keys(c.clue).filter(k => /^(trait|watch)/.test(k))));
  assert.deepStrictEqual(marks.left.who, [c.culprit], tag + ' marks');
  // Nothing true ever rules out the right answer, whatever order the clues come in.
  const R = Case.rng(tag), ids = R.shuffle(Object.keys(c.clue)), part = new Set();
  for (const id of ids) { part.add(id); const f = Case.infer(c, part); assert(f.left.who.includes(c.culprit) && f.left.how.includes(c.tool) && f.left.where.includes(c.hide), tag + ' ruled out the truth'); }
  for (const a of ids) for (const b of ids) if (a < b) { const r = Case.relate(c, a, b); if (r) for (const [col, id] of r.cross) assert(id !== { who: c.culprit, how: c.tool, where: c.hide }[col], `${tag} pin ${r.id} crosses out the truth`); }
  assert(!c.locked || c.clue['item:key'].room !== c.locked, tag + ' key locked in its own room');
  const lied = c.cast.filter(s => c.state[c.alibi[s].room] === 'empty');
  assert.deepStrictEqual(lied.sort(), [c.culprit, c.liar].filter(Boolean).sort(), tag + ' liars');
  assert.strictEqual(JSON.stringify(Case.make('T' + i, night).clue), JSON.stringify(c.clue), 'same seed, same case');
  const p = play(c, R); assert(p.r.solved, tag + ' plodder stuck'); times[night].push([p.t, c.minutes]);
  for (const [k, v] of [['who', c.culprit], ['how', c.tool], ['where', c.hide]]) tally[k][v] = (tally[k][v] || 0) + 1;
}
console.log(`${N * 5} cases checked: one answer each, all solvable.`);
for (const n in times) { const t = times[n].map(x => x[0]).sort((a, b) => a - b), q = p => t[Math.floor(p * t.length)]; console.log(`night ${n}: plodding detective needs ${q(.1)} / ${q(.5)} / ${q(.9)} min; in time ${(100 * times[n].filter(([a, b]) => a <= b).length / t.length).toFixed(0)}% of nights`); }
for (const k in tally) console.log(`${k}:`, Object.entries(tally[k]).sort().map(([a, b]) => `${a} ${(100 * b / N / 5).toFixed(0)}%`).join(', '));

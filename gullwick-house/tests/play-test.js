/* Plays the real game in a browser: every puzzle, a full five-night run, a lost run, saving, and the small screens.
   Needs Playwright. Run: node tests/play-test.js [part]   parts: run, lose, puzzles, twists, phone (all of them by default) */
const { chromium } = require('playwright'), path = require('path'), assert = require('assert');
const PAGE = 'file://' + path.resolve(__dirname, '../index.html'), SHOTS = process.env.SHOTS;
const tap = (pg, a, v) => pg.locator(`[data-a="${a}"]${v ? `[data-v="${v}"]` : ''}`).first().click({ timeout: 4000 });
const wait = ms => new Promise(r => setTimeout(r, ms));
async function open(b, o = {}) { const pg = await (await b.newContext({ viewport: { width: 1440, height: 870 }, reducedMotion: 'reduce', ...o })).newPage(); pg.errors = []; pg.on('pageerror', e => pg.errors.push(e.stack)); pg.on('console', m => m.type() === 'error' && pg.errors.push(m.text())); await pg.goto(PAGE); return pg; }
const shot = (pg, n) => SHOTS ? pg.screenshot({ path: `${SHOTS}/${n}.png` }) : null;
const start = async (pg, seed, mode = 'timed') => { await tap(pg, 'seed'); await pg.fill('#seedbox', seed); await pg.click(`[data-m=${mode}]`); };
const goTo = async (pg, r) => { if (await pg.evaluate(() => Game.S.room) !== r) { await tap(pg, 'map'); await tap(pg, 'go', r); } };
const find = (pg, js) => pg.evaluate(js);

/* Solve whichever puzzle is open the way a player would, by pressing its buttons. */
async function solvePuzzle(pg, kind) {
  if (kind === 'code') { const code = await find(pg, () => Game.C.code); for (let i = 0; i < 3; i++) for (let k = 0; k < code[i]; k++) await pg.click(`[data-d="${i}"][data-s="1"]`); await pg.click('#tryit'); }
  if (kind === 'piano') { const t = await find(pg, () => Game.C.tune); await pg.click('[data-k="3"]'); for (const k of t) await pg.click(`[data-k="${k}"]`); }
  if (kind === 'cipher') { const c = await find(pg, () => Game.C.cipher); for (let i = 0; i < 2; i++) { await pg.click(`[data-l="${i}"]`); for (let k = 0; k < c[i]; k++) await pg.click('[data-t="1"]'); } }
  if (kind === 'letter') for (let g = 0; g < 12; g++) {
    const o = await pg.$$eval('.bit span', a => a.map(e => -parseInt(e.style.left) / 100 + -parseInt(e.style.top) / 100 * 3)); const i = o.findIndex((v, k) => v !== k); if (i < 0) break;
    await pg.click(`.bit[data-i="${i}"]`); await pg.click(`.bit[data-i="${o.indexOf(i)}"]`);
  }
  if (kind === 'wires') {   // work the route out from the drawn tiles, then click each tile round
    const plan = await pg.evaluate(() => {
      const W = 5, H = 4, tiles = [...document.querySelectorAll('.tile')], P = { 'M50 0V100': [0, 2], 'M50 0V50H100': [0, 1], 'M50 0V100M50 50H100': [0, 1, 2] }, dx = [0, 1, 0, -1], dy = [-1, 0, 1, 0];
      const t = tiles.map(b => P[b.querySelector('.w').getAttribute('d')]), r = tiles.map(b => Math.round(parseFloat(/rotate\(([-\d.]+)/.exec(b.firstElementChild.style.transform)[1]) / 90));
      const row = q => +document.querySelectorAll('.term')[q].style.gridRow.split(' ')[0] - 1, a = row(0), z = row(1);
      const go = (x, y, from, seen) => { const i = y * W + x; for (let k = 0; k < 4; k++) { const ports = t[i].map(d => (d + r[i] + k) % 4); if (!ports.includes(from)) continue; for (const d of ports) { if (d === from) continue; if (x === W - 1 && y === z && d === 1) return [[i, k]]; const X = x + dx[d], Y = y + dy[d]; if (X < 0 || X >= W || Y < 0 || Y >= H || seen.has(Y * W + X)) continue; const rest = go(X, Y, (d + 2) % 4, new Set([...seen, Y * W + X])); if (rest) return [[i, k], ...rest]; } } return null; };
      return go(0, a, 3, new Set([a * W]));
    });
    assert(plan, 'wires can be solved'); for (const [i, k] of plan) for (let n = 0; n < k; n++) if (await pg.locator(`.tile[data-i="${i}"]`).count()) await pg.click(`.tile[data-i="${i}"]`);
  }
  await pg.waitForFunction(k => Game.S.solved[k], kind, { timeout: 4000 });
}

/* Play one night honestly: look, ask, solve and pin until the notebook leaves one answer, then accuse. */
async function night(pg, first) {
  await tap(pg, 'begin'); if (first) await first(); const order = ['gallery', 'hall', 'library', 'study', 'attic', 'kitchen', 'conservatory', 'boathouse'];
  const solvedYet = () => pg.evaluate(() => Case.infer(Game.C, new Set(Game.S.known), Game.S.searched).solved);
  const late = () => pg.evaluate(() => Game.S.late);
  for (let pass = 0; pass < 3 && !(await solvedYet()); pass++) for (const r of order) {
    if (await late() || await solvedYet()) break;
    if (await pg.evaluate(r => Game.C.locked === r && !Game.S.known.includes('item:key'), r)) { await tap(pg, 'map'); await tap(pg, 'go', r); assert.notStrictEqual(await pg.evaluate(() => Game.S.room), r, 'locked room stays shut'); await tap(pg, 'close'); continue; }
    const todo = await pg.evaluate(r => Object.entries(D.SPOTS[r]).filter(([id, s]) => !Game.S.done[r + '.' + id] && !['hide', 'count'].includes(s.kind) && (s.kind !== 'puzzle' || (Game.C.puzzles[s.puzzle] && !Game.S.solved[s.puzzle] && (s.puzzle !== 'code' || Game.S.known.includes('item:code')) && (s.puzzle !== 'piano' || Game.S.known.includes('item:sheet'))))).map(([id, s]) => [id, s.puzzle]), r);
    if (!todo.length && pass) continue;
    await goTo(pg, r);
    for (const [id, p] of todo) { if (await late()) break; await pg.locator(`#spots [data-v="${id}"]`).dispatchEvent('click'); if (p) await solvePuzzle(pg, p); }
    const who = await pg.evaluate(() => (document.querySelector('#guest button') || { dataset: {} }).dataset.v);
    if (who && !(await late()) && !(await pg.evaluate(w => Game.S.known.includes('alibi:' + w), who))) { await pg.locator('#guest button').dispatchEvent('click'); for (const q of ['alibi', 'heard', 'watch', 'worry']) if (!(await late()) && await pg.locator(`#say [data-a=ask][data-v=${q}]`).count()) await tap(pg, 'ask', q); await tap(pg, 'hush'); }
  }
  if (await late()) { await pg.waitForSelector('.s-late', { timeout: 4000 }); await tap(pg, 'accuse'); }
  else { await tap(pg, 'book'); for (let i = 0; i < 4; i++) if (!(await late())) await tap(pg, 'think'); await wait(1600); if (await late()) await tap(pg, 'accuse'); else { await tap(pg, 'close'); await tap(pg, 'accuse'); } }
  const [w, h, x, y] = await pg.evaluate(() => [Game.C.culprit, Game.C.tool, Game.C.hide, Game.C.night > 1 && Game.C.why]);
  const marks = await pg.evaluate(() => Game.S.marks); assert(marks['who.' + w] !== 'x' && marks['how.' + h] !== 'x' && marks['where.' + x] !== 'x' && marks['why.' + y] !== 'x', 'the notebook never crosses out the truth');
  const ok = await solvedYet(); await tap(pg, 'choose', 'who.' + w); await tap(pg, 'choose', 'how.' + h); await tap(pg, 'choose', 'where.' + x); if (y) await tap(pg, 'choose', 'why.' + y); await tap(pg, 'point'); await pg.waitForSelector('.s-win'); return ok;
}

const parts = {
  async run(b) {
    const pg = await open(b); await start(pg, 'TESTRUN'); const got = [];
    for (let n = 1; n <= 5; n++) {
      if (n === 3) { await pg.reload(); await tap(pg, 'resume'); assert.strictEqual(await pg.evaluate(() => Game.S.night), 3, 'the save survives a reload'); }
      got.push(await night(pg, n === 3 && (async () => { await tap(pg, 'book'); await tap(pg, 'tab', 'magpie'); await tap(pg, 'seal', await pg.evaluate(() => Case.week(Game.S.seed).magpie)); await shot(pg, 'sealed'); await tap(pg, 'close'); }))); await shot(pg, 'win' + n);
      if (n === 5) assert((await pg.textContent('.s-win')).includes('You knew all along'), 'the envelope is opened'); await tap(pg, 'after'); if (n === 5) break; if (n === 2 || n === 4) { await shot(pg, 'gadgets' + n); await tap(pg, 'deal'); await shot(pg, 'deal' + n); await tap(pg, 'next'); } else await pg.locator('[data-a=take]').first().click();
      await shot(pg, 'intro' + (n + 1));
    }
    await pg.waitForSelector('.s-choice'); await shot(pg, 'choice'); await pg.reload(); await tap(pg, 'resume'); await tap(pg, 'fate', 'mercy'); await pg.waitForSelector('.s-end'); assert((await pg.textContent('#sheet')).includes('The Magpie is caught')); assert.strictEqual(await pg.locator('.after li').count(), 2, 'the two who talked get an ending'); await shot(pg, 'end'); await tap(pg, 'endtitle'); await tap(pg, 'casebook'); assert((await pg.textContent('#sheet')).includes('5 cases solved')); await shot(pg, 'casebook');
    return [pg, `five nights won, ${got.filter(Boolean).length} of 5 fully proved before the ferry`];
  },
  async lose(b) {
    const pg = await open(b); await start(pg, 'TESTLOSE'); await tap(pg, 'begin');
    for (let i = 0; i < 3; i++) { await tap(pg, 'accuse'); const [w, h, x] = await pg.evaluate(() => [Game.C.cast.find(s => s !== Game.C.culprit), Game.C.tool, Game.C.hide]); await tap(pg, 'choose', 'who.' + w); await tap(pg, 'choose', 'how.' + h); await tap(pg, 'choose', 'where.' + x); await tap(pg, 'point'); if (i < 2) { assert((await pg.textContent('.s-wrong')).includes('Two of your three')); await shot(pg, 'wrong'); await tap(pg, 'close'); } }
    await pg.waitForSelector('.s-end'); assert((await pg.textContent('#sheet')).includes('slips away')); await shot(pg, 'lost'); await tap(pg, 'endtitle'); assert.strictEqual(await pg.locator('[data-a=resume]').count(), 0, 'a lost run can’t be continued');
    await tap(pg, 'new', 'calm'); await tap(pg, 'begin'); for (let i = 0; i < 4; i++) { await tap(pg, 'accuse'); const w = await pg.evaluate(() => Game.C.cast.find(s => s !== Game.C.culprit)); await tap(pg, 'choose', 'who.' + w); await tap(pg, 'choose', 'how.key'); await tap(pg, 'choose', 'where.bath'); await tap(pg, 'point'); await tap(pg, 'close'); } assert.strictEqual(await pg.evaluate(() => Game.S.phase), 'play', 'relaxed runs never end on a wrong guess');
    return [pg, 'three wrong accusations end a timed run, never a relaxed one'];
  },
  async puzzles(b) {
    const pg = await open(b); await start(pg, 'PUZZLES'); await tap(pg, 'begin'); let n = 0;
    for (const [kind, room] of [['code', 'study'], ['letter', 'library'], ['cipher', 'attic'], ['piano', 'gallery'], ['wires', 'boathouse']]) for (let k = 0; k < 3; k++) {
      const seed = await pg.evaluate(([kind, k]) => { for (let i = k * 50; ; i++) { const c = Case.make('P' + i + 'P', 4); if (c.puzzles[kind] && !c.locked && !c.twists.includes('blackout')) return 'P' + i + 'P'; } }, [kind, k]);
      await pg.evaluate(([seed, room]) => { const S = Object.assign({}, Game.S, { seed, room, night: 4, phase: 'play', solved: {}, done: {}, used: 10, marks: {}, pins: {}, facts: [], met: [], told: [], pacts: [], known: Object.keys(Case.make(seed, 4).clue).filter(x => x.startsWith('item')) }); localStorage.setItem('gullwick.run4', JSON.stringify(S)); }, [seed, room]);
      await pg.reload(); await tap(pg, 'resume'); const id = await pg.evaluate(([k, r]) => Object.keys(D.SPOTS[r]).find(i => D.SPOTS[r][i].puzzle === k), [kind, room]);
      await pg.locator(`#spots [data-v="${id}"]`).dispatchEvent('click'); if (!k) await shot(pg, 'puzzle-' + kind); await solvePuzzle(pg, kind); assert((await pg.textContent('#say')).includes('Added to your notebook')); n++;
    }
    return [pg, `${n} puzzles solved by pressing their buttons`];
  },
  async twists(b) {
    const pg = await open(b), seen = {};
    const seeds = await pg.evaluate(() => { const o = {}; for (let i = 0; Object.keys(o).length < 5; i++) for (const t of Case.make('W' + i + 'W', 4).twists) o[t] = o[t] || 'W' + i + 'W'; return o; });
    for (const [t, seed] of Object.entries(seeds)) {
      await pg.evaluate(seed => localStorage.setItem('gullwick.run4', JSON.stringify({ v: 3, facts: [], met: [], told: [], pacts: [], seed, mode: 'timed', night: 4, candles: 3, gadgets: ['biscuit', 'handbook', 'glass', 'torch'], solvedCount: 3, used: 0, room: 'gallery', known: [], done: {}, solved: {}, searched: {}, pins: {}, lies: {}, marks: {}, wrong: [], late: false, spent: {}, phase: 'intro' })), seed);
      await pg.reload(); await tap(pg, 'resume'); await shot(pg, 'intro-' + t); await tap(pg, 'begin'); await tap(pg, 'map'); await shot(pg, 'map-' + t); await tap(pg, 'biscuit'); await tap(pg, 'close');
      const room = await pg.evaluate(() => Object.keys(Game.C.homes(0)).find(r => r !== Game.C.locked && r !== 'gallery')); await goTo(pg, room); await pg.locator('#guest button').dispatchEvent('click'); await tap(pg, 'ask', 'alibi'); await tap(pg, 'guide'); await wait(200); await shot(pg, 'talk-' + t);
      const hide = await pg.evaluate(r => Object.keys(D.HIDES).find(h => D.HIDES[h].room === r), room); await tap(pg, 'hush'); await pg.locator(`#spots [data-v="${hide}"]`).dispatchEvent('click'); await tap(pg, 'search'); assert(await pg.evaluate(h => ['x', 'ok'].includes(Game.S.marks['where.' + h]), hide)); seen[t] = 1;
    }
    return [pg, `twists tried: ${Object.keys(seen).join(', ')}`];
  },
  async phone(b) {
    for (const [name, o] of [['phone', { viewport: { width: 390, height: 780 }, hasTouch: true, isMobile: true }], ['pane', { viewport: { width: 700, height: 820 } }], ['small-mac', { viewport: { width: 1180, height: 660 } }]]) {
      const pg = await open(b, o); await wait(500); await shot(pg, name + '-title'); await start(pg, 'GULL42'); await shot(pg, name + '-intro'); await tap(pg, 'begin'); await wait(300);
      await pg.locator('#guest button').first().dispatchEvent('click').catch(() => {}); await wait(200); await shot(pg, name + '-talk'); await tap(pg, 'map'); await wait(500); await shot(pg, name + '-map'); await tap(pg, 'close'); for (const id of ['case', 'curtain', 'painting']) await pg.locator(`#spots [data-v="${id}"]`).dispatchEvent('click'); await tap(pg, 'book'); await wait(200); await shot(pg, name + '-book'); await tap(pg, 'close'); await tap(pg, 'accuse'); await shot(pg, name + '-accuse');
      assert.strictEqual(await pg.evaluate(() => document.documentElement.scrollWidth > innerWidth), false, name + ' scrolls sideways'); assert.deepStrictEqual(pg.errors, []);
    }
    return [{ errors: [] }, 'phone, narrow pane and small Mac window all fit'];
  },
};
(async () => {
  const b = await chromium.launch(), want = process.argv.slice(2); let bad = 0;
  await Promise.all(Object.entries(parts).filter(([k]) => !want.length || want.includes(k)).map(async ([k, f]) => { try { const [pg, msg] = await f(b); assert.deepStrictEqual(pg.errors, []); console.log(`ok   ${k}: ${msg}`); } catch (err) { bad = 1; console.log(`FAIL ${k}: ${err.stack.slice(0, 900)}`); } }));
  await b.close(); process.exit(bad);
})();

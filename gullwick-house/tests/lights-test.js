/* Watches the lamps: they must flicker, always come back, never flash more than three times a second, switch on and off when tapped,
   and stay still when the player has asked for less motion. Also checks that every room picture and cut-out exists.
   Needs Playwright. Run: node tests/lights-test.js */
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), assert = require('assert');
const ROOT = path.resolve(__dirname, '..'), PAGE = 'file://' + ROOT + '/index.html';
(async () => {
  const b = await chromium.launch(), pg = await (await b.newContext({ viewport: { width: 1000, height: 640 } })).newPage(), errors = []; pg.on('pageerror', e => errors.push(e.stack)); pg.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await pg.goto(PAGE); await pg.waitForSelector('#stage.ready');
  /* every picture named in the manifest is there, and every picture that is there is named */
  const names = await pg.evaluate(() => Object.entries(Scenes.pics).flatMap(([r, m]) => [r + '-small', ...m.layers.map(l => `${r}-${l}`), ...Object.entries(m.cuts).flatMap(([t, c]) => c.map((q, i) => q[1].length && `${r}-${t}-${i}`))]).filter(Boolean));
  const have = fs.readdirSync(ROOT + '/img/rooms').map(f => f.replace('.webp', '')); assert.deepStrictEqual(names.filter(n => !have.includes(n)), [], 'missing pictures'); assert.deepStrictEqual(have.filter(n => !names.includes(n)), [], 'pictures nobody uses');
  assert.deepStrictEqual(await pg.evaluate(() => { const need = { hall: ['gone', 'ground', 'out'], gallery: ['prised', 'clean'], kitchen: ['gone', 'sink'], library: ['gone'], study: ['gone', 'cabinet', 'desk'], attic: ['gone', 'trunk'], conservatory: [], boathouse: ['gone'] }, bad = []; for (const [r, t] of Object.entries(need)) { const c = D.COUNTS[r], st = D.STATES[r] && !['hall', 'study'].includes(r) ? ['empty', 'pair', 'unclear', 'passed'] : []; for (const k of [...t, ...st, ...(c ? Array.from({ length: c.max - c.min + 1 }, (_, i) => c.min + i).filter(n => n !== 5).map(n => 'n' + n) : [])]) if (!Scenes.pics[r].cuts[k]) bad.push(`${r}: ${k}`); } return bad; }), [], 'missing variations');
  /* run a stand-in clock through ten minutes of each room, far faster than real time */
  const report = await pg.evaluate(() => {
    const out = {}; let ms = performance.now() + 1e6; const box = document.createElement('div'); document.body.append(box);
    for (const [id, m] of Object.entries(Scenes.pics)) {
      box.innerHTML = m.layers.map(l => `<div class="lay-${l}"></div>`).join(''); Lights.show(id, box, m); const R = {};
      for (let i = 0; i < 30 * 600; i++) { ms += 33.3; Lights.tick(ms); for (const [l, v] of Object.entries(Lights.levels)) { const q = R[l] = R[l] || { lo: 9, hi: -9, out: 0, worst: 0, up: false, ups: [], most: 0 }; q.lo = Math.min(q.lo, v); q.hi = Math.max(q.hi, v); if (v < .3) { q.out++; q.worst = Math.max(q.worst, q.out); } else q.out = 0; if (v > .62 && !q.up) { q.up = true; q.ups.push(ms); q.ups = q.ups.filter(t => ms - t < 1000); q.most = Math.max(q.most, q.ups.length); } if (v < .45) q.up = false; } }
      out[id] = R;
    } return out;
  });
  for (const [id, R] of Object.entries(report)) for (const [l, q] of Object.entries(R)) {
    assert(q.most <= 3, `${id} ${l} flashes ${q.most} times in a second`); if (!['bolt', 'beam'].includes(l)) { assert(q.worst / 30 < 4, `${id} ${l} stays out for ${q.worst / 30} seconds`); assert(q.hi - q.lo > .02, `${id} ${l} never moves`); }
    if (l === 'buzz') assert(q.lo < .1, `${id} ${l} never cuts out`); if (l === 'bolt') assert(q.hi > .5, `${id} has no lightning`);
  }
  /* tap every switch twice */
  await pg.reload(); await pg.click('[data-a=seed]'); await pg.fill('#seedbox', 'LAMPS'); await pg.click('[data-m=calm]'); await pg.click('[data-a=begin]'); let n = 0;
  for (const [r, id, l] of await pg.evaluate(() => Object.entries(D.POKES).flatMap(([r, p]) => Object.entries(p).filter(([, s]) => s.lamp).map(([id, s]) => [r, id, s.lamp])))) {
    if (await pg.evaluate(r => Game.S.room !== r, r)) { await pg.click('[data-a=map]'); if (!await pg.evaluate(r => Game.C.locked === r, r)) await pg.click(`[data-a=go][data-v=${r}]`); else { await pg.click('[data-a=close]'); continue; } }
    await pg.waitForFunction(r => document.getElementById('stage').dataset.room === r, r); assert(await pg.evaluate(l => l in Lights.levels, l), `${r} has no ${l} lamps`); const sw = pg.locator(`#spots [data-v="${id}"]`);
    await sw.dispatchEvent('click'); await pg.waitForFunction(l => Lights.levels[l] < .05, l, { timeout: 4000 }); await sw.dispatchEvent('click'); await pg.waitForFunction(l => Lights.levels[l] > .5, l, { timeout: 6000 }); n++;
  }
  const still = await (await b.newContext({ reducedMotion: 'reduce' })).newPage(); await still.goto(PAGE); await still.waitForSelector('#stage.ready'); const a = await still.evaluate(() => JSON.stringify(Lights.levels)); await new Promise(r => setTimeout(r, 1500)); assert.strictEqual(await still.evaluate(() => JSON.stringify(Lights.levels)), a, 'reduced motion holds still');
  assert.deepStrictEqual(errors, []); await b.close(); console.log(`ok   lights: ${names.length} room pictures present, ten minutes watched in ${Object.keys(report).length} scenes, ${n} switches tried`);
})().catch(e => { console.error('FAIL', e.message); process.exit(1); });

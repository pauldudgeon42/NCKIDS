/* Checks that every picture the game can ask for exists, and that each kind of clue shows the thing it describes.
   Needs Playwright. Run: node tests/picture-test.js */
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), assert = require('assert'); const ROOT = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage(), errors = []; pg.on('pageerror', e => errors.push(e.message)); await pg.goto('file://' + ROOT + '/index.html');
  const got = await pg.evaluate(() => {
    const out = {}, put = (n, h) => { out[n] = (/src="([^"]+)"/.exec(h) || [0, 'drawn'])[1]; }, clue = (k, last) => put(`${k.type}${k.trait ? ' ' + k.trait : ''} ${k.value ?? k.who ?? k.tool ?? k.item}${k.two ? ' two' : ''}${k.from ? ' told' : ''}${last ? ' last' : ''}`, Art.clueIcon(k, last));
    for (const s of Object.keys(D.SUSPECTS)) { put('portrait ' + s, Art.por(s)); put('bust ' + s, Art.bust(s)); put('figure ' + s, Art.fig(s)); clue({ type: 'secret', who: s }); clue({ type: 'alibi', who: s }); }
    for (const s of ['tess', 'lady']) { put('bust ' + s, Art.bust(s)); put('figure ' + s, Art.fig(s)); put('portrait ' + s, Art.por(s)); }
    for (const [t, v] of Object.entries(D.TRAITS)) for (const x of Object.keys(v.title)) clue({ type: 'trait', trait: t, value: x });
    for (const t of ['hair', 'height', 'hand', 'scent', 'place']) for (const x of t === 'place' ? ['staff', 'guest'] : Object.keys(D.TRAITS[t].title)) clue({ type: 'mag', trait: t, value: x });
    for (const [type, V] of Object.entries({ touch: D.TOUCH, level: D.LEVELS, mark: D.MARKS, size: D.SIZE, metal: D.METAL, topic: D.TOPIC, tone: D.TONE, fate: D.FATE, grudge: D.GRUDGE })) for (const x of Object.keys(V)) { clue({ type, value: x }); if (['size', 'metal', 'level', 'fate', 'grudge'].includes(type)) clue({ type, value: x, from: 'tip' }); if (type === 'metal') clue({ type, value: x }, true); }
    for (const x of ['empty', 'occupied', 'unclear', 'passed']) clue({ type: 'state', value: x }); clue({ type: 'state', value: 'occupied', two: true });
    for (const t of Object.keys(D.TOOLS)) clue({ type: 'tool', tool: t }); for (const i of ['key', 'code', 'sheet']) clue({ type: 'item', item: i });
    for (const n of [...Object.keys(D.HIDES), ...Object.keys(D.TREASURES), ...Object.keys(D.GADGETS).map(g => ({ shoes: 'quiet' }[g] || g)), 'letter', 'envelope', 'candle', 'biscuit', 'mag', 'book', 'map', 'accuse', 'door', 'eye', 'menu', 'lock', 'speech', 'bulb']) put('icon ' + n, Art.icon(n));
    const seen = new Set(); for (const w of Object.keys(D.WHYS)) seen.add(w); for (const w of seen) put('why ' + w, Art.icon('why', w));
    return { out, pics: [...Art.PICS] };
  });
  const missing = Object.entries(got.out).filter(([, f]) => f !== 'drawn' && !fs.existsSync(path.join(ROOT, f))), files = Object.entries(got.out).filter(([n, f]) => f !== 'drawn' && !/^(icon|portrait|bust|figure|alibi)/.test(n) && !/told/.test(n)), twice = files.filter(([, f], i) => files.findIndex(q => q[1] === f) !== i);
  const drawn = Object.entries(got.out).filter(([n, f]) => f === 'drawn' && !/icon (book|map|accuse|door|eye|menu|lock|speech|bulb)/.test(n)), nofile = got.pics.filter(f => !fs.existsSync(`${ROOT}/img/props/${f}.webp`)), spare = fs.readdirSync(ROOT + '/img/props').filter(f => !got.pics.includes(f.replace('.webp', '')));
  assert.deepStrictEqual({ errors, missing, twice, drawn, nofile, spare }, { errors: [], missing: [], twice: [], drawn: [], nofile: [], spare: [] });
  console.log(`ok   pictures: ${Object.keys(got.out).length} uses checked, ${got.pics.length} pictures, none missing, none shared by two clues`); await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });

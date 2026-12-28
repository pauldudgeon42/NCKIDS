/* Pictures: which finished picture goes with each guest, clue and object, and the few gilt line drawings on the buttons.
   The pictures themselves are made by the scripts in art-src/people-and-props. */
(function () {
  const INK = '#1a1322';
  const st = (f, s, x) => `fill="${f || 'none'}" stroke="${s ? INK : 'none'}" stroke-width="${s || 0}" stroke-linejoin="round" stroke-linecap="round" ${x || ''}`;
  const p = (d, f, s = 4, x) => `<path d="${d}" ${st(f, s, x)}/>`;
  const r = (x, y, w, h, f, s = 4, rx = 3, e) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" ${st(f, s, e)}/>`;
  const c = (x, y, R, f, s = 4, e) => `<circle cx="${x}" cy="${y}" r="${R}" ${st(f, s, e)}/>`;
  const e = (x, y, a, b, f, s = 4, x2) => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" ${st(f, s, x2)}/>`;
  const l = (d, col = INK, w = 3, x) => `<path d="${d}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x || ''}/>`;
  const at = (x, y, inner, s = 1, rot = 0) => `<g transform="translate(${x} ${y}) scale(${s}) rotate(${rot})">${inner}</g>`;
  const rep = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('');
  function rnd(seed) { let h = seed * 2654435761 >>> 0; const f = () => { h = (h + 0x6d2b79f5) | 0; let t = Math.imul(h ^ (h >>> 15), 1 | h); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; f.i = (a, b) => a + Math.floor(f() * (b - a + 1)); f.of = a => a[Math.floor(f() * a.length)]; return f; }
  const svg = (inner, vb, cls = '', extra = '') => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" class="${cls}" ${extra} aria-hidden="true">${inner}</svg>`;

  /* ---------- drawn icons on a 100 × 100 sheet ---------- */
  const GILT = '#dcb76c', gilt = (d, k = GILT) => `<path class="gl" d="${d}" fill="none" stroke="${k}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;
  const I = {
    bulb: () => p('M50 10C28 10 20 32 32 48Q39 57 39 66H61Q61 57 68 48C80 32 72 10 50 10Z', '#ffe2a0', 4) + l('M42 62L40 42L47 50L50 38L53 50L60 42L58 62', '#b3521c', 2.5) + r(39, 66, 22, 20, '#c2913f', 4) + l('M39 73H61M39 80H61', INK, 2.5),
    // buttons: thin gilt lines
    book: () => gilt('M50 26C40 18 24 18 12 22V78C24 74 40 74 50 82C60 74 76 74 88 78V22C76 18 60 18 50 26ZM50 26V82M22 34Q32 32 40 36M22 46Q32 44 40 48M60 36Q68 32 78 34M60 48Q68 44 78 46'),
    map: () => gilt('M10 24L37 14L63 24L90 14V76L63 86L37 76L10 86ZM37 14V76M63 24V86') + gilt('M18 66q8 -18 14 -14M44 44q8 -8 12 2M70 40l10 10M80 40l-10 10', '#e2664e'),
    accuse: () => gilt('M8 44H20V80H8ZM20 48L34 46L44 34Q50 28 54 34Q56 40 50 46H84Q92 46 92 52Q92 58 84 58H60M60 58Q68 58 66 65Q64 70 56 69Q62 72 58 78Q54 82 46 80H34L20 76'),
    door: () => gilt('M24 90V34Q24 10 50 10Q76 10 76 34V90ZM14 90H86M34 90V38Q34 20 50 20Q66 20 66 38V90M50 20V90') + `<circle cx="58" cy="58" r="3.5" fill="${GILT}"/>`,
    eye: () => gilt('M8 50Q50 12 92 50Q50 88 8 50ZM50 34A16 16 0 1 0 50 66A16 16 0 1 0 50 34M50 6V14M26 12L30 20M74 12L70 20') + `<circle cx="50" cy="50" r="6" fill="${GILT}"/>`,
    menu: () => gilt('M18 30H82M26 50H74M18 70H82'),
    lock: () => gilt('M32 44V32Q32 14 50 14Q68 14 68 32V44M22 44H78V88H22ZM50 60A5 5 0 1 0 50 70A5 5 0 1 0 50 60M50 70V78'),
    speech: () => gilt('M12 20H88V68H50L32 86V68H12ZM26 36H74M26 50H60'),
  };
  /* ---------- the finished pictures: modelled, lit and inked, one small file each ---------- */
  const PICS = new Set(`astrolabe atlas bath bird biscuit candle charm clock cocoa egg engine envelope fate_kept fate_sold fountain glass globe glove_damp glove_dusty
    glove_oily grudge_angry grudge_fond gull hair_dark hair_red hair_silver hand_left hand_right handbook hatpin height_short height_tall horn icepick item_code item_key
    item_sheet kettle key lantern last_false last_true letter level_ground level_out level_up mag magnet mark_clean mark_picked mark_prised metal_false metal_true palette
    picks poker quiet scent_lavender scent_peppermint scent_pipe-smoke secret_brine secret_crane secret_odette secret_pottle secret_quill secret_rory secret_sable
    secret_thrupp shoes_hobnail shoes_rubber shoes_smooth size_big size_small state_empty state_occupied state_pair state_passed state_unclear tiara timer_hair_dark
    timer_hair_red timer_hair_silver timer_hand_left timer_hand_right timer_height_short timer_height_tall timer_place_guest timer_place_staff timer_scent_lavender
    timer_scent_peppermint timer_scent_pipe-smoke tone_promise tone_threat topic_future topic_money topic_past torch wedge_kept wedge_sold why_blackmail why_bribe why_debt
    why_dream why_justice why_profit why_reclaim why_rescue why_ruin why_sabotage`.split(/\s+/));
  const file = (k, v) => (v === undefined || v === '' ? k : `${k}_${v}`).replace(/ /g, '-');
  const pic = (src, cls, alt = '') => `<img src="img/${src}.webp" class="${cls}" alt="${alt}" draggable="false">`;
  const icon = (k, v, cls = 'ico') => { const f = file(k, v); if (PICS.has(f)) return pic('props/' + f, cls); if (!I[k]) throw Error('No picture called ' + f); return svg(I[k](v), '0 0 100 100', cls); };
  const por = (id, cls = 'por') => pic(`people/${id}-head`, cls), bust = (id, cls = 'por') => pic(`people/${id}-face`, cls);
  const fig = (id, cls = 'fig') => pic('people/' + id, cls);
  /* Which picture goes with a clue. Things people say show the person who said them; things a thief passed on show a letter. */
  const clueIcon = (k, last) => {
    const by = t => icon(t, k.value), told = () => icon('letter');
    const f = { topic: () => by('topic'), tone: () => by('tone'), trait: () => by(k.trait), touch: () => by('glove'), mark: () => by('mark'), level: () => k.from ? told() : by('level'), size: () => k.from ? told() : by('size'),
      metal: () => k.from ? told() : by(last ? 'last' : 'metal'), state: () => icon('state', k.two ? 'pair' : k.value), mag: () => icon('timer_' + k.trait, k.value), fate: () => by(k.from ? 'wedge' : 'fate'),
      grudge: () => k.from ? told() : by('grudge'), secret: () => icon('secret', k.who), tool: () => icon(k.tool), item: () => icon('item', k.item) };
    return (f[k.type] || (() => por(k.who, 'ico por')))();
  };
  /* Fetch every picture quietly in the background, so none pops in late. */
  const preload = () => { const L = [...['brine', 'odette', 'quill', 'pottle', 'crane', 'sable', 'rory', 'thrupp', 'tess'].flatMap(n => [`people/${n}-head`, `people/${n}-face`, 'people/' + n]), ...[...PICS].map(f => 'props/' + f)]; const next = () => { const f = L.shift(); if (!f) return; const i = new Image(); i.onload = i.onerror = () => setTimeout(next, 20); i.src = `img/${f}.webp`; }; next(); next(); };

  window.Art = { PICS, preload, bust, por, fig, INK, p, r, c, e, l, at, rep, rnd, svg, icon, clueIcon };
})();

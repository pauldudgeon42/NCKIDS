/* The game itself: what's on screen, what you've found, the clock, the notebook and the accusation. */
(function () {
  const $ = id => document.getElementById(id);
  const SAVE = 'gullwick.run4', BOOK = 'gullwick.casebook', PREFS = 'gullwick.prefs';
  const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (err) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (err) { /* private window: play on without saving */ } }, del(k) { try { localStorage.removeItem(k); } catch (err) { /* same */ } } };
  const prefs = Object.assign({ sound: true, music: true, spots: matchMedia('(hover: none)').matches }, store.get(PREFS, {}));
  Object.assign(Sound.on, { sound: prefs.sound, music: prefs.music });
  const book = Object.assign({ runs: 0, wins: 0, solved: 0, caught: {}, magpies: {}, endings: {}, log: [] }, store.get(BOOK, {}));
  const { COST, NIGHTS, START, list, cap } = Case;
  let S = null, C = null, sheet = null, talk = null, pinA = null, filter = 'all', pick = {};
  

  const has = id => S.known.includes(id), gear = g => S.gadgets.includes(g), clue = id => C.clue[id];
  const nm = s => D.SUSPECTS[s].name, T = () => D.TREASURES[C.treasure].name;
  const clock = m => { const t = START + m, h = Math.floor(t / 60) % 24, mm = String(t % 60).padStart(2, '0'); return `${(h + 11) % 12 + 1}:${mm} ${h < 12 ? 'am' : 'pm'}`; };
  const budget = () => C.minutes + (gear('cocoa') ? 30 : 0);
  const timed = () => S.mode === 'timed';
  const cost = k => k === 'move' && gear('shoes') ? 2 : k === 'search' && gear('torch') ? 8 : k === 'ask' && gear('charm') ? 2 : COST[k];
  const mins = k => timed() ? `<small>${cost(k)} min</small>` : '';
  const homes = () => C.homes(C.twists.includes('restless') ? Math.floor(S.used / 30) : 0);
  const fill = (t, o = {}) => t.replace(/\{in\}/g, D.ROOMS[o.room]?.in).replace(/\{true\}/g, D.ROOMS[C.truth]?.in).replace(/\{other\}|\{x\}/g, o.other ? nm(o.other) : '').replace(/\{t\}/g, (m, i, s) => i === 0 || /[.!?…“] ?$/.test(s.slice(0, i).slice(-2)) ? cap(T()) : T()).replace(/\{near\}/g, o.near || '').replace(/\{doing\}/g, o.doing || '').replace(/\{(oHe|ohe|ohim)\}/g, (m, k) => { const he = o.other && D.SUSPECTS[o.other].they === 'he'; return { oHe: he ? 'He' : 'She', ohe: he ? 'he' : 'she', ohim: he ? 'him' : 'her' }[k]; });
  const about = (t, who) => { const V = D.SUSPECTS[who], m = V.they === 'he' ? ['he', 'him', 'his'] : ['she', 'her', 'her']; return t.replace(/\{name\}/g, V.name).replace(/\{Name\}/g, V.name).replace(/\{they\}/g, m[0]).replace(/\{They\}/g, cap(m[0])).replace(/\{them\}/g, m[1]).replace(/\{their\}/g, m[2]); };
  const why = (y, who) => about(reasons()[y].a, who);
  const reasons = () => Case.reasons(C);
  const save = () => { if (S) store.set(SAVE, S); };

  /* ---------- what each clue says ---------- */
  const nextTip = (k, t) => ({ title: `${nm(k.by)}’s tip`, text: `There was a second letter on the back of ${nm(k.by)}’s, half rubbed out and meant for tonight’s thief. “${t[k.value].next}”`, short: t[k.value].short });
  const signSaid = k => { const tip = S.facts.map(f => f.split(':')).find(f => f[0] === 'sign' && f[1] === k.trait); return tip && (k.night !== S.night || !S.solved.wires) ? tip : null; };       // a sign heard from a thief, and not found on a timer
  function describe(k) {
    const V = k.who && D.SUSPECTS[k.who];
    switch (k.type) {
      case 'trait': { const t = D.TRAITS[k.trait]; return { title: t.title[k.value], text: fill(t.text(k.value), k), short: t.list(k.value) }; }
      case 'touch': return D.TOUCH[k.value];
      case 'level': return k.from ? nextTip(k, D.LEVELS) : D.LEVELS[k.value];
      case 'mark': return D.MARKS[k.value];
      case 'size': return k.from ? nextTip(k, D.SIZE) : D.SIZE[k.value];
      case 'metal': return k.from ? nextTip(k, D.METAL) : (C.last ? D.METAL_LAST : D.METAL)[k.value];
      case 'state': return { title: `${D.ROOMS[k.room].name} at nine`, text: D.STATES[k.room][k.two ? 'pair' : k.value], short: { empty: 'Nobody was here at nine', occupied: k.two ? 'Two people were here at nine' : 'Somebody was here at nine', unclear: 'No way to tell who was here', passed: 'Somebody was in and out after nine' }[k.value] };
      case 'tool': return { title: D.TOOLS[k.tool].name, text: D.TOOLS[k.tool][k.value], short: k.value === 'there' ? 'Hasn’t been moved tonight' : 'Missing from its place' };
      case 'secret': return { title: 'An odd thing to find', text: `Hidden ${k.near}: ${V.item}. It has nothing to do with the theft, but somebody will be blushing.`, short: `${V.name} was here at nine` };
      case 'item': return k.item === 'key' ? { title: 'A spare door key', text: `A brass key, found ${k.near}. The tag says “${D.ROOMS[k.opens].name}”.`, short: `Opens the ${D.ROOMS[k.opens].name.toLowerCase()}` }
        : k.item === 'code' ? { title: 'A reminder', text: `A note, found ${k.near}: “Drawer, in case I forget. ${k.rooms.map((q, i) => ['First', 'then', 'then'][i] + ' the number of ' + D.COUNTS[q].what).join(', ')}.”`, short: 'Three numbers for a locked drawer' }
        : { title: 'A page of music', text: `Six notes on a torn page, found ${k.near}. “For the piano. Play it right and she opens up.”`, short: 'A tune for the piano' };
      case 'alibi': return { title: `${V.name}’s story`, text: `“${fill(k.with ? V.pair : V.alone, { room: k.room, other: k.with, doing: V.doing[k.room] })}”`, short: `Says: ${D.ROOMS[k.room].in}${k.with ? `, with ${nm(k.with)}` : ', alone'}` };
      case 'noise': return { title: `What ${V.name} heard`, text: `“${V[k.value]}”`, short: k.value === 'loud' ? 'The theft was noisy' : 'The theft was silent' };
      case 'way': return { title: `What ${V.name} noticed`, text: `“${V[k.value]}”`, short: { up: 'The thief went upstairs', ground: 'In the dark, the thief kept to the ground floor', out: 'The thief went outside' }[k.value] };
      case 'gossip': return { title: `${V.name}’s gossip`, text: `“${fill(V.gossip, { other: k.about })}”`, short: `Points at ${nm(k.about)}` };
      case 'watch': return { title: `${V.name}, looked over`, text: `${V.name} is ${k.height}, with ${k.hair} hair. Reaches for things with the ${k.hand} hand, is wearing ${D.TRAITS.shoes.say[k.shoes]} and smells of ${k.scent}.`, short: `${cap(k.hand)}-handed, ${D.TRAITS.shoes.say[k.shoes]}, ${k.scent}` };
      case 'worry': return { title: `${V.name}’s worry`, text: `“${V.worry[k.value]}”`, short: cap(D.TOPIC[k.value].mind) };
      case 'topic': return { ...D.TOPIC[k.value], text: fill(D.TOPIC[k.value].text, k) };
      case 'tone': return D.TONE[k.value];
      case 'fate': { if (k.from) return { title: 'A page of the catalogue', text: `From your notes on night 4. ${D.WEDGE[k.value].text}`, short: D.WEDGE[k.value].short }; const f = D.FATE[k.value], t = clue(k.sign); return { ...f, text: `${f.text} Wired to the fuses is one last timer, still warm. ${D.TIMER[t.trait].text(t.value)}` }; }
      case 'grudge': return k.from ? { title: `${nm(k.by)}’s tip`, text: `${nm(k.by)} once wrote back, and asked what the Magpie had against Lady Gullwick. The answer: “${D.GRUDGE[k.value].said}”`, short: D.GRUDGE[k.value].short } : D.GRUDGE[k.value];
      case 'mag': {
        const t = D.TIMER[k.trait], old = k.night !== S.night, said = signSaid(k), tip = said;
        if (said) return { title: `${nm(tip[2])}’s tip`, text: `“${D.SIGN[k.trait](k.value, D.SUSPECTS[tip[2]].place === 'staff')}”`, short: t.short(k.value) };
        return { title: old ? `The timer from night ${k.night}` : C.last ? 'The last timer' : 'A clockwork timer', text: `${old ? `From your notes on night ${k.night}.` : C.last ? 'Wired to the fuses, and still warm.' : D.TIMER.text} ${t.text(k.value)}${k.wedge && !old ? ` ${D.WEDGE[k.wedge].text}` : ''}`, short: t.short(k.value) }; }
      case 'absent': return { title: `${V.name} was away`, text: `${V.name} wasn’t in the house on night ${k.night}. Somebody wound the timer in the boathouse that evening, so it wasn’t ${V.name}.`, short: 'Can’t be the Magpie' };
      case 'not': return { title: `${nm(k.by)}’s tip`, text: `${nm(k.by)} and ${V.name} were hanging up their coats together when the Magpie’s letter turned up. So it isn’t ${V.name}.`, short: `Clears ${V.name}` };
      case 'pointed': return { title: `${V.name} pointed the right way`, text: `On night ${pointedOn(k.who)} ${V.name} dropped a hint about ${nm(C.week.thieves[pointedOn(k.who) - 1])}, who turned out to be the thief. The Magpie would never give away a thief who could talk.`, short: 'Can’t be the Magpie' };
      case 'firm': return { title: `${V.name} won’t budge`, text: `“${V.firm}”`, short: 'Sticks to the same story' };
      case 'confession': return { title: `${V.name}’s secret`, text: `“${fill(V.secret)}”`, short: `Really was ${D.ROOMS[k.truth].in}` };
      case 'caught': return { title: C.last ? `${V.name} slips up` : `${V.name} won’t explain`, text: `“${C.last ? V.slip : V.caught}”`, short: C.last ? 'Knows a little too much' : 'Lied, and won’t say why' };
    }
  }
  const pointedOn = s => [1, 2, 3, 4].find(n => S.facts.includes(`pointed:${s}:${n}`));
  const icon = k => k.type === 'mag' && signSaid(k) ? Art.icon('letter') : Art.clueIcon(k, C.last);
  const kindOf = k => ['alibi', 'noise', 'way', 'gossip', 'confession', 'caught', 'firm', 'worry', 'not', 'pointed'].includes(k.type) || k.from === 'tip' ? 'said' : k.type === 'watch' ? 'people' : k.type === 'tool' ? 'tools' : k.type === 'item' ? 'items' : 'found';

  /* ---------- saving and starting ---------- */
  function newRun(mode, seed) {
    S = { v: 3, seed: seed || Case.newSeed(), mode, night: 1, candles: 3, gadgets: [], solvedCount: 0, facts: [], met: [], told: [], pacts: [], sealed: null };
    book.runs++; store.set(BOOK, book); startNight(1);
  }
  function startNight(n) {
    Object.assign(S, { night: n, used: 0, room: 'gallery', known: [], done: {}, solved: {}, searched: {}, pins: {}, lies: {}, marks: {}, wrong: [], late: false, spent: {}, phase: 'intro' });
    C = Case.make(S.seed, n); pick = {}; pinA = null;
    if (S.facts.includes(`next:${n}`)) S.known.push('tip:next');
    if (S.night > 1 && !C.last) for (const s of S.told) if (C.cast.includes(s)) S.known.push(`worry:${s}`);   // you remember what they told you
    if (C.last) for (const id of Object.keys(C.clue)) if (S.facts.includes(id) || id.startsWith('absent:') || (id.startsWith('pointed:') && pointedOn(C.clue[id].who))) { S.known.push(id); if (/^(absent|not|pointed):/.test(id)) mark('who', C.clue[id].who, 'x'); }
    save(); render(); intro();
  }
  function resume() { S = store.get(SAVE, null); if (!S) return title(); C = Case.make(S.seed, S.night); pick = {}; render(); if (S.phase === 'intro') intro(); else if (S.phase === 'gadget') gadgets(); else if (S.phase === 'dealt') startNight(S.night + 1); else if (S.phase === 'choice') choice(); else if (S.phase === 'over' || S.phase === 'won') finale(); else if (S.late) lateSheet(); else { closeSheet(); say(null, `Back to it. ${cap(T())} is still missing.`); } }

  function spend(k) {
    if (S.used === undefined) return; const before = Math.floor(S.used / 30); S.used += cost(k);
    if (C.twists.includes('restless') && Math.floor(S.used / 30) !== before) { toast('You hear doors. The guests are on the move.'); guest(); }
    hud(); if (timed() && !S.late && S.used >= budget()) { S.late = true; save(); setTimeout(lateSheet, 1500); }
  }
  function learn(id) { if (has(id)) return false; S.known.push(id); const k = clue(id); if (k.type === 'tool' && k.value === 'there') mark('how', k.tool, 'x'); if (k.type === 'mag') for (const f of [id, ...(k.wedge ? ['hint:fate'] : [])]) if (!S.facts.includes(f)) S.facts.push(f); if (k.sign) learn(k.sign); if (k.type === 'watch' && !S.met.includes(k.who)) S.met.push(k.who); if (k.type === 'worry' && !S.told.includes(k.who)) S.told.push(k.who); hud(true); return true; }
  function mark(col, id, m) { S.marks[`${col}.${id}`] = m; }

  /* ---------- the scene ---------- */
  /* What this room looks like tonight, and which of its doors and drawers have been opened. */
  const OPENS = { kitchen: ['sink'], study: ['cabinet', 'desk'], attic: ['trunk'] };
  const isOpen = (r, id) => { const s = D.SPOTS[r][id]; return s.kind === 'puzzle' && C.puzzles[s.puzzle] ? !!S.solved[s.puzzle] : !!S.done[`${r}.${id}`]; };
  const variant = r => ({ n: C.counts[r] || 5, gone: Object.values(D.SPOTS[r]).some(s => s.tool && C.missing.includes(s.tool)), mark: r === 'gallery' && C.clue.mark.value, state: C.clue[`state:${r}`] && C.clue[`state:${r}`].value, level: r === 'hall' && C.clue.level.value, open: (OPENS[r] || []).filter(id => isOpen(r, id)) });
  let drawn = null;
  function scene(id) {
    const v = id === 'title' ? null : variant(id), html = Scenes.html(id, v); if (drawn === html) return; drawn = html;
    Scenes.load(id, v).then(() => {
      if (drawn !== html) return; const box = $('scene'), t = document.createElement('div'); t.className = 'layer'; t.innerHTML = html; box.append(t); Lights.show(id, t, Scenes.pics[id]);
      requestAnimationFrame(() => t.classList.add('in')); setTimeout(() => { while (box.firstElementChild !== t && box.children.length > 1) box.firstElementChild.remove(); }, 600); $('stage').classList.add('ready');
    });
  }
  function render() {
    const play = S && S.phase !== undefined; document.body.classList.toggle('playing', !!play); $('hud').hidden = !play; if (!play) return;
    scene(S.room); guest(); spots(); hud(); $('torch').hidden = !C.twists.includes('blackout');
  }
  function guest() {
    const who = homes()[S.room], [x, y, h] = D.STAND[S.room], w = h * 480 / 1401;
    $('guest').innerHTML = who ? `<button data-a="talk" data-v="${who}" style="left:${(x - w / 2) / 16}%;top:${(y - h) / 9}%;width:${w / 16}%;height:${h / 9}%" aria-label="Talk to ${nm(who)}">${Art.fig(who)}<span class="tag">${nm(who)}</span></button>` : '';
  }
  const place = ([x, y, w, h]) => `left:${x / 16}%;top:${y / 9}%;width:${w / 16}%;height:${h / 9}%`;
  /* Things that are only there to be poked at: looking is free, and a lamp can be switched on and off. */
  function poke(id) {
    const s = D.POKES[S.room][id], dark = s.lamp && C.twists.includes('blackout'), lit = s.lamp && !dark && Lights.toggle(s.lamp); Sound.play(s.lamp ? 'click' : 'paper');
    say(null, `<h3>${s.label}</h3><p>${dark ? 'Click. Nothing. Click, click. Still nothing. It’s torchlight or nothing tonight.' : s.lamp ? lit ? s.on : s.out : s.text}</p>`);
  }
  const spotClue = (r, id) => { const s = D.SPOTS[r][id]; return s.kind === 'state' ? `state:${r}` : s.kind === 'tool' ? `tool:${s.tool}` : s.kind === 'mark' || s.kind === 'level' ? s.kind : s.kind === 'slot' ? C.slotClue[`${r}.${id}`] : s.kind === 'puzzle' ? C.puzzles[s.puzzle] : null; };
  const left = r => Object.keys(D.SPOTS[r]).filter(id => { const k = spotClue(r, id); return k && !has(k); }).length;
  /* Clues and ordinary things feel the same to the pointer. The smaller ones go on top, and whatever a guest is standing in front of is out of reach. */
  function spots() {
    const g = homes()[S.room] && D.STAND[S.room], gw = g && g[2] * 480 / 1401, hid = ([x, y, w, h]) => g && Math.abs(x + w / 2 - g[0]) < gw / 2 && y + h / 2 > g[1] - g[2] && y + h / 2 < g[1];
    const all = [...Object.entries(D.POKES[S.room]).filter(([, s]) => !hid(s.box)).map(([id, s]) => [id, s, 'poke']), ...Object.entries(D.SPOTS[S.room]).map(([id, s]) => [id, s, S.done[`${S.room}.${id}`] && !(s.kind === 'puzzle' && C.puzzles[s.puzzle] && !S.solved[s.puzzle]) ? 'seen' : ''])].sort((a, b) => b[1].box[2] * b[1].box[3] - a[1].box[2] * a[1].box[3]);
    $('spots').className = prefs.spots ? 'show' : '';
    $('spots').innerHTML = all.map(([id, s, c]) => `<button class="${c}" data-a="${c === 'poke' ? 'poke' : 'look'}" data-v="${id}" style="${place(s.box)}" aria-label="${s.label}"><span class="tag">${s.label}</span>${c === 'poke' ? '' : '<i></i>'}</button>`).join('');
  }
  function hud(pop) {
    const t = START + S.used, ha = (t % 720) / 2, ma = (t % 60) * 6, end = budget();
    const face = Art.svg(Art.c(50, 50, 44, '#f3e7c8', 6) + Art.l('M50 14V20M50 80V86M14 50H20M80 50H86', Art.INK, 5) + `<g transform="rotate(${ha} 50 50)">${Art.l('M50 50V28', Art.INK, 8)}</g><g transform="rotate(${ma} 50 50)">${Art.l('M50 50V18', '#b3303f', 5)}</g>` + Art.c(50, 50, 5, Art.INK, 0), '0 0 100 100');
    const tool = (a, ic, label, extra = '') => `<button class="hb ${a === 'book' && pop ? 'pop' : ''}" data-a="${a}" aria-label="${label}">${Art.icon(ic)}<span>${label}</span>${extra}</button>`;
    $('hud').innerHTML = `<div class="time">${face}<div><b>${clock(S.used)}</b><small>${timed() ? `Ferry ${clock(end)}` : 'No rush tonight'}</small></div></div>
      <div class="where"><b>${D.ROOMS[S.room].name}</b><small>Night ${S.night} of ${NIGHTS}${gear('glass') ? ` · ${left(S.room)} clue${left(S.room) === 1 ? '' : 's'} left here` : ''}</small></div>
      <div class="candles" title="Wrong accusations left" aria-label="${timed() ? S.candles + ' candles left' : ''}">${timed() ? Array.from({ length: Math.max(3, S.candles) }, (_, i) => `<span class="${i < S.candles ? '' : 'out'}">${Art.icon('candle')}</span>`).join('') : ''}</div>
      <nav>${tool('spots', 'eye', prefs.spots ? 'Hide spots' : 'Show spots')}${tool('map', 'map', 'House')}${tool('book', 'book', 'Notebook', `<em>${S.known.length}</em>`)}${tool('accuse', 'accuse', 'Accuse')}${tool('menu', 'menu', 'Menu')}</nav>`;
  }

  /* ---------- the caption bar ---------- */
  let sayT;
  function say(ic, text, more = '') {
    talk = null; const b = $('say'); b.hidden = false; b.className = ''; clearTimeout(sayT);
    b.innerHTML = `${ic ? `<div class="pic">${ic}</div>` : ''}<div class="txt">${text}${more}</div><button class="x" data-a="hush" aria-label="Close">×</button>`;
    void b.offsetWidth; b.className = 'in';
  }
  function showClue(k, fresh) { const d = describe(k); say(icon(k), `<h3>${d.title}</h3><p>${d.text}</p>`, fresh ? '<p class="new">Added to your notebook</p>' : ''); }
  function hush() { $('say').hidden = true; talk = null; }
  const quiet = () => { clearTimeout(toastT); $('toast').className = ''; };
  let toastT; function toast(t) { const b = $('toast'); b.textContent = t; b.className = 'in'; clearTimeout(toastT); toastT = setTimeout(() => { b.className = ''; }, 3200); }

  function look(id) {
    const s = D.SPOTS[S.room][id], key = `${S.room}.${id}`, first = !S.done[key];
    if (s.kind === 'count') { S.done[key] = 1; save(); spots(); return say(null, `<h3>${s.label}</h3><p>${s.text}</p>`, S.known.includes('item:code') && C.codeRooms.includes(S.room) && C.puzzles.code ? '<p class="new">This is one of the numbers for the drawer. Count carefully.</p>' : ''); }
    if (s.kind === 'hide') return hideSpot(id);
    if (s.kind === 'puzzle' && C.puzzles[s.puzzle]) return S.solved[s.puzzle] ? showClue(clue(C.puzzles[s.puzzle])) : puzzle(s.puzzle);
    const k = spotClue(S.room, id); S.done[key] = 1;
    if (first) spend('look');
    if (k) { const fresh = learn(k); if (fresh) Sound.play('clue'); showClue(clue(k), fresh); if (fresh && clue(k).type === 'tool' && clue(k).value === 'there') toast(`Crossed off: ${D.TOOLS[clue(k).tool].a}`); }
    else { if (first) Sound.play('dud'); say(null, `<h3>${s.label}</h3><p>${s.dud}</p>`); }
    save(); spots(); hud(); scene(S.room);
  }
  function hideSpot(id) {
    const h = D.HIDES[id];
    if (S.searched[id]) return say(Art.icon(id), `<h3>${h.name}</h3><p>${id === C.hide ? `${cap(T())} is in here! You leave it where it is, so the thief won’t know that you know.` : 'You’ve searched every inch. Nothing.'}</p>`);
    say(Art.icon(id), `<h3>${h.name}</h3><p>${h.look} ${cap(T())} could be inside, but it would take time to find out.</p>`, `<p><button class="btn" data-a="search" data-v="${id}">Search it properly ${mins('search')}</button></p>`);
  }
  function search(id) {
    if (S.searched[id]) return; S.searched[id] = 1; S.done[`${S.room}.${id}`] = 1; const h = D.HIDES[id];
    if (id === C.hide) { for (const x of Object.keys(D.HIDES)) mark('where', x, x === id ? 'ok' : 'x'); Sound.play('win'); say(Art.icon(C.treasure), `<h3>Found it!</h3><p>${cap(T())}, tucked inside ${h.a}. You put it back and say nothing. Now for the thief.</p>`); }
    else { mark('where', id, 'x'); Sound.play('dud'); say(Art.icon(id), `<h3>${h.name}</h3><p>You search every inch of it. Nothing but disappointment. You cross it off.</p>`); }
    spend('search'); save(); spots();
  }

  /* ---------- talking ---------- */
  function openTalk(who, line) {
    const V = D.SUSPECTS[who]; closeSheet(); talk = who; S.hi = S.hi || {}; S.hi[who] = S.hi[who] || S.night;
    const q = (id, label, k) => { const got = has(`${id}:${who}`); return `<button class="${got ? 'got' : ''}" data-a="ask" data-v="${id}">${label}${got ? '<small>asked</small>' : mins(k)}</button>`; };
    const b = $('say'); b.hidden = false;
    b.innerHTML = `<div class="pic big">${Art.bust(who)}</div><div class="txt"><h3>${V.name} <span>${V.role}</span></h3><p class="line">${line || `“${C.last ? V.last : S.night > 2 && S.hi[who] && S.hi[who] < S.night ? V.later : V.hello}”`}</p><div class="asks">${q('alibi', 'Where were you at nine?', 'ask')}${q('heard', 'Did you notice anything?', 'ask')}${q('watch', 'Look them over', 'watch')}${C.last ? '' : q('worry', 'What’s on your mind?', 'watch')}${S.lies[who] ? q('confront', 'That wasn’t true, was it?', 'ask').replace('class="', 'class="hot ') : ''}${gear('handbook') && !S.spent.handbook && has(`alibi:${who}`) ? '<button data-a="guide">Check the Lie-Spotter’s Guide</button>' : ''}</div></div><button class="x" data-a="hush" aria-label="Close">×</button>`;
    b.className = 'in talk';
  }
  function ask(id) {
    const key = `${id}:${talk}`, who = talk, k = clue(key); if (!k) return;
    if (!has(key)) { spend(id === 'watch' || id === 'worry' ? 'watch' : 'ask'); learn(key); Sound.play('paper'); if (k.type === 'confession') { mark('who', who, 'x'); toast(`${nm(who)} is cleared`); } if (k.type === 'caught') mark('who', who, '?'); if (k.type === 'firm') toast(`${nm(who)} looks you straight in the eye.`); save(); }
    openTalk(who, describe(k).text);
  }
  function guide() {
    const who = talk; S.spent.handbook = 1; const lie = !!C.alibi[who].lie; Sound.play('paper');
    if (lie) S.lies[who] = 1; else mark('who', who, 'x'); save();
    openTalk(who, lie ? `The Guide is clear. Shifty eyes, twitching thumb: ${nm(who)} is lying about where ${D.SUSPECTS[who].they} was.` : `The Guide is clear. Steady hands, steady voice: ${nm(who)} is telling the truth. You cross ${him(who)} off.`);
  }

  /* ---------- sheets: everything that covers the scene ---------- */
  let back = null;
  function openSheet(name, html, cls = '') { if (!sheet) back = document.activeElement; const still = sheet === name; sheet = name; const b = $('sheet'); b.hidden = false; b.className = `${cls} s-${name}${still ? ' still' : ''}`; b.innerHTML = html; b.scrollTop = 0; b.tabIndex = -1; b.focus({ preventScroll: true }); }
  function closeSheet() { sheet = null; $('sheet').hidden = true; $('sheet').innerHTML = ''; if (back && back.isConnected) back.focus({ preventScroll: true }); back = null; }
  const shut = '<button class="x" data-a="close" aria-label="Close">×</button>';

  function title() {
    S = store.get(SAVE, null); document.body.classList.remove('playing'); $('hud').hidden = true; $('say').hidden = true; $('guest').innerHTML = $('spots').innerHTML = ''; $('torch').hidden = true; scene('title');
    const go = S && !['over', 'won'].includes(S.phase);
    openSheet('title', `<div class="cover"><h1>Night at <br>Gullwick House</h1><p>A storm, a stolen treasure and a house full of suspects. The answer is different every night.</p>
      <div class="menu">${go ? `<button class="btn main" data-a="resume">Continue: night ${S.night}</button>` : ''}
      <button class="btn ${go ? '' : 'main'}" data-a="new" data-v="timed">New run<small>Five nights against the clock, three candles</small></button>
      <button class="btn" data-a="new" data-v="calm">Relaxed run<small>No clock, and wrong guesses cost nothing</small></button></div>
      <div class="row"><button class="link" data-a="how">How to play</button><button class="link" data-a="casebook">Casebook</button><button class="link" data-a="seed">Enter a case number</button><button class="link" data-a="prefs">Sound</button></div></div>`);
  }
  const RULES = [['mark', 'prised', 'Search the rooms', 'Tap anything that looks interesting. Turn on “Show spots” if you’d rather not hunt.'], ['speech', '', 'Question the guests', 'Everyone tells the truth about what they saw and heard. The thief lies about where they were, and might even name a companion. Somebody else may lie too, to hide something silly.'], ['book', '', 'Pin clues together', 'In the notebook, pick two clues. If one proves or disproves the other, you’ll find out, and the names cross themselves off.'], ['accuse', '', 'Make your accusation', 'Name the thief, the tool, the hiding place and, from the second night, the reason. Get it wrong and you lose a candle, but you’ll hear how many answers were right.'], ['mag', '', 'Unmask the Magpie', 'Somebody is putting the thieves up to it. The fuse box in the boathouse gives away one thing about them each night, and you’ll need it on the last. Listen to the gossip, too. Now and then somebody points at the real thief, and that’s something the Magpie would never do.'], ['state', 'occupied', 'Mind the clock', 'Looking, asking, walking and searching all use up minutes. When the ferry leaves, the searching stops, so choose what matters.']];
  const how = () => openSheet('how', `<div class="paper">${shut}<h2>How to play</h2><div class="rules">${RULES.map(([i, v, h, t]) => `<div>${Art.icon(i, v)}<div><h3>${h}</h3><p>${t}</p></div></div>`).join('')}</div><p>After each solved case you can take a gadget, or let the thief talk and hear what they know.</p><p><b>Keys:</b> N notebook, H house, S show spots, Esc close.</p><button class="btn main" data-a="close">Got it</button></div>`);
  const seedSheet = err => openSheet('seed', `<div class="paper small">${shut}<h2>Enter a case number</h2><p>Every run has a case number. Type a friend’s to play exactly the same five nights.</p><form id="seedform"><input id="seedbox" maxlength="10" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Case number" placeholder="For example GULL42">${err ? `<p class="err">${err}</p>` : ''}<button class="btn main" data-m="timed">Play it</button><button class="btn" data-m="calm">Play it relaxed</button></form></div>`);
  const prefSheet = () => openSheet('prefs', `<div class="paper small">${shut}<h2>${S && C && document.body.classList.contains('playing') ? 'Menu' : 'Sound'}</h2>${S && C && document.body.classList.contains('playing') ? `<p>Case number <b class="seed">${S.seed}</b>, night ${S.night}. Your game saves itself as you go.</p>` : ''}<div class="stack"><button class="btn" data-a="toggle" data-v="sound">Sound effects: ${prefs.sound ? 'on' : 'off'}</button><button class="btn" data-a="toggle" data-v="music">Music: ${prefs.music ? 'on' : 'off'}</button>${document.fullscreenEnabled ? '<button class="btn" data-a="full">Full screen</button>' : ''}<button class="btn" data-a="how">How to play</button>${document.body.classList.contains('playing') ? '<button class="btn" data-a="title">Save and go to the title</button>' : ''}</div></div>`);

  function intro() {
    const tw = C.twists.map(t => `<li><b>${D.TWISTS[t].name}.</b> ${D.TWISTS[t].text}</li>`).join('');
    const was = S.night > 1 && C.week.thieves[S.night - 2];
    const gone = was && (S.pacts.includes(was) ? `${nm(was)} has gone home with a flea in ${D.SUSPECTS[was].they === 'he' ? 'his' : 'her'} ear and a promise to behave.` : `${nm(was)} has gone across on the ferry with the constable, still talking about a letter with a magpie’s feather on it.`);
    const t1 = [`On Saturday Lady Gullwick is selling her treasures. Until then she’s showing them to her friends, one a night, for five stormy nights. On the first night, at nine on the dot, every light in the house goes out. When they come back on, a glass case is empty.`,
      `${gone} Lady Gullwick won’t hear of cancelling. “I will not be frightened out of my own music room,” she says. “And whoever stays away tomorrow will look very guilty indeed.” So nobody dares to. The constable looks over the fuse box at seven, and finds nothing wrong with it. At nine, out go the lights.`,
      `${gone} That’s two thieves, both put up to it by somebody who signs with a magpie’s feather, and that somebody is still in the house. Lady Gullwick sits beside the case herself, until a note calls her upstairs at five to nine. Nobody will admit to writing it. The constable has nailed the fuse box shut. By nine the nails are in a neat row on the workbench, and it all goes dark.`,
      `${gone} The faces round the table keep changing, and nobody will sit with their back to a door. The constable stands guard over the fourth treasure, until his helmet goes missing. He finds it in the rain barrel, twenty minutes too late. At nine the music room goes black.`,
      `${gone} Only four guests are left. By now everybody has heard about the letters, and nobody will fall for one. If the Magpie wants the last treasure, the Magpie will have to come and take it. Lady Gullwick asks who’ll sit up with the case. All four put a hand up, so nobody trusts anybody, and nobody sits. At nine the lights go out.`][S.night - 1];
    const task = C.last ? `Tonight the thief <b>is the Magpie</b>. Find out <b>who</b>, with <b>what tool</b>, <b>where</b> it’s hidden, and <b>why</b> the Magpie did it all` : `Find out <b>who</b> took it, <b>what tool</b> they used${reasons() ? ', <b>where</b> it’s hidden and <b>why</b> they did it' : ' and <b>where</b> it’s hidden'}`;
    openSheet('intro', `<div class="paper wide"><div class="stolen">${Art.icon(C.treasure)}<small>Stolen at nine o’clock</small></div><div><p class="kick">Night ${S.night} of ${NIGHTS}</p><h2>The case of ${T()}</h2><p>${t1} Gone: ${T()}, ${D.TREASURES[C.treasure].blurb}.</p><p>${task}${timed() ? `, before the ferry leaves at <b>${clock(budget())}</b>` : ''}.</p>${tw ? `<ul class="tw">${tw}</ul>` : ''}<div class="lineup">${C.cast.map(s => `<figure><span class="ph">${Art.por(s)}</span><figcaption>${nm(s)}</figcaption></figure>`).join('')}</div><button class="btn main" data-a="begin">Start in the music room</button></div></div>`);
  }
  function begin() { S.phase = 'play'; save(); closeSheet(); Sound.play('thunder'); render(); say(Art.bust('tess'), `<h3>Tess Arkwright</h3><p>${S.night === 1 ? 'Right. The display case first. Then the rug in the hall, and then I start asking awkward questions.' : C.last ? 'Just you and me tonight, Magpie. Let’s see what my notes say about you.' : ['Here we go again. Display case first, then questions. And I want a look at that fuse box.', 'Third time. Somebody here is getting good at this, so I’d better be better.', 'Four nights, four empty cases. Fuse box, notebook, questions. In that order, if I can manage it.'][S.night - 2]}</p>`); }

  /* The house, cut open like a doll's house. */
  function map() {
    const at = homes(), lock = r => C.locked === r && !has('item:key');
    const cell = r => `<button class="cell c-${r} ${r === S.room ? 'here' : ''}" data-a="go" data-v="${r}" aria-label="${D.ROOMS[r].name}${at[r] ? ', ' + nm(at[r]) + ' is here' : ''}${lock(r) ? ', locked' : ''}">${Scenes.img(r, variant(r))}${at[r] ? `<span class="who">${Art.por(at[r])}</span>` : ''}${lock(r) ? `<span class="lock">${Art.icon('lock')}</span>` : ''}<b>${D.ROOMS[r].name}${gear('glass') && !lock(r) ? ` <i>${left(r)}</i>` : ''}</b></button>`;
    openSheet('map', `<div class="house ${gear('biscuit') && !S.spent.biscuit ? 'withdog' : ''}">${shut}<h2>Gullwick House</h2><p>${timed() ? `Walking to another room takes ${cost('move')} minutes.` : 'Where next?'}</p><div class="cut"><div class="roof" aria-hidden="true"></div>${['attic', 'library', 'study', 'kitchen', 'hall', 'gallery', 'boathouse', 'conservatory'].map(cell).join('')}</div>${gear('biscuit') && !S.spent.biscuit ? `<button class="btn dog" data-a="biscuit">${Art.icon('biscuit')} Ask Biscuit where to look</button>` : ''}</div>`, 'dim');
  }
  function go(r) {
    if (r === S.room) return closeSheet();
    if (C.locked === r && !has('item:key')) { Sound.play('nope'); return toast('Locked. The key must be somewhere in the house.'); }
    S.room = r; hush(); closeSheet(); Sound.play('step'); spend('move'); save(); render();
  }
  function biscuit() {
    const rank = r => Object.keys(D.SPOTS[r]).reduce((n, id) => { const k = spotClue(r, id); return n + (k && !has(k) ? { trait: 5, touch: 4, topic: 4, item: 4, secret: 4, mag: 3, fate: 4, grudge: 3, tone: 3, level: 3, mark: 3, size: 2, metal: 2 }[clue(k).type] || 1 : 0); }, 0);
    const best = Object.keys(D.ROOMS).filter(r => C.locked !== r || has('item:key')).sort((a, b) => rank(b) - rank(a))[0];
    S.spent.biscuit = 1; save(); Sound.play('bark'); map(); const el = document.querySelector('.c-' + best); if (el) el.classList.add('sniff'); toast(`Biscuit pulls towards the ${D.ROOMS[best].name.toLowerCase()}.`);
  }

  /* ---------- the notebook ---------- */
  const TABS = { all: 'Everything', found: 'Evidence', said: 'Statements', people: 'Guests', tools: 'Tools', magpie: 'The Magpie' };
  const row = (col, id, pic, name, sub) => { const m = S.marks[`${col}.${id}`] || ''; return `<li class="m-${m || 'none'}"><span class="p">${pic}</span><span class="n"><b>${name}</b>${sub ? `<small>${sub}</small>` : ''}</span><button data-a="mark" data-v="${col}.${id}" aria-label="${name}: ${{ '': 'not marked', x: 'ruled out', '?': 'suspicious', ok: 'certain' }[m]}. Change mark">${{ '': '', x: '✗', '?': '?', ok: '✓' }[m]}</button></li>`; };
  function dossier(s) { const w = has(`watch:${s}`), m = w || S.met.includes(s), t = C.traits[s]; return `${t.height}, ${t.hair} hair${m ? `, ${t.hand}-handed, ${t.scent}` : ''}${w ? `, ${D.TRAITS.shoes.say[t.shoes]}` : ''}`; }
  const toolSays = v => `${v.noise === 'loud' ? 'Noisy' : 'Quiet'}, ${v.size === 'small' ? 'fits a pocket' : 'too long for a pocket'}`;
  const ledger = () => `<div class="ledger"><h3>Who did it?</h3><ul>${C.cast.map(s => row('who', s, Art.por(s), nm(s), dossier(s))).join('')}</ul><h3>With what?</h3><ul class="two">${Object.entries(D.TOOLS).map(([t, v]) => row('how', t, Art.icon(t), v.name, toolSays(v))).join('')}</ul><h3>Hidden where?</h3><ul class="two">${Object.entries(D.HIDES).map(([h, v]) => row('where', h, Art.icon(h), v.name)).join('')}</ul>${reasons() ? `<h3>${C.last ? 'Why did the Magpie do it?' : 'Why did they do it?'}</h3><ul class="two why">${Object.entries(reasons()).map(([y, v]) => row('why', y, Art.icon('why', y), v.name)).join('')}</ul>` : ''}</div>`;
  /* What the week has turned up about whoever is behind it all. */
  function magpiePage() {
    const w = C.week, b = Case.magpieBoard(C, S.facts, S.met), says = { caught: o => `Caught on night ${o.night}. Took orders, didn’t give them.`, away: (o, s) => `${w.who[s].place === 'staff' ? `Had night ${o.night} off` : `Wasn’t here on night ${o.night}`}, so couldn’t have wound the timer.`, word: () => 'Cleared by a thief who talked.', pointed: o => `Pointed at the real thief on night ${o.night}. The Magpie would never do that.`, mark: o => `Doesn’t match: ${D.TIMER[o.trait].short(w.who[w.magpie][o.trait]).replace('The Magpie', 'the Magpie')}.` };
    const fact = (ic, top, text, cls = '') => `<li class="${cls}">${ic}<span><b>${top}</b>${text}</span></li>`;
    const got = w.timers.map((a, i) => { const v = w.who[w.magpie][a], n = i + 1, tip = n > S.night || (S.facts.some(f => f.startsWith(`sign:${a}:`)) && !(S.night === 5 && n === 5 && S.solved.wires)); return S.facts.includes('mag:' + a) ? fact(tip ? Art.icon('letter') : Art.icon('timer_' + a, v), tip ? 'A thief’s tip' : `Night ${n}`, D.TIMER[a].short(v)) : n <= S.night ? fact(Art.icon('mag'), `Night ${n}`, n === S.night ? 'Not found yet. Try the fuse box.' : 'You never opened the fuse box.', 'miss') : ''; }).join('');
    const G = D.GRAND[w.grand], more = (S.facts.includes('hint:fate') ? fact(Art.icon('wedge', G.fate), 'Under the timer, night 4', D.WEDGE[G.fate].short) : '') + (S.facts.includes('tip:grudge') ? fact(Art.icon('letter'), 'A thief’s tip', D.GRUDGE[G.grudge].short) : '');
    const seal = S.sealed ? `<p class="sealed">${Art.icon('envelope')}<span>There’s a sealed envelope at the back of the notebook, dated night ${S.sealed.night}. You’ll open it when it’s all over.</span></p>`
      : S.night < 3 || C.last ? '' : `<h3>Got a hunch?</h3><p>Write down a name, seal it in an envelope, and open it when it’s all over. You only get one.</p><div class="hunch">${b.left.map(s => `<button data-a="seal" data-v="${s}">${nm(s)}</button>`).join('')}</div>`;
    return `<div class="mag"><p>Somebody in this house slips a letter into a coat pocket, wires a timer to the fuse box and lets another guest take the blame. They sign with a magpie’s feather.</p><ul class="facts">${got}${more}</ul><h3>Who could it be?</h3><ul class="board">${Object.keys(D.SUSPECTS).sort((x, y) => !!b.out[x] - !!b.out[y]).map(s => { const o = b.out[s]; return `<li class="${o ? 'no' : ''}"><span class="ph">${Art.por(s)}</span><span><b>${nm(s)}</b><small>${o ? says[o.why](o, s) : S.met.includes(s) ? `${D.SUSPECTS[s].role}. ${cap(w.who[s].height)}, ${w.who[s].hair} hair, ${w.who[s].hand}-handed, ${w.who[s].scent}` : `${D.SUSPECTS[s].role}. You haven’t looked them over yet.`}</small></span></li>`; }).join('')}</ul>${seal}</div>`;
  }
  function seal(s) { if (S.sealed || S.night < 3 || C.last) return; S.sealed = { who: s, night: S.night }; Sound.play('paper'); save(); notebook(); toast('Sealed. No peeking.'); }
  function notebook(slip) {
    const last = id => ({ gossip: 2, tool: 1 }[clue(id).type] || 0) - (slip && (id === slip.a || id === slip.b) ? 9 : 0);
    const ids = S.known.slice().reverse().sort((a, b) => last(a) - last(b)), items = ids.filter(i => kindOf(clue(i)) === 'items'), show = ids.filter(i => kindOf(clue(i)) !== 'items' && (filter === 'all' || kindOf(clue(i)) === filter));
    const pinned = {}; Object.values(S.pins).forEach(p => { pinned[p.a] = pinned[p.b] = 1; });
    const card = id => { const k = clue(id), d = describe(k); return `<button class="card k-${kindOf(k)} ${pinA === id ? 'on' : ''} ${slip && (slip.a === id || slip.b === id) ? 'tied' : ''}" data-a="card" data-v="${id}" data-id="${id}" title="${d.text.replace(/<[^>]+>/g, '').replace(/"/g, '&quot;')}">${pinned[id] ? '<i class="pin"></i>' : ''}<span class="ci">${icon(k)}</span><b>${d.title}</b><small>${d.short}</small></button>`; };
    const A = pinA && describe(clue(pinA));
    const keep = document.querySelector('.cork'), y = keep ? keep.scrollTop : 0, ly = document.querySelector('.ledger') ? document.querySelector('.ledger').scrollTop : 0;
    openSheet('book', `<div class="spread">${shut}<section class="left"><div class="tabs">${Object.entries(TABS).map(([k, v]) => `<button class="${filter === k ? 'on' : ''}" data-a="tab" data-v="${k}">${v}</button>`).join('')}<button class="think" data-a="think">Think it over ${mins('think')}</button></div>
      <div class="cork"><svg class="string" aria-hidden="true"></svg>${items.length ? `<div class="pocket"><b>In your pocket:</b> ${items.map(i => `<button data-a="item" data-v="${i}">${icon(clue(i))}${describe(clue(i)).title}</button>`).join('')}</div>` : ''}${filter === 'magpie' ? magpiePage() : `<div class="cards">${show.map(card).join('') || '<p class="empty">Nothing here yet. Go and be nosy.</p>'}</div>`}</div>
      <div class="slip ${slip ? 'res' : ''}">${slip ? `<h3>${slip.title}</h3><p>${slip.text}</p>` : A ? `<h3>${A.title}</h3><p>${A.text}</p><p class="tip">Now pick the clue that goes with it.</p>` : '<p class="tip">Pick two clues to pin them together. A story and a room, a mark and a person, a worry and a feather…</p>'}</div></section>${ledger()}</div>`, 'dim');
    document.querySelector('.cork').scrollTop = slip && slip.a ? 0 : y; document.querySelector('.ledger').scrollTop = ly;
    if (slip) string(slip.a, slip.b);
  }
  function string(a, b) {
    const s = document.querySelector('.string'), box = document.querySelector('.cork'), q = i => box.querySelector(`[data-id="${i}"]`), A = q(a), B = q(b); if (!A || !B) return;
    s.style.height = box.scrollHeight + 'px'; const o = box.getBoundingClientRect(), pt = el => { const r = el.getBoundingClientRect(); return [r.left - o.left + r.width / 2, r.top - o.top + box.scrollTop + 12]; }, [x, y] = pt(A), [u, v] = pt(B), sag = 24 + Math.abs(x - u) * .08;
    s.innerHTML = `<path d="M${x} ${y}Q${(x + u) / 2} ${(y + v) / 2 + sag} ${u} ${v}" fill="none" stroke="#1a1322" stroke-width="6" opacity=".35" transform="translate(0 4)"/><path d="M${x} ${y}Q${(x + u) / 2} ${(y + v) / 2 + sag} ${u} ${v}" fill="none" stroke="#c8283a" stroke-width="4"/><circle cx="${x}" cy="${y}" r="7" fill="#c8283a" stroke="#1a1322" stroke-width="2"/><circle cx="${u}" cy="${v}" r="7" fill="#c8283a" stroke="#1a1322" stroke-width="2"/>`;
  }
  function apply(r) {
    S.pins[r.id] = { a: r.a, b: r.b }; for (const who of [].concat(r.lie || [])) { S.lies[who] = 1; if (S.marks[`who.${who}`] !== 'x') mark('who', who, '?'); }
    r.cross.forEach(([c, i]) => mark(c, i, 'x'));
    if (r.strike) { const n = Object.values(S.pins).filter(p => { const q = Case.relate(C, p.a, p.b); return q && q.strike === r.strike; }).length; if (n >= 2) { mark('who', r.strike, 'x'); r = { ...r, text: r.text + ` That’s two for ${nm(r.strike)}. It wasn’t ${him(r.strike)}.` }; } }
    Sound.play('pin'); save(); return r;
  }
  function card(id) {
    if (pinA === id) { pinA = null; return notebook(); }
    if (!pinA) { pinA = id; Sound.play('paper'); return notebook(); }
    const r = Case.relate(C, pinA, id), a = pinA; pinA = null;
    if (!r) { Sound.play('nope'); return notebook({ a: null, b: null, title: 'Nothing there', text: `You can’t see how “${describe(clue(a)).title}” and “${describe(clue(id)).title}” fit together. Not yet, anyway.` }); }
    notebook(apply(r));
  }
  function think() {
    const h = Case.hint(C, new Set(S.known), S.pins, S.marks); spend('think');
    if (h) { filter = 'all'; pinA = null; return notebook(apply(h)); }
    const f = Case.infer(C, new Set(S.known), S.searched).left, need = [f.who.length > 1 && 'the thief', f.how.length > 1 && 'the tool', f.where.length > 1 && 'the hiding place', f.why.length > 1 && 'the reason'].filter(Boolean);
    const unseen = C.cast.filter(s => !has(`alibi:${s}`) || !has(`watch:${s}`) || (reasons() && !C.last && !has(`worry:${s}`))), rooms = Object.keys(D.ROOMS).filter(r => left(r));
    notebook({ title: 'Tess chews her pencil', text: need.length ? `You’ve squeezed these clues dry. You still need to pin down ${list(need, 'and')}. ${unseen.length ? `Have you questioned ${list(unseen.slice(0, 2).map(nm), 'and')} properly?` : rooms.length ? `There’s more to find in ${list(rooms.slice(0, 2).map(r => 'the ' + D.ROOMS[r].name.toLowerCase()), 'and')}.` : 'Try a search.'}` : 'You have everything you need. It’s time to accuse somebody.' });
  }
  function cycle(v) { const o = ['', 'x', '?', 'ok'], m = S.marks[v] || ''; S.marks[v] = o[(o.indexOf(m) + 1) % 4]; Sound.play('click'); save(); const y = document.querySelector('.ledger').scrollTop; notebook(); document.querySelector('.ledger').scrollTop = y; }

  /* ---------- puzzles ---------- */
  function puzzle(kind) {
    const [h, t] = Puzzles.TITLES[kind], k = clue(C.puzzles[kind]);
    openSheet('puzzle', `<div class="paper puz p-${kind}">${shut}<h2>${h}</h2><p>${t}</p><div id="puz"></div><div class="row">${gear('picks') && !S.spent.picks ? '<button class="btn" data-a="pick">Use the lock picks</button>' : ''}<button class="link" data-a="force" data-v="${kind}">Give up and force it ${mins('force')}</button></div></div>`, 'dim');
    puzzle.kind = kind;
    Puzzles.open[kind]($('puz'), C, has, () => solved(kind), ({ size: D.SIZE, metal: D.METAL, tone: D.TONE, grudge: D.GRUDGE }[k.type]?.[k.value] || { lines: ['', ''] }).lines);
  }
  function solved(kind) { if (S.solved[kind]) return; S.solved[kind] = 1; S.done[`${Case.roomOf(kind)}.${kind}`] = 1; spend('look'); closeSheet(); Sound.play('unlock'); const id = C.puzzles[kind]; learn(id); save(); spots(); scene(S.room); showClue(clue(id), true); }

  /* ---------- accusing ---------- */
  function accuse() {
    const opt = (col, id, pic, name) => { const m = S.marks[`${col}.${id}`]; return `<button class="opt ${pick[col] === id ? 'on' : ''} ${m === 'x' ? 'no' : ''}" data-a="choose" data-v="${col}.${id}" aria-pressed="${pick[col] === id}">${pic}<b>${name}</b></button>`; };
    const y = $('sheet').scrollTop, Y = reasons(), ready = pick.who && pick.how && pick.where && (!Y || pick.why);
    openSheet('accuse', `<div class="paper wide acc">${S.late ? '' : shut}<h2>Everybody into the music room</h2><p>${ready ? `“It was <b>${nm(pick.who)}</b>, using <b>${D.TOOLS[pick.how].a}</b>, and ${T()} is in <b>${D.HIDES[pick.where].a}</b>.${Y ? ` ${cap(D.SUSPECTS[pick.who].they)} did it <b>${why(pick.why, pick.who)}</b>.` : ''}”` : `Name the ${C.last ? 'Magpie' : 'thief'}, the tool${Y ? ', the hiding place and the reason' : ' and the hiding place'}. The ones you’ve crossed off are faded.`}</p>
      <h3>Who?</h3><div class="opts suspects">${C.cast.map(s => opt('who', s, Art.por(s), nm(s))).join('')}</div><h3>With what?</h3><div class="opts">${Object.entries(D.TOOLS).map(([t, v]) => opt('how', t, Art.icon(t), v.name)).join('')}</div><h3>Hidden where?</h3><div class="opts">${Object.entries(D.HIDES).map(([t, v]) => opt('where', t, Art.icon(t), v.name)).join('')}</div>${Y ? `<h3>Why?</h3><div class="opts">${Object.entries(Y).map(([t, v]) => opt('why', t, Art.icon('why', t), v.name)).join('')}</div>` : ''}
      ${S.wrong.length ? `<div class="tries"><b>Already tried:</b> ${S.wrong.map(w => `${nm(w.who)}, ${D.TOOLS[w.how].name.toLowerCase()}, ${D.HIDES[w.where].name.toLowerCase()}${w.why ? `, ${Y[w.why].name.toLowerCase()}` : ''} (${w.n} right)`).join(' · ')}</div>` : ''}
      <button class="btn main" data-a="point" ${ready ? '' : 'disabled'}>Make the accusation</button>${timed() ? `<p class="tip">${S.candles === 1 ? 'This is your last candle. Get this wrong and the run is over.' : `A wrong accusation costs a candle${S.late ? '' : ` and ${COST.wrong} minutes`}. You have ${S.candles}.`}</p>` : ''}</div>`, 'dim'); $('sheet').scrollTop = y;
  }
  function point() {
    const Y = reasons(), of = Y ? 4 : 3, n = (pick.who === C.culprit) + (pick.how === C.tool) + (pick.where === C.hide) + (Y && pick.why === C.why ? 1 : 0);
    if (n === of) return win();
    S.wrong.push({ ...pick, n }); if (timed()) S.candles--; Sound.play('lose');
    const body = n === 0 ? 'None of it is right.' : `${['', 'One', 'Two', 'Three'][n]} of your ${of === 4 ? 'four' : 'three'} answers ${n === 1 ? 'is' : 'are'} right, but you can’t tell which.`;
    if (timed() && S.candles <= 0) { S.phase = 'over'; log(false); save(); return finale(body); }
    if (timed() && !S.late) spend('wrong'); save(); hud();
    openSheet('wrong', `<div class="paper small"><h2>The room goes quiet</h2><p>${nm(pick.who)} looks at you for a long moment. “Prove it.” You can’t.</p><p class="big">${body}</p>${timed() ? `<div class="snuff">${Art.icon('candle')}<span>A candle goes out. ${S.candles} left.</span></div>` : ''}<button class="btn main" data-a="${S.late ? 'accuse' : 'close'}">${S.late ? 'Think again' : 'Back to work'}</button></div>`, 'dim');
  }
  function lateSheet() { if (S.phase !== 'play') return; hush(); Sound.play('thunder'); openSheet('late', `<div class="paper small"><h2>The ferry’s whistle blows</h2><p>It’s ${clock(budget())}. The guests are putting on their coats, and one of them is about to get away with ${T()}.</p><p>No more searching. You’ll have to accuse someone with what you’ve got.</p><button class="btn main" data-a="accuse">Stop them at the door</button><button class="btn" data-a="lastlook">Check the notebook first</button></div>`, 'dim'); }

  function log(ok) { book.log.unshift({ seed: S.seed, night: S.night, treasure: C.treasure, who: C.culprit, how: C.tool, where: C.hide, why: C.why, ok, mode: S.mode, day: new Date().toLocaleDateString() }); book.log.length = Math.min(book.log.length, 40); if (ok) { book.solved++; book.caught[C.culprit] = (book.caught[C.culprit] || 0) + 1; } store.set(BOOK, book); }
  /* How it was done, step by step, with the clues that proved each step. */
  const steps = () => `<ol class="steps">${Case.timeline(C).map(e => { const p = e.proof.filter(has); return `<li><b>${e.at}</b><div><p>${e.text}</p>${e.proof.length ? `<div class="proof ${p.length ? '' : 'none'}">${p.length ? p.map(id => `<span title="${describe(clue(id)).title}">${icon(clue(id))}</span>`).join('') : 'You never found proof of this.'}</div>` : ''}</div></li>`; }).join('')}</ol>`;
  function motive(lost) {
    const V = D.SUSPECTS[C.culprit], worry = C.traits[C.culprit].worry;
    if (C.last) return `<p>${about(D.GRAND[C.why].story, C.culprit)}</p>`;
    const letter = S.night !== 1 ? '' : lost ? 'There had been a letter in a coat pocket, with a feather drawn on it, black and white. ' : `“There was a letter,” says ${V.name}. “In my coat pocket. It had a feather drawn on it, black and white.” `;
    return `<p>${letter}${lost ? '' : `“${V.own[worry]}” `}It was all about ${V.thing[worry]}. ${D.WHYS[C.why].did}</p>`;
  }
  /* What the case leaves behind: the treasure, a word from Lady Gullwick, and anybody who pointed the right way. */
  const loot = () => { const H = D.HIDES[C.hide], t = D.TREASURES[C.treasure]; return `<p>${cap(t.name)} is just where you said, in ${H.a}. ${t.found}</p>`; };
  const pointers = () => C.cast.filter(s => has(`heard:${s}`) && Case.toldOn(C, s) && s !== C.culprit);
  const told = () => { const p = C.last ? [] : pointers(); return p.length ? `<p>${list(p.map(nm), 'and')} dropped a hint about ${nm(C.culprit)}, and it was right. ${Case.magpieBoard(C, S.facts.filter(f => f !== `pointed:${p[0]}:${S.night}`), S.met).out[p[0]] ? (p[0] === C.liar ? `One fib and one true word, and the true word was the one that mattered.` : `One more reason to trust ${him(p[0])}.`) : `The Magpie would never give away a thief who could talk, so you cross ${nm(p[0])} off the Magpie’s page.`}</p>` : ''; };
  const opened = () => !C.last || !S.sealed ? '' : S.sealed.who === C.culprit ? `<p class="sealed">${Art.icon('envelope')}<span>You open the envelope you sealed on night ${S.sealed.night}. It says “${nm(S.sealed.who)}”. You ${S.phase === 'over' ? 'were right, and it’s no comfort at all' : 'knew all along'}.</span></p>` : `<p class="sealed">${Art.icon('envelope')}<span>You open the envelope you sealed on night ${S.sealed.night}. It says “${nm(S.sealed.who)}”. You put it on the fire, and nobody needs to know.</span></p>`;
  const him = s => D.SUSPECTS[s].they === 'he' ? 'him' : 'her';
  const fibber = () => C.liar ? `<p>And ${nm(C.liar)}, who lied to you as well? ${cap(D.ROOMS[C.truth].in)}, all along, with ${D.SUSPECTS[C.liar].item}.</p>` : '';
  function win() {
    S.solvedCount++; log(true); S.phase = C.last ? 'choice' : 'gadget'; if (C.last) { book.wins++; book.magpies[C.culprit] = (book.magpies[C.culprit] || 0) + 1; store.set(BOOK, book); } else for (const s of pointers()) S.facts.push(`pointed:${s}:${S.night}`); save(); hush(); quiet(); Sound.play('win');
    openSheet('win', `<div class="paper wide reveal"><div class="caught">${Art.fig(C.culprit)}<span class="loot">${Art.icon(C.treasure)}</span></div><div><p class="kick">Case solved${timed() && !S.late ? ` at ${clock(S.used)}` : ''}</p><h2>${C.last ? `${nm(C.culprit)} is the Magpie!` : `It was ${nm(C.culprit)}!`}</h2><p class="line">“${C.last ? D.SUSPECTS[C.culprit].mask : D.SUSPECTS[C.culprit].confess}”</p>${motive()}${loot()}${fibber()}${told()}${opened()}${C.last ? '' : `<p>${D.LADY[S.night - 1]}</p>`}<button class="btn main" data-a="after">${C.last ? 'Decide what happens next' : 'Go on'}</button><h3 class="how">How it was done</h3>${steps()}</div></div>`, 'dim');
  }
  /* The last word is the player's. */
  function choice() {
    openSheet('choice', `<div class="paper wide reveal"><div class="caught">${Art.fig(C.culprit)}</div><div><p class="kick">The last ferry is waiting</p><h2>What happens to ${nm(C.culprit)}?</h2><p>Lady Gullwick looks at you. So does the constable. “You found the truth, Miss Arkwright. What should we do with it?”</p><div class="stack"><button class="btn main" data-a="fate" data-v="law">Hand ${him(C.culprit)} to the constable</button><button class="btn" data-a="fate" data-v="mercy">Speak up for ${him(C.culprit)}</button></div></div></div>`, 'dim');
  }
  function decide(v) { if (S.phase !== 'choice') return; S.ending = v; S.phase = 'won'; book.endings[`${C.why}.${v}`] = 1; store.set(BOOK, book); save(); finale(); }
  function gadgets() {
    const open = Object.keys(D.GADGETS).filter(g => (!gear(g) || D.GADGETS[g].once) && (D.GADGETS[g].unlock || 0) <= book.solved && (timed() || !['cocoa', 'shoes', 'candle', 'torch', 'charm'].includes(g)));
    const three = Case.rng(`${S.seed}/${S.night}/gear`).shuffle(open).slice(0, 3);
    const nextUp = Object.entries(D.GADGETS).filter(([, g]) => g.unlock > book.solved).sort((a, b) => a[1].unlock - b[1].unlock)[0];
    openSheet('gadgets', `<div class="paper wide center"><h2>Lady Gullwick is grateful</h2><p>${three.length ? `Take one thing with you for the rest of the week, or let ${nm(C.culprit)} talk.` : `You’ve already had everything useful in the house. But you could still let ${nm(C.culprit)} talk.`}</p><div class="gears">${three.map(g => `<button data-a="take" data-v="${g}">${Art.icon({ shoes: 'quiet' }[g] || g)}<b>${D.GADGETS[g].name}</b><span>${D.GADGETS[g].text}</span></button>`).join('')}</div><button class="btn deal" data-a="deal">${Art.icon('mag')}<span>Let ${nm(C.culprit)} talk<small>No gadget. Lady Gullwick goes easy on ${him(C.culprit)}, and ${D.SUSPECTS[C.culprit].they} tells you something useful.</small></span></button>${three.length ? '' : '<button class="btn" data-a="take" data-v="">No, off to bed</button>'}${nextUp ? `<p class="tip">Solve ${nextUp[1].unlock - book.solved} more case${nextUp[1].unlock - book.solved === 1 ? '' : 's'} to unlock a new gadget.</p>` : ''}</div>`, 'dim');
  }
  function take(g) { if (S.phase !== 'gadget') return; if (g === 'candle') S.candles++; if (g && !gear(g)) S.gadgets.push(g); Sound.play('unlock'); startNight(S.night + 1); }
  function deal() {
    if (S.phase !== 'gadget') return; const w = C.week, add = f => S.facts.includes(f) || S.facts.push(f);
    // If you never opened one of the fuse boxes, the thief can fill that gap. Otherwise it's whatever they know.
    const missed = S.night < 4 && w.timers.slice(0, S.night).find(a => !S.facts.includes(`mag:${a}`)), t = missed ? { sign: missed } : w.talk[S.night];
    if (t.not) add(`not:${t.not}`); else if (t.sign) { add(`mag:${t.sign}`); add(`sign:${t.sign}:${C.culprit}`); } else add(t.next ? `next:${S.night + 1}` : 'tip:grudge');
    S.pacts.push(C.culprit); S.phase = 'dealt'; save(); Sound.play('paper');
    const says = t.not && [1, 2, 3].some(k => k < S.night && w.talk[k].not) ? `I never saw who it was. But it wasn’t ${nm(t.not)}. My pocket was empty when the two of us sat down to cards. Neither of us left the table, and when I went for my coat, there was the letter.` : t.not ? `I never saw who it was. But it wasn’t ${nm(t.not)}. We were hanging up our coats together when I found the letter, and ${nm(t.not)} was as surprised as I was.` : t.sign ? D.SIGN[t.sign](w.who[w.magpie][t.sign], D.SUSPECTS[C.culprit].place === 'staff') : t.next ? `There’s another letter on the back of mine, half rubbed out. It isn’t for me. It’s for whoever’s next. ‘${(t.next === 'size' ? D.SIZE : D.METAL)[Case.make(S.seed, S.night + 1).clue['tip:next'].value].next}’` : `I wrote back once, and asked what they had against Lady Gullwick. The answer was in my pocket the next time I looked. ‘${D.GRUDGE[t.grudge].said}’`;
    openSheet('deal', `<div class="paper wide reveal"><div class="caught">${Art.fig(C.culprit)}</div><div><p class="kick">In the study, with the door shut</p><h2>${nm(C.culprit)} talks</h2><p class="line">“${says}”</p><p>${t.next ? 'You copy it into the notebook, ready for tomorrow.' : 'You write it down on the Magpie’s page.'} The constable puts his handcuffs away.</p><button class="btn main" data-a="next">On to night ${S.night + 1}</button></div></div>`, 'dim');
  }
  function finale(body) {
    const won = S.phase === 'won'; hush();
    const rank = ['Hopeful beginner', 'Promising snoop', 'Sharp-eyed sleuth', 'Village detective', 'Scourge of the guilty', S.sealed && S.sealed.who === C.culprit ? 'Detective of the first rank, who knew all along' : 'Detective of the first rank'][S.solvedCount];
    const G = won && D.GRAND[C.why], n = Object.keys(book.endings).length, let_go = S.pacts;
    const rest = C.week.thieves.filter(s => !let_go.includes(s)), after = `<p>As for the four who were pushed into it${let_go.length ? ':' : ', they each pay a fine and go home the long way round.'}</p>${let_go.length ? `<ul class="after">${let_go.map(s => `<li><span class="ph">${Art.por(s)}</span><span><b>${nm(s)}</b> ${D.SUSPECTS[s].after[C.week.who[s].worry]}</span></li>`).join('')}</ul>${rest.length ? `<p>${list(rest.map(nm), 'and')} ${rest.length === 1 ? 'pays a fine and goes' : 'each pay a fine and go'} home the long way round.</p>` : ''}` : ''}`;
    openSheet('end', `<div class="paper wide reveal"><div class="caught">${won ? Art.fig('tess') : Art.fig(C.culprit)}<span class="loot">${Art.icon(won ? 'biscuit' : C.treasure)}</span></div><div><p class="kick">${won ? 'The end of the week' : `The run ends on night ${S.night}`}</p><h2>${won ? 'The Magpie is caught' : C.last ? 'The Magpie slips away' : `${nm(C.culprit)} slips away`}</h2>${won ? `<p>${about(G[S.ending], C.culprit)}</p>${after}<p class="tip">Endings seen: ${n} of 8.</p>` : `<p>${body || 'The last candle is out.'} The ferry pulls away into the dark. A week later a letter arrives with no name on it, only a black and white feather, and it explains everything.${C.last ? ` It was ${nm(C.culprit)} all along.` : ''}</p>${motive(true)}${opened()}${steps()}`}<p class="big">${rank}</p><p>${S.solvedCount} case${S.solvedCount === 1 ? '' : 's'} solved. Case number <b class="seed">${S.seed}</b>.</p><div class="row"><button class="btn main" data-a="new" data-v="${S.mode}">New run</button><button class="btn" data-a="endtitle">Back to the title</button></div></div></div>`, 'dim');
  }
  function casebook() {
    const total = Object.keys(D.SUSPECTS).length, got = Object.keys(book.caught).length;
    openSheet('cases', `<div class="paper wide">${shut}<h2>Tess’s casebook</h2><p>${book.solved} case${book.solved === 1 ? '' : 's'} solved in ${book.runs} run${book.runs === 1 ? '' : 's'}, with ${book.wins} full week${book.wins === 1 ? '' : 's'}. Thieves caught: ${got} of ${total}. Endings seen: ${Object.keys(book.endings).length} of 8.</p><div class="lineup rogues">${Object.keys(D.SUSPECTS).map(s => `<figure class="${book.caught[s] ? '' : 'not'}"><span class="ph">${Art.por(s)}</span><figcaption>${nm(s)}<small>${book.caught[s] ? `caught ${book.caught[s]}×${book.magpies[s] ? ', and was the Magpie' : ''}` : 'not caught yet'}</small></figcaption></figure>`).join('')}</div><ul class="log">${book.log.slice(0, 12).map(g => `<li class="${g.ok ? '' : 'lost'}"><b>${cap(D.TREASURES[g.treasure].name)}</b><span>${g.ok ? '' : 'Got away: '}${nm(g.who)}, ${D.TOOLS[g.how].a}, ${D.HIDES[g.where].a}</span><small>${g.seed}, night ${g.night}</small></li>`).join('') || '<li>No cases yet. The pages are very clean.</li>'}</ul></div>`);
  }

  /* ---------- lamps and weather ---------- */
  let last = 0; Lights.thunder = () => setTimeout(() => Sound.play('thunder'), 900);
  function frame(t) { requestAnimationFrame(frame); if (t - last < 30 || document.hidden) return; last = t; Lights.tick(t); }

  /* ---------- clicks and keys ---------- */
  const busy = () => S && (S.phase !== 'play' || S.late);
  const act = {
    look: v => busy() || look(v), poke: v => busy() || poke(v), search: v => busy() || search(v), talk: v => { if (busy()) return; Sound.play('paper'); openTalk(v); }, ask: v => busy() || ask(v), guide: () => busy() || guide(), hush,
    map: () => busy() || (hush(), Sound.play('paper'), map()), go: v => busy() || go(v), biscuit: () => busy() || biscuit(),
    book: () => { hush(); pinA = null; Sound.play('paper'); notebook(); }, tab: v => { filter = v; notebook(); }, card, think: () => S.late ? toast('No time left to think!') : think(), mark: cycle, item: v => { const d = describe(clue(v)); notebook({ title: d.title, text: d.text }); },
    accuse: () => { hush(); Sound.play('paper'); accuse(); }, choose: v => { const [c, i] = v.split('.'); pick[c] = i; Sound.play('click'); accuse(); }, point, lastlook: () => { hush(); notebook(); },
    pick: () => { S.spent.picks = 1; solved(puzzle.kind); }, force: v => { spend('force'); solved(v); },
    close: () => { if (S && S.late && S.phase === 'play') return accuse(); if (document.body.classList.contains('playing')) { if (S.phase === 'intro') return intro(); closeSheet(); } else title(); },
    begin, take, seal, after: () => S.phase === 'choice' ? choice() : gadgets(), fate: decide, deal, next: () => S.phase === 'dealt' && startNight(S.night + 1), endtitle: () => { store.del(SAVE); S = null; title(); },
    new: v => { Sound.start(); newRun(v); }, resume, title: () => { save(); title(); }, how, casebook, seed: () => seedSheet(), prefs: prefSheet, menu: () => { hush(); prefSheet(); },
    toggle: v => { prefs[v] = !prefs[v]; Sound.set(v, prefs[v]); store.set(PREFS, prefs); prefSheet(); }, full: () => { (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()).catch(() => toast('Full screen isn’t available here.')); },
    spots: () => { prefs.spots = !prefs.spots; store.set(PREFS, prefs); spots(); hud(); },
  };
  document.addEventListener('click', ev => { Sound.start(); const b = ev.target.closest('[data-a]'); if (b && !b.disabled) return act[b.dataset.a](b.dataset.v); if (ev.target.id === 'sheet' && ['map', 'book', 'puzzle', 'accuse', 'prefs', 'how'].includes(sheet) && !S?.late) act.close(); });
  document.addEventListener('submit', ev => { ev.preventDefault(); if (ev.target.id !== 'seedform') return; const v = $('seedbox').value.toUpperCase().replace(/[^A-Z0-9]/g, ''); if (v.length < 3) return seedSheet('A case number has at least three letters or numbers.'); newRun(ev.submitter?.dataset.m || 'timed', v); });
  document.addEventListener('keydown', ev => {
    if (ev.target.tagName === 'INPUT' || ev.metaKey || ev.ctrlKey || ev.altKey) return; const k = ev.key.toLowerCase();
    if (k === 'escape') { if (sheet && !['title', 'intro', 'gadgets', 'win', 'end', 'wrong', 'late', 'choice', 'deal'].includes(sheet)) act.close(); else if (!sheet) hush(); return; }
    if (!S || !document.body.classList.contains('playing') || S.phase !== 'play') return;
    if (sheet && !{ n: 'book', h: 'map' }[k]) return; if (sheet && sheet !== { n: 'book', h: 'map' }[k]) return;
    if (k === 'n') sheet ? act.close() : act.book(); if (k === 'h') sheet ? act.close() : act.map(); if (k === 's' && !sheet) act.spots();
  });
  $('stage').addEventListener('pointermove', ev => { const b = $('stage').getBoundingClientRect(), t = $('torch'); if (t.hidden) return; t.style.setProperty('--x', (ev.clientX - b.left) / b.width * 100 + '%'); t.style.setProperty('--y', (ev.clientY - b.top) / b.height * 100 + '%'); });
  $('spots').addEventListener('focusin', ev => { const t = $('torch'), s = ev.target.style; if (!t.hidden && s.left) { t.style.setProperty('--x', parseFloat(s.left) + parseFloat(s.width) / 2 + '%'); t.style.setProperty('--y', parseFloat(s.top) + parseFloat(s.height) / 2 + '%'); } });

  window.Game = { get S() { return S; }, get C() { return C; } };
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ playing: document.body.classList.contains('playing') }));
  title(); if (hot && hot.ready) hot.ready(d => { if (d && d.playing && store.get(SAVE, null)) resume(); });
  requestAnimationFrame(frame); setTimeout(Art.preload, 600);
})();

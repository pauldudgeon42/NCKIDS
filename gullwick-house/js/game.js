/* The game itself: what's on screen, what you've found, the clock, the notebook and the accusation. */
(function () {
  const $ = id => document.getElementById(id);
  const SAVE = 'gullwick.run', BOOK = 'gullwick.casebook', PREFS = 'gullwick.prefs';
  const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (err) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (err) { /* private window: play on without saving */ } }, del(k) { try { localStorage.removeItem(k); } catch (err) { /* same */ } } };
  const prefs = Object.assign({ sound: true, music: true, spots: matchMedia('(hover: none)').matches }, store.get(PREFS, {}));
  Object.assign(Sound.on, { sound: prefs.sound, music: prefs.music });
  const book = Object.assign({ runs: 0, wins: 0, solved: 0, caught: {}, log: [] }, store.get(BOOK, {}));
  const { COST, NIGHTS, START, list, cap } = Case;
  let S = null, C = null, sheet = null, talk = null, pinA = null, filter = 'all', pick = {};
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const has = id => S.known.includes(id), gear = g => S.gadgets.includes(g), clue = id => C.clue[id];
  const nm = s => D.SUSPECTS[s].name, T = () => D.TREASURES[C.treasure].name;
  const clock = m => { const t = START + m, h = Math.floor(t / 60) % 24, mm = String(t % 60).padStart(2, '0'); return `${(h + 11) % 12 + 1}:${mm} ${h < 12 ? 'am' : 'pm'}`; };
  const budget = () => C.minutes + (gear('cocoa') ? 30 : 0);
  const timed = () => S.mode === 'timed';
  const cost = k => k === 'move' && gear('shoes') ? 2 : k === 'search' && gear('torch') ? 8 : k === 'ask' && gear('charm') ? 2 : COST[k];
  const mins = k => timed() ? `<small>${cost(k)} min</small>` : '';
  const homes = () => C.homes(C.twists.includes('restless') ? Math.floor(S.used / 30) : 0);
  const fill = (t, o = {}) => t.replace(/\{in\}/g, D.ROOMS[o.room]?.in).replace(/\{true\}/g, D.ROOMS[C.truth]?.in).replace(/\{other\}|\{x\}/g, o.other ? nm(o.other) : '').replace(/\{t\}/g, (m, i, s) => i === 0 || /[.!?…“] ?$/.test(s.slice(0, i).slice(-2)) ? cap(T()) : T()).replace(/\{near\}/g, o.near || '');
  const save = () => { if (S) store.set(SAVE, S); };

  /* ---------- what each clue says ---------- */
  function describe(k) {
    const V = k.who && D.SUSPECTS[k.who];
    switch (k.type) {
      case 'trait': { const t = D.TRAITS[k.trait]; return { title: t.title[k.value], text: fill(t.text(k.value), k), short: t.list(k.value) }; }
      case 'touch': return D.TOUCH[k.value];
      case 'level': return D.LEVELS[k.value];
      case 'mark': return D.MARKS[k.value];
      case 'size': return D.SIZE[k.value];
      case 'metal': return D.METAL[k.value];
      case 'state': return { title: `${D.ROOMS[k.room].name} at nine`, text: D.STATES[k.room][k.value], short: { empty: 'Nobody was here at nine', occupied: 'Somebody was here at nine', unclear: 'No way to tell who was here' }[k.value] };
      case 'tool': return { title: D.TOOLS[k.tool].name, text: D.TOOLS[k.tool][k.value], short: k.value === 'there' ? 'Hasn’t been moved tonight' : 'Missing from its place' };
      case 'secret': return { title: 'An odd thing to find', text: `Hidden ${k.near}: ${V.item}. It has nothing to do with the theft, but somebody will be blushing.`, short: `${V.name} was here at nine` };
      case 'item': return k.item === 'key' ? { title: 'A spare door key', text: `A brass key, found ${k.near}. The tag says “${D.ROOMS[k.opens].name}”.`, short: `Opens the ${D.ROOMS[k.opens].name.toLowerCase()}` }
        : k.item === 'code' ? { title: 'A reminder', text: `A note, found ${k.near}: “Drawer, in case I forget. ${k.rooms.map((q, i) => ['First', 'then', 'then'][i] + ' the number of ' + D.COUNTS[q].what).join(', ')}.”`, short: 'Three numbers for a locked drawer' }
        : { title: 'A page of music', text: `Six notes on a torn page, found ${k.near}. “For the piano. Play it right and she opens up.”`, short: 'A tune for the piano' };
      case 'alibi': return { title: `${V.name}’s story`, text: `“${fill(k.with ? V.pair : V.alone, { room: k.room, other: k.with })}”`, short: `Says: ${D.ROOMS[k.room].in}${k.with ? `, with ${nm(k.with)}` : ', alone'}` };
      case 'noise': return { title: `What ${V.name} heard`, text: `“${V[k.value]}”`, short: k.value === 'loud' ? 'The theft was noisy' : 'The theft was silent' };
      case 'way': return { title: `What ${V.name} noticed`, text: `“${V[k.value]}”`, short: { up: 'The thief went upstairs', ground: 'The thief stayed on the ground floor', out: 'The thief went outside' }[k.value] };
      case 'gossip': return { title: `${V.name}’s gossip`, text: `“${fill(V.gossip, { other: k.about })}”`, short: `Points at ${nm(k.about)}` };
      case 'watch': return { title: `${V.name}, looked over`, text: `${V.name} is ${k.height}, with ${k.hair} hair. Reaches for things with the ${k.hand} hand, is wearing ${D.TRAITS.shoes.say[k.shoes]} and smells of ${k.scent}.`, short: `${cap(k.hand)}-handed, ${D.TRAITS.shoes.say[k.shoes]}, ${k.scent}` };
      case 'motive': return { title: `${V.name}’s reason`, text: `“${fill(V.motive)}”`, short: 'Had a reason to want it' };
      case 'confession': return { title: `${V.name}’s secret`, text: `“${fill(V.secret)}”`, short: `Really was ${D.ROOMS[k.truth].in}` };
      case 'caught': return { title: `${V.name} won’t explain`, text: `“${V.caught}”`, short: 'Lied, and won’t say why' };
    }
  }
  const icon = k => k.type === 'state' ? Art.icon('state', k.value) : Art.clueIcon(k);
  const kindOf = k => ['alibi', 'noise', 'way', 'gossip', 'confession', 'caught', 'motive'].includes(k.type) ? 'said' : k.type === 'watch' ? 'people' : k.type === 'tool' ? 'tools' : k.type === 'item' ? 'items' : 'found';

  /* ---------- saving and starting ---------- */
  function newRun(mode, seed) {
    S = { v: 1, seed: seed || Case.newSeed(), mode, night: 1, candles: 3, gadgets: [], solvedCount: 0 };
    book.runs++; store.set(BOOK, book); startNight(1);
  }
  function startNight(n) {
    Object.assign(S, { night: n, used: 0, room: 'gallery', known: [], done: {}, solved: {}, searched: {}, pins: {}, lies: {}, marks: {}, wrong: [], late: false, spent: {}, phase: 'intro' });
    C = Case.make(S.seed, n); pick = {}; pinA = null; save(); render(); intro();
  }
  function resume() { S = store.get(SAVE, null); if (!S) return title(); C = Case.make(S.seed, S.night); pick = {}; render(); if (S.phase === 'intro') intro(); else if (S.phase === 'gadget') gadgets(); else if (S.phase === 'over' || S.phase === 'won') finale(); else if (S.late) lateSheet(); else { closeSheet(); say(null, `Back to it. ${cap(T())} is still missing.`); } }

  function spend(k) {
    if (S.used === undefined) return; const before = Math.floor(S.used / 30); S.used += cost(k);
    if (C.twists.includes('restless') && Math.floor(S.used / 30) !== before) { toast('You hear doors. The guests are on the move.'); guest(); }
    hud(); if (timed() && !S.late && S.used >= budget()) { S.late = true; save(); setTimeout(lateSheet, 1500); }
  }
  function learn(id) { if (has(id)) return false; S.known.push(id); const k = clue(id); if (k.type === 'tool' && k.value === 'there') mark('how', k.tool, 'x'); hud(true); return true; }
  function mark(col, id, m) { S.marks[`${col}.${id}`] = m; }

  /* ---------- the scene ---------- */
  const variant = r => ({ n: C.counts[r] || 0, gone: Object.values(D.SPOTS[r]).some(s => s.tool && C.missing.includes(s.tool)), mark: r === 'gallery' ? C.clue.mark.value : '' });
  let drawn = null;
  function scene(id) {
    const html = id === 'title' ? Scenes.img('title') : Scenes.img(id, variant(id)); if (drawn === html) return; drawn = html;
    const box = $('scene'), t = document.createElement('div'); t.className = 'layer'; t.innerHTML = html; const im = t.firstElementChild;
    const show = () => { if (drawn !== html) return; box.append(t); requestAnimationFrame(() => t.classList.add('in')); setTimeout(() => { while (box.firstElementChild !== t && box.children.length > 1) box.firstElementChild.remove(); }, 600); };
    im.decode ? im.decode().then(show, show) : show();
    $('lights').innerHTML = (Scenes.LIGHTS[id] || []).map(([x, y, r], i) => `<i style="left:${(x - r) / 16}%;top:${(y - r) / 9}%;width:${r / 8}%;height:${r / 4.5}%;animation-delay:${-i * 1.7}s"></i>`).join('');
    weather(id);
  }
  function render() {
    const play = S && S.phase !== undefined; document.body.classList.toggle('playing', !!play); $('hud').hidden = !play; if (!play) return;
    scene(S.room); guest(); spots(); hud(); $('torch').hidden = !C.twists.includes('blackout');
  }
  function guest() {
    const who = homes()[S.room], [x, y, h] = D.STAND[S.room], w = h * 320 / 806;
    $('guest').innerHTML = who ? `<button data-a="talk" data-v="${who}" style="left:${(x - w / 2) / 16}%;top:${(y - h) / 9}%;width:${w / 16}%;height:${h / 9}%" aria-label="Talk to ${nm(who)}">${Art.fig(who)}<span class="tag">${nm(who)}</span></button>` : '';
  }
  const spotClue = (r, id) => { const s = D.SPOTS[r][id]; return s.kind === 'state' ? `state:${r}` : s.kind === 'tool' ? `tool:${s.tool}` : s.kind === 'mark' || s.kind === 'level' ? s.kind : s.kind === 'slot' ? C.slotClue[`${r}.${id}`] : s.kind === 'puzzle' ? C.puzzles[s.puzzle] : null; };
  const left = r => Object.keys(D.SPOTS[r]).filter(id => { const k = spotClue(r, id); return k && !has(k); }).length;
  function spots() {
    $('spots').className = prefs.spots ? 'show' : '';
    $('spots').innerHTML = Object.entries(D.SPOTS[S.room]).map(([id, s]) => { const [x, y, w, h] = s.box; const seen = S.done[`${S.room}.${id}`] && !(s.kind === 'puzzle' && C.puzzles[s.puzzle] && !S.solved[s.puzzle]); return `<button class="${seen ? 'seen' : ''}" data-a="look" data-v="${id}" style="left:${x / 16}%;top:${y / 9}%;width:${w / 16}%;height:${h / 9}%" aria-label="${s.label}"><span class="tag">${s.label}</span><i></i></button>`; }).join('');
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
    save(); spots(); hud();
  }
  function hideSpot(id) {
    const h = D.HIDES[id];
    if (S.searched[id]) return say(Art.icon(id), `<h3>${h.name}</h3><p>${id === C.hide ? `${cap(T())} is in here! You leave it where it is, so the thief won’t know that you know.` : 'You’ve searched every inch. Nothing.'}</p>`);
    say(Art.icon(id), `<h3>${h.name}</h3><p>${h.look} ${cap(T())} could be inside, but it would take time to find out.</p>`, `<p><button class="btn" data-a="search" data-v="${id}">Search it properly ${mins('search')}</button></p>`);
  }
  function search(id) {
    if (S.searched[id]) return; S.searched[id] = 1; S.done[`${S.room}.${id}`] = 1; const h = D.HIDES[id];
    if (id === C.hide) { for (const x of Object.keys(D.HIDES)) mark('where', x, x === id ? 'ok' : 'x'); Sound.play('win'); say(Art.icon(C.treasure), `<h3>Found it!</h3><p>${cap(T())}, tucked inside ${h.a}. You put it back and say nothing. Now for the thief.</p>`); }
    else { mark('where', id, 'x'); Sound.play('dud'); say(Art.icon(id), `<h3>${h.name}</h3><p>You search every inch of it. Nothing but dust and disappointment. You cross it off.</p>`); }
    spend('search'); save(); spots();
  }

  /* ---------- talking ---------- */
  function openTalk(who, line) {
    const V = D.SUSPECTS[who]; closeSheet(); talk = who;
    const q = (id, label, k) => { const got = has(`${id}:${who}`); return `<button class="${got ? 'got' : ''}" data-a="ask" data-v="${id}">${label}${got ? '<small>asked</small>' : mins(k)}</button>`; };
    const b = $('say'); b.hidden = false;
    b.innerHTML = `<div class="pic big">${Art.por(who)}</div><div class="txt"><h3>${V.name} <span>${V.role}</span></h3><p class="line">${line || `“${V.hello}”`}</p><div class="asks">${q('alibi', 'Where were you at nine?', 'ask')}${q('heard', 'Did you notice anything?', 'ask')}${q('watch', 'Look them over', 'watch')}${q('motive', `What about ${T()}?`, 'watch')}${S.lies[who] ? q('confront', 'That wasn’t true, was it?', 'ask').replace('class="', 'class="hot ') : ''}${gear('handbook') && !S.spent.handbook && has(`alibi:${who}`) ? '<button data-a="guide">Check the Lie-Spotter’s Guide</button>' : ''}</div></div><button class="x" data-a="hush" aria-label="Close">×</button>`;
    b.className = 'in talk';
  }
  function ask(id) {
    const key = `${id}:${talk}`, who = talk, k = clue(key); if (!k) return;
    if (!has(key)) { spend(id === 'watch' || id === 'motive' ? 'watch' : 'ask'); learn(key); Sound.play('paper'); if (k.type === 'confession') { mark('who', who, 'x'); toast(`${nm(who)} is cleared`); } if (k.type === 'caught') mark('who', who, '?'); save(); }
    openTalk(who, describe(k).text);
  }
  function guide() {
    const who = talk; S.spent.handbook = 1; const lie = !!C.alibi[who].lie; Sound.play('paper');
    if (lie) S.lies[who] = 1; else mark('who', who, 'x'); save();
    openTalk(who, lie ? `The Guide is clear. Shifty eyes, twitching thumb: ${nm(who)} is lying about where they were.` : `The Guide is clear. Steady hands, steady voice: ${nm(who)} is telling the truth. You cross them off.`);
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
  const RULES = [['mark', 'prised', 'Search the rooms', 'Tap anything that looks interesting. Turn on “Show spots” if you’d rather not hunt.'], ['speech', '', 'Question the guests', 'Everyone tells the truth about what they saw and heard. The thief lies about where they were, and somebody else may lie too, to hide something silly.'], ['book', '', 'Pin clues together', 'In the notebook, pick two clues. If one proves or disproves the other, you’ll find out, and the names cross themselves off.'], ['accuse', '', 'Make your accusation', 'Name the thief, the tool and the hiding place. Get one wrong and you lose a candle, but you’ll hear how many you got right.']];
  const how = () => openSheet('how', `<div class="paper">${shut}<h2>How to play</h2><div class="rules">${RULES.map(([i, v, h, t]) => `<div>${Art.icon(i, v)}<div><h3>${h}</h3><p>${t}</p></div></div>`).join('')}</div><p>Looking, asking, walking and searching all use up minutes. The ferry takes the guests home at the end of the night, so choose what matters. After each solved case you pick a new gadget for the rest of the run.</p><p><b>Keys:</b> N notebook, H house, S show spots, Esc close.</p><button class="btn main" data-a="close">Got it</button></div>`);
  const seedSheet = err => openSheet('seed', `<div class="paper small">${shut}<h2>Enter a case number</h2><p>Every run has a case number. Type a friend’s to play exactly the same five nights.</p><form id="seedform"><input id="seedbox" maxlength="10" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Case number" placeholder="For example GULL42">${err ? `<p class="err">${err}</p>` : ''}<button class="btn main" data-m="timed">Play it</button><button class="btn" data-m="calm">Play it relaxed</button></form></div>`);
  const prefSheet = () => openSheet('prefs', `<div class="paper small">${shut}<h2>${S && C && document.body.classList.contains('playing') ? 'Menu' : 'Sound'}</h2>${S && C && document.body.classList.contains('playing') ? `<p>Case number <b class="seed">${S.seed}</b>, night ${S.night}. Your game saves itself as you go.</p>` : ''}<div class="stack"><button class="btn" data-a="toggle" data-v="sound">Sound effects: ${prefs.sound ? 'on' : 'off'}</button><button class="btn" data-a="toggle" data-v="music">Music: ${prefs.music ? 'on' : 'off'}</button>${document.fullscreenEnabled ? '<button class="btn" data-a="full">Full screen</button>' : ''}<button class="btn" data-a="how">How to play</button>${document.body.classList.contains('playing') ? '<button class="btn" data-a="title">Save and go to the title</button>' : ''}</div></div>`);

  function intro() {
    const tw = C.twists.map(t => `<li><b>${D.TWISTS[t].name}.</b> ${D.TWISTS[t].text}</li>`).join('');
    const t1 = ['Lady Gullwick is showing her treasures, one a night, for five stormy nights. On the first night the lights go out at nine. When they come back, a glass case is empty.', 'The guests who stayed on are having a quiet supper. At nine o’clock, out go the lights.', 'Lady Gullwick forgives everybody and invites them all back. By nine o’clock she’s sorry.', 'The storm is worse, the soup is cold, and at nine on the dot the music room goes dark.', 'The last night, and the finest treasure of all. Nobody is surprised when the lights go out.'][S.night - 1];
    openSheet('intro', `<div class="paper wide"><div class="stolen">${Art.icon(C.treasure)}<small>Stolen at nine o’clock</small></div><div><p class="kick">Night ${S.night} of ${NIGHTS}</p><h2>The case of ${T()}</h2><p>${t1} Gone: ${T()}, ${D.TREASURES[C.treasure].blurb}.</p><p>Find out <b>who</b> took it, <b>what tool</b> they used and <b>where</b> it’s hidden${timed() ? `, before the ferry leaves at <b>${clock(budget())}</b>` : ''}.</p>${tw ? `<ul class="tw">${tw}</ul>` : ''}<div class="lineup">${C.cast.map(s => `<figure><span class="ph">${Art.por(s)}</span><figcaption>${nm(s)}</figcaption></figure>`).join('')}</div><button class="btn main" data-a="begin">Start in the music room</button></div></div>`);
  }
  function begin() { S.phase = 'play'; save(); closeSheet(); Sound.play('thunder'); render(); say(Art.por('tess'), `<h3>Tess Arkwright</h3><p>${S.night === 1 ? 'Right. The display case first. Then the rug in the hall, and then I start asking awkward questions.' : 'Here we go again. Display case first, then questions.'}</p>`); }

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
    const rank = r => Object.keys(D.SPOTS[r]).reduce((n, id) => { const k = spotClue(r, id); return n + (k && !has(k) ? { trait: 5, touch: 4, item: 4, secret: 4, level: 3, mark: 3, size: 2, metal: 2 }[clue(k).type] || 1 : 0); }, 0);
    const best = Object.keys(D.ROOMS).filter(r => C.locked !== r || has('item:key')).sort((a, b) => rank(b) - rank(a))[0];
    S.spent.biscuit = 1; save(); Sound.play('bark'); map(); const el = document.querySelector('.c-' + best); if (el) el.classList.add('sniff'); toast(`Biscuit pulls towards the ${D.ROOMS[best].name.toLowerCase()}.`);
  }

  /* ---------- the notebook ---------- */
  const TABS = { all: 'Everything', found: 'Evidence', said: 'Statements', people: 'Guests', tools: 'Tools' };
  const row = (col, id, pic, name, sub) => { const m = S.marks[`${col}.${id}`] || ''; return `<li class="m-${m || 'none'}"><span class="p">${pic}</span><span class="n"><b>${name}</b>${sub ? `<small>${sub}</small>` : ''}</span><button data-a="mark" data-v="${col}.${id}" aria-label="${name}: ${{ '': 'not marked', x: 'ruled out', '?': 'suspicious', ok: 'certain' }[m]}. Change mark">${{ '': '', x: '✗', '?': '?', ok: '✓' }[m]}</button></li>`; };
  function dossier(s) { const w = has(`watch:${s}`), t = C.traits[s]; return `${t.height}, ${t.hair} hair${w ? `, ${t.hand}-handed, ${D.TRAITS.shoes.say[t.shoes]}, ${t.scent}` : ''}`; }
  const ledger = () => `<div class="ledger"><h3>Who did it?</h3><ul>${C.cast.map(s => row('who', s, Art.por(s), nm(s), dossier(s))).join('')}</ul><h3>With what?</h3><ul class="two">${Object.entries(D.TOOLS).map(([t, v]) => row('how', t, Art.icon(t), v.name)).join('')}</ul><h3>Hidden where?</h3><ul class="two">${Object.entries(D.HIDES).map(([h, v]) => row('where', h, Art.icon(h), v.name)).join('')}</ul></div>`;
  function notebook(slip) {
    const last = id => ({ gossip: 2, motive: 2, tool: 1 }[clue(id).type] || 0) - (slip && (id === slip.a || id === slip.b) ? 9 : 0);
    const ids = S.known.slice().reverse().sort((a, b) => last(a) - last(b)), items = ids.filter(i => kindOf(clue(i)) === 'items'), show = ids.filter(i => kindOf(clue(i)) !== 'items' && (filter === 'all' || kindOf(clue(i)) === filter));
    const pinned = {}; Object.values(S.pins).forEach(p => { pinned[p.a] = pinned[p.b] = 1; });
    const card = id => { const k = clue(id), d = describe(k); return `<button class="card k-${kindOf(k)} ${pinA === id ? 'on' : ''} ${slip && (slip.a === id || slip.b === id) ? 'tied' : ''}" data-a="card" data-v="${id}" data-id="${id}" title="${d.text.replace(/<[^>]+>/g, '').replace(/"/g, '&quot;')}">${pinned[id] ? '<i class="pin"></i>' : ''}<span class="ci">${icon(k)}</span><b>${d.title}</b><small>${d.short}</small></button>`; };
    const A = pinA && describe(clue(pinA));
    const keep = document.querySelector('.cork'), y = keep ? keep.scrollTop : 0, ly = document.querySelector('.ledger') ? document.querySelector('.ledger').scrollTop : 0;
    openSheet('book', `<div class="spread">${shut}<section class="left"><div class="tabs">${Object.entries(TABS).map(([k, v]) => `<button class="${filter === k ? 'on' : ''}" data-a="tab" data-v="${k}">${v}</button>`).join('')}<button class="think" data-a="think">Think it over ${mins('think')}</button></div>
      <div class="cork"><svg class="string" aria-hidden="true"></svg>${items.length ? `<div class="pocket"><b>In your pocket:</b> ${items.map(i => `<button data-a="item" data-v="${i}">${icon(clue(i))}${describe(clue(i)).title}</button>`).join('')}</div>` : ''}<div class="cards">${show.map(card).join('') || '<p class="empty">Nothing here yet. Go and be nosy.</p>'}</div></div>
      <div class="slip ${slip ? 'res' : ''}">${slip ? `<h3>${slip.title}</h3><p>${slip.text}</p>` : A ? `<h3>${A.title}</h3><p>${A.text}</p><p class="tip">Now pick the clue that goes with it.</p>` : '<p class="tip">Pick two clues to pin them together. A story and a room, a mark and a person, a tool and a scratch…</p>'}</div></section>${ledger()}</div>`, 'dim');
    document.querySelector('.cork').scrollTop = slip && slip.a ? 0 : y; document.querySelector('.ledger').scrollTop = ly;
    if (slip) string(slip.a, slip.b);
  }
  function string(a, b) {
    const s = document.querySelector('.string'), box = document.querySelector('.cork'), q = i => box.querySelector(`[data-id="${i}"]`), A = q(a), B = q(b); if (!A || !B) return;
    s.style.height = box.scrollHeight + 'px'; const o = box.getBoundingClientRect(), pt = el => { const r = el.getBoundingClientRect(); return [r.left - o.left + r.width / 2, r.top - o.top + box.scrollTop + 12]; }, [x, y] = pt(A), [u, v] = pt(B), sag = 24 + Math.abs(x - u) * .08;
    s.innerHTML = `<path d="M${x} ${y}Q${(x + u) / 2} ${(y + v) / 2 + sag} ${u} ${v}" fill="none" stroke="#1a1322" stroke-width="6" opacity=".35" transform="translate(0 4)"/><path d="M${x} ${y}Q${(x + u) / 2} ${(y + v) / 2 + sag} ${u} ${v}" fill="none" stroke="#c8283a" stroke-width="4"/><circle cx="${x}" cy="${y}" r="7" fill="#c8283a" stroke="#1a1322" stroke-width="2"/><circle cx="${u}" cy="${v}" r="7" fill="#c8283a" stroke="#1a1322" stroke-width="2"/>`;
  }
  function apply(r) {
    S.pins[r.id] = { a: r.a, b: r.b }; if (r.lie) { S.lies[r.lie] = 1; if (S.marks[`who.${r.lie}`] !== 'x') mark('who', r.lie, '?'); }
    r.cross.forEach(([c, i]) => mark(c, i, 'x'));
    if (r.strike) { const n = Object.values(S.pins).filter(p => { const q = Case.relate(C, p.a, p.b); return q && q.strike === r.strike; }).length; if (n >= 2) { mark('who', r.strike, 'x'); r = { ...r, text: r.text + ` That’s two for ${nm(r.strike)}. It wasn’t them.` }; } }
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
    const f = Case.infer(C, new Set(S.known), S.searched).left, need = [f.who.length > 1 && 'the thief', f.how.length > 1 && 'the tool', f.where.length > 1 && 'the hiding place'].filter(Boolean);
    const unseen = C.cast.filter(s => !has(`alibi:${s}`) || !has(`watch:${s}`)), rooms = Object.keys(D.ROOMS).filter(r => left(r));
    notebook({ title: 'Tess chews her pencil', text: need.length ? `You’ve squeezed these clues dry. You still need to pin down ${list(need, 'and')}. ${unseen.length ? `Have you questioned ${list(unseen.slice(0, 2).map(nm), 'and')} properly?` : rooms.length ? `There’s more to find in ${list(rooms.slice(0, 2).map(r => 'the ' + D.ROOMS[r].name.toLowerCase()), 'and')}.` : 'Try a search.'}` : 'You have everything you need. It’s time to accuse somebody.' });
  }
  function cycle(v) { const o = ['', 'x', '?', 'ok'], m = S.marks[v] || ''; S.marks[v] = o[(o.indexOf(m) + 1) % 4]; Sound.play('click'); save(); const y = document.querySelector('.ledger').scrollTop; notebook(); document.querySelector('.ledger').scrollTop = y; }

  /* ---------- puzzles ---------- */
  function puzzle(kind) {
    const [h, t] = Puzzles.TITLES[kind], k = clue(C.puzzles[kind]);
    openSheet('puzzle', `<div class="paper puz p-${kind}">${shut}<h2>${h}</h2><p>${t}</p><div id="puz"></div><div class="row">${gear('picks') && !S.spent.picks ? '<button class="btn" data-a="pick">Use the lock picks</button>' : ''}<button class="link" data-a="force" data-v="${kind}">Give up and force it ${mins('force')}</button></div></div>`, 'dim');
    puzzle.kind = kind;
    Puzzles.open[kind]($('puz'), C, has, () => solved(kind), k.type === 'size' ? D.SIZE[k.value].lines : k.type === 'metal' ? D.METAL[k.value].lines : ['', '']);
  }
  function solved(kind) { if (S.solved[kind]) return; S.solved[kind] = 1; S.done[`${Case.roomOf(kind)}.${kind}`] = 1; spend('look'); closeSheet(); Sound.play('unlock'); const id = C.puzzles[kind]; learn(id); save(); spots(); showClue(clue(id), true); }

  /* ---------- accusing ---------- */
  function accuse() {
    const opt = (col, id, pic, name) => { const m = S.marks[`${col}.${id}`]; return `<button class="opt ${pick[col] === id ? 'on' : ''} ${m === 'x' ? 'no' : ''}" data-a="choose" data-v="${col}.${id}" aria-pressed="${pick[col] === id}">${pic}<b>${name}</b></button>`; };
    const y = $('sheet').scrollTop, ready = pick.who && pick.how && pick.where;
    openSheet('accuse', `<div class="paper wide acc">${S.late ? '' : shut}<h2>Everybody into the music room</h2><p>${ready ? `“It was <b>${nm(pick.who)}</b>, using <b>${D.TOOLS[pick.how].a}</b>, and ${T()} is in <b>${D.HIDES[pick.where].a}</b>.”` : 'Name the thief, the tool and the hiding place. The ones you’ve crossed off are faded.'}</p>
      <h3>Who?</h3><div class="opts suspects">${C.cast.map(s => opt('who', s, Art.por(s), nm(s))).join('')}</div><h3>With what?</h3><div class="opts">${Object.entries(D.TOOLS).map(([t, v]) => opt('how', t, Art.icon(t), v.name)).join('')}</div><h3>Hidden where?</h3><div class="opts">${Object.entries(D.HIDES).map(([t, v]) => opt('where', t, Art.icon(t), v.name)).join('')}</div>
      ${S.wrong.length ? `<div class="tries"><b>Already tried:</b> ${S.wrong.map(w => `${nm(w.who)}, ${D.TOOLS[w.how].name.toLowerCase()}, ${D.HIDES[w.where].name.toLowerCase()} (${w.n} right)`).join(' · ')}</div>` : ''}
      <button class="btn main" data-a="point" ${ready ? '' : 'disabled'}>Make the accusation</button>${timed() ? `<p class="tip">${S.candles === 1 ? 'This is your last candle. Get this wrong and the run is over.' : `A wrong accusation costs a candle${S.late ? '' : ` and ${COST.wrong} minutes`}. You have ${S.candles}.`}</p>` : ''}</div>`, 'dim'); $('sheet').scrollTop = y;
  }
  function point() {
    const n = (pick.who === C.culprit) + (pick.how === C.tool) + (pick.where === C.hide);
    if (n === 3) return win();
    S.wrong.push({ ...pick, n }); if (timed()) S.candles--; Sound.play('lose');
    const body = n === 0 ? 'None of it is right.' : `${n === 1 ? 'One' : 'Two'} of your three answers ${n === 1 ? 'is' : 'are'} right, but you can’t tell which.`;
    if (timed() && S.candles <= 0) { S.phase = 'over'; log(false); save(); return finale(body); }
    if (timed() && !S.late) spend('wrong'); save(); hud();
    openSheet('wrong', `<div class="paper small"><h2>The room goes quiet</h2><p>${nm(pick.who)} looks at you for a long moment. “Prove it.” You can’t.</p><p class="big">${body}</p>${timed() ? `<div class="snuff">${Art.icon('candle')}<span>A candle goes out. ${S.candles} left.</span></div>` : ''}<button class="btn main" data-a="${S.late ? 'accuse' : 'close'}">${S.late ? 'Think again' : 'Back to work'}</button></div>`, 'dim');
  }
  function lateSheet() { if (S.phase !== 'play') return; hush(); Sound.play('thunder'); openSheet('late', `<div class="paper small"><h2>The ferry’s whistle blows</h2><p>It’s ${clock(budget())}. The guests are putting on their coats, and one of them is about to get away with ${T()}.</p><p>No more searching. You’ll have to accuse someone with what you’ve got.</p><button class="btn main" data-a="accuse">Stop them at the door</button><button class="btn" data-a="lastlook">Check the notebook first</button></div>`, 'dim'); }

  function log(ok) { book.log.unshift({ seed: S.seed, night: S.night, treasure: C.treasure, who: C.culprit, how: C.tool, where: C.hide, ok, mode: S.mode, day: new Date().toLocaleDateString() }); book.log.length = Math.min(book.log.length, 40); if (ok) { book.solved++; book.caught[C.culprit] = (book.caught[C.culprit] || 0) + 1; } store.set(BOOK, book); }
  function story() {
    const V = D.SUSPECTS[C.culprit], H = D.HIDES[C.hide];
    return `<p>At nine o’clock ${V.name} unscrewed the music room’s light bulb and went to work with ${D.TOOLS[C.tool].a}. ${{ prised: 'The brass frame bent, and the case came open.', picked: 'A little scratching, and the lock gave in.', clean: 'The lock opened without a mark.' }[D.TOOLS[C.tool].mark]} Before the lights came back, ${T()} was inside ${H.a}.</p><p>${V.why}</p>${C.liar ? `<p>And ${nm(C.liar)}, who lied to you as well? ${cap(D.ROOMS[C.truth].in)}, all along, with ${D.SUSPECTS[C.liar].item}.</p>` : ''}`;
  }
  function win() {
    S.solvedCount++; log(true); S.phase = S.night >= NIGHTS ? 'won' : 'gadget'; if (S.phase === 'won') { book.wins++; store.set(BOOK, book); } save(); hush(); Sound.play('win');
    openSheet('win', `<div class="paper wide reveal"><div class="caught">${Art.fig(C.culprit)}<span class="loot">${Art.icon(C.treasure)}</span></div><div><p class="kick">Case solved${timed() && !S.late ? ` at ${clock(S.used)}` : ''}</p><h2>It was ${nm(C.culprit)}!</h2><p class="line">“${D.SUSPECTS[C.culprit].confess}”</p>${story()}<button class="btn main" data-a="after">${S.phase === 'won' ? 'Finish the run' : 'Choose a gadget'}</button></div></div>`, 'dim');
  }
  function gadgets() {
    const open = Object.keys(D.GADGETS).filter(g => (!gear(g) || D.GADGETS[g].once) && (D.GADGETS[g].unlock || 0) <= book.solved && (timed() || !['cocoa', 'shoes', 'candle', 'torch', 'charm'].includes(g)));
    const three = Case.rng(`${S.seed}/${S.night}/gear`).shuffle(open).slice(0, 3);
    if (!three.length) return startNight(S.night + 1);
    const nextUp = Object.entries(D.GADGETS).filter(([, g]) => g.unlock > book.solved).sort((a, b) => a[1].unlock - b[1].unlock)[0];
    openSheet('gadgets', `<div class="paper wide center"><h2>Lady Gullwick is grateful</h2><p>Take one thing with you for the rest of the run.</p><div class="gears">${three.map(g => `<button data-a="take" data-v="${g}">${Art.icon({ shoes: 'quiet' }[g] || g)}<b>${D.GADGETS[g].name}</b><span>${D.GADGETS[g].text}</span></button>`).join('')}</div>${nextUp ? `<p class="tip">Solve ${nextUp[1].unlock - book.solved} more case${nextUp[1].unlock - book.solved === 1 ? '' : 's'} to unlock a new gadget.</p>` : ''}</div>`, 'dim');
  }
  function take(g) { if (S.phase !== 'gadget') return; if (g === 'candle') S.candles++; if (!gear(g)) S.gadgets.push(g); Sound.play('unlock'); startNight(S.night + 1); }
  function finale(body) {
    const won = S.phase === 'won'; hush();
    const rank = ['Hopeful beginner', 'Promising snoop', 'Sharp-eyed sleuth', 'Village detective', 'Scourge of the guilty', 'Detective of the first rank'][S.solvedCount];
    openSheet('end', `<div class="paper wide reveal"><div class="caught">${won ? Art.img('fig-tess', () => Art.standing('tess'), 'fig') : Art.fig(C.culprit)}<span class="loot">${Art.icon(won ? 'biscuit' : C.treasure)}</span></div><div><p class="kick">${won ? 'All five nights' : `The run ends on night ${S.night}`}</p><h2>${won ? 'Every treasure is back in its case' : `${nm(C.culprit)} slips away`}</h2>${won ? `<p>Five nights, five thieves, and not one of them got past you. Lady Gullwick is thinking of collecting stamps instead.</p>` : `<p>${body || 'The last candle is out.'} The ferry pulls away into the dark, and a week later a postcard explains the rest.</p>${story()}`}<p class="big">${rank}</p><p>${S.solvedCount} case${S.solvedCount === 1 ? '' : 's'} solved. Case number <b class="seed">${S.seed}</b>.</p><div class="row"><button class="btn main" data-a="new" data-v="${S.mode}">New run</button><button class="btn" data-a="endtitle">Back to the title</button></div></div></div>`, 'dim');
  }
  function casebook() {
    const total = Object.keys(D.SUSPECTS).length, got = Object.keys(book.caught).length;
    openSheet('cases', `<div class="paper wide">${shut}<h2>Tess’s casebook</h2><p>${book.solved} case${book.solved === 1 ? '' : 's'} solved in ${book.runs} run${book.runs === 1 ? '' : 's'}, with ${book.wins} full week${book.wins === 1 ? '' : 's'}. Thieves caught: ${got} of ${total}.</p><div class="lineup rogues">${Object.keys(D.SUSPECTS).map(s => `<figure class="${book.caught[s] ? '' : 'not'}"><span class="ph">${Art.por(s)}</span><figcaption>${nm(s)}<small>${book.caught[s] ? `caught ${book.caught[s]}×` : 'not caught yet'}</small></figcaption></figure>`).join('')}</div><ul class="log">${book.log.slice(0, 12).map(g => `<li class="${g.ok ? '' : 'lost'}"><b>${cap(D.TREASURES[g.treasure].name)}</b><span>${g.ok ? '' : 'Got away: '}${nm(g.who)}, ${D.TOOLS[g.how].a}, ${D.HIDES[g.where].a}</span><small>${g.seed}, night ${g.night}</small></li>`).join('') || '<li>No cases yet. The pages are very clean.</li>'}</ul></div>`);
  }

  /* ---------- weather ---------- */
  let wx = null, drops = [];
  function weather(id) { wx = Scenes.RAIN[id] || []; drops = wx.flatMap((b, i) => Array.from({ length: Math.round(Math.min(110, b[2] * b[3] / 2600 + 8)) }, () => ({ b: i, x: Math.random(), y: Math.random(), v: .6 + Math.random() * .7 }))); const g = $('rain').getContext('2d'); g.clearRect(0, 0, 1600, 900); if (calm) wx = []; }
  let last = 0, bolt = 6000;
  function frame(t) {
    requestAnimationFrame(frame); if (t - last < 33) return; const dt = Math.min(80, t - last) / 1000; last = t;
    if (wx && wx.length && !document.hidden) { const g = $('rain').getContext('2d'); g.clearRect(0, 0, 1600, 900); g.strokeStyle = 'rgba(200,225,245,.34)'; g.lineWidth = 2; g.beginPath(); for (const d of drops) { const [x, y, w, h] = wx[d.b]; d.y += dt * d.v * 900 / h; if (d.y > 1) { d.y = 0; d.x = Math.random(); } const X = x + d.x * w, Y = y + d.y * h, L = Math.min(26, y + h - Y); g.moveTo(X, Y); g.lineTo(X - L * .16, Y + L); } g.stroke(); }
    if (!calm && t > bolt) { bolt = t + 16000 + Math.random() * 26000; if (wx && wx.length && !document.hidden) { $('flash').innerHTML = wx.map(([x, y, w, h]) => `<i style="left:${x / 16}%;top:${y / 9}%;width:${w / 16}%;height:${h / 9}%"></i>`).join(''); const f = $('flash'); f.className = ''; void f.offsetWidth; f.className = 'go'; setTimeout(() => Sound.play('thunder'), 700); } }
  }

  /* ---------- clicks and keys ---------- */
  const busy = () => S && (S.phase !== 'play' || S.late);
  const act = {
    look: v => busy() || look(v), search: v => busy() || search(v), talk: v => { if (busy()) return; Sound.play('paper'); openTalk(v); }, ask: v => busy() || ask(v), guide: () => busy() || guide(), hush,
    map: () => busy() || (hush(), Sound.play('paper'), map()), go: v => busy() || go(v), biscuit: () => busy() || biscuit(),
    book: () => { hush(); pinA = null; Sound.play('paper'); notebook(); }, tab: v => { filter = v; notebook(); }, card, think: () => S.late ? toast('No time left to think!') : think(), mark: cycle, item: v => { const d = describe(clue(v)); notebook({ title: d.title, text: d.text }); },
    accuse: () => { hush(); Sound.play('paper'); accuse(); }, choose: v => { const [c, i] = v.split('.'); pick[c] = i; Sound.play('click'); accuse(); }, point, lastlook: () => { hush(); notebook(); },
    pick: () => { S.spent.picks = 1; solved(puzzle.kind); }, force: v => { spend('force'); solved(v); },
    close: () => { if (S && S.late && S.phase === 'play') return accuse(); if (document.body.classList.contains('playing')) { if (S.phase === 'intro') return intro(); closeSheet(); } else title(); },
    begin, take, after: () => S.phase === 'won' ? finale() : gadgets(), endtitle: () => { store.del(SAVE); S = null; title(); },
    new: v => { Sound.start(); newRun(v); }, resume, title: () => { save(); title(); }, how, casebook, seed: () => seedSheet(), prefs: prefSheet, menu: () => { hush(); prefSheet(); },
    toggle: v => { prefs[v] = !prefs[v]; Sound.set(v, prefs[v]); store.set(PREFS, prefs); prefSheet(); }, full: () => { (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()).catch(() => toast('Full screen isn’t available here.')); },
    spots: () => { prefs.spots = !prefs.spots; store.set(PREFS, prefs); spots(); hud(); },
  };
  document.addEventListener('click', ev => { Sound.start(); const b = ev.target.closest('[data-a]'); if (b && !b.disabled) return act[b.dataset.a](b.dataset.v); if (ev.target.id === 'sheet' && ['map', 'book', 'puzzle', 'accuse', 'prefs', 'how'].includes(sheet) && !S?.late) act.close(); });
  document.addEventListener('submit', ev => { ev.preventDefault(); if (ev.target.id !== 'seedform') return; const v = $('seedbox').value.toUpperCase().replace(/[^A-Z0-9]/g, ''); if (v.length < 3) return seedSheet('A case number has at least three letters or numbers.'); newRun(ev.submitter?.dataset.m || 'timed', v); });
  document.addEventListener('keydown', ev => {
    if (ev.target.tagName === 'INPUT' || ev.metaKey || ev.ctrlKey || ev.altKey) return; const k = ev.key.toLowerCase();
    if (k === 'escape') { if (sheet && !['title', 'intro', 'gadgets', 'win', 'end', 'wrong', 'late'].includes(sheet)) act.close(); else if (!sheet) hush(); return; }
    if (!S || !document.body.classList.contains('playing') || S.phase !== 'play') return;
    if (sheet && !{ n: 'book', h: 'map' }[k]) return; if (sheet && sheet !== { n: 'book', h: 'map' }[k]) return;
    if (k === 'n') sheet ? act.close() : act.book(); if (k === 'h') sheet ? act.close() : act.map(); if (k === 's' && !sheet) act.spots();
  });
  $('stage').addEventListener('pointermove', ev => { const b = $('stage').getBoundingClientRect(), t = $('torch'); if (t.hidden) return; t.style.setProperty('--x', (ev.clientX - b.left) / b.width * 100 + '%'); t.style.setProperty('--y', (ev.clientY - b.top) / b.height * 100 + '%'); });
  $('spots').addEventListener('focusin', ev => { const t = $('torch'), s = ev.target.style; if (!t.hidden && s.left) { t.style.setProperty('--x', parseFloat(s.left) + parseFloat(s.width) / 2 + '%'); t.style.setProperty('--y', parseFloat(s.top) + parseFloat(s.height) / 2 + '%'); } });

  document.body.insertAdjacentHTML('afterbegin', Art.defs);
  window.Game = { get S() { return S; }, get C() { return C; } };
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ playing: document.body.classList.contains('playing') }));
  title(); if (hot && hot.ready) hot.ready(d => { if (d && d.playing && store.get(SAVE, null)) resume(); });
  requestAnimationFrame(frame);
})();

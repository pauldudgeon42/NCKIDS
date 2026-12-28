/* The eight rooms and the title. Each room is a rendered picture that comes in layers: the room with only the storm for light, then one
   picture for each set of lamps, laid over it with 'screen'. When every lamp is lit the layers add up to the finished picture,
   and when one dims, its shadows and highlights go with it. Anything that changes from case to case is a small cut-out laid into every layer.
   js/rooms.js lists the pictures and is written by art-src/rooms/finals.py. js/lights.js works the lamps.
   v = { n: how many countable things, gone: is the tool missing, mark: how the case was opened, state: what the room says about nine o'clock,
         level: where the tracks go, open: doors and drawers the player has opened } */
(function () {
  const DIR = 'img/rooms/', P = window.ROOM_PICS, url = n => `${DIR}${n}.webp`;
  const cuts = (id, v) => (v ? [v.n !== 5 && 'n' + v.n, v.gone && 'gone', v.mark, v.state, v.level, ...(v.open || [])] : []).filter(t => t && P[id].cuts[t]);
  const img = src => `<img src="${url(src)}" alt="" draggable="false">`;
  /* A cut-out holds one strip for each layer it changes, one under another. */
  const cut = (id, t, i, [x, y, w, h], has, l) => `<i class="cut" style="left:${x / 16}%;top:${y / 9}%;width:${w / 16}%;height:${h / 9}%;background:url(${url(`${id}-${t}-${i}`)}) 0 ${has.length > 1 ? has.indexOf(l) / (has.length - 1) * 100 : 0}% / 100% ${has.length * 100}%"></i>`;
  function html(id, v) {
    const r = P[id], on = cuts(id, v);
    return r.layers.map(l => `<div class="lay lay-${l}">${img(`${id}-${l}`)}${on.map(t => r.cuts[t].map(([box, has], i) => has.includes(l) ? cut(id, t, i, box, has, l) : '').join('')).join('')}</div>`).join('') + (id === 'title' ? '<div class="porch"><img src="img/people/tess.webp" alt=""><img src="img/props/biscuit.webp" alt=""></div>' : '');
  }
  /* Resolves when every picture the room needs is ready to show, or after eight seconds, whichever comes first. */
  const files = (id, v) => [...P[id].layers.map(l => `${id}-${l}`), ...cuts(id, v).flatMap(t => P[id].cuts[t].map((_, i) => `${id}-${t}-${i}`))], kept = new Map();
  const one = n => kept.get(n) || kept.set(n, new Promise(ok => { const m = new Image(); m.onload = () => (m.decode ? m.decode().catch(() => {}) : Promise.resolve()).then(() => ok(m)); m.onerror = () => { kept.delete(n); ok(); }; m.src = url(n); })).get(n);
  const load = (id, v) => Promise.race([Promise.all(files(id, v).map(one)), new Promise(ok => setTimeout(ok, 8000))]);
  window.Scenes = { html, load, files, img: id => img(id + '-small').replace('<img', '<img class="art"'), pics: P };
})();

/* All the sound is made on the spot with Web Audio: rain, thunder, a music box and small effects. */
(function () {
  let ctx, master, musicBus, rainBus, timer = null, next = 0, step = 0;
  const on = { sound: true, music: true };
  const hz = n => 440 * Math.pow(2, (n - 69) / 12);
  function noise(sec) { const b = ctx.createBuffer(1, ctx.sampleRate * sec, ctx.sampleRate), d = b.getChannelData(0); let last = 0; for (let i = 0; i < d.length; i++) { last = (last + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = last * 3.5; } return b; }
  function start() {
    if (ctx) { if (ctx.state === 'suspended') ctx.resume(); return; }
    try {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      master = ctx.createGain(); master.gain.value = .8; master.connect(ctx.destination);
      musicBus = ctx.createGain(); musicBus.gain.value = on.music ? .5 : 0; musicBus.connect(master);
      const d = ctx.createDelay(1), f = ctx.createGain(); d.delayTime.value = .38; f.gain.value = .32; musicBus.connect(d); d.connect(f); f.connect(d); f.connect(master);
      rainBus = ctx.createGain(); rainBus.gain.value = on.sound ? .16 : 0; rainBus.connect(master);
      const s = ctx.createBufferSource(); s.buffer = noise(4); s.loop = true; const hp = ctx.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 500; s.connect(hp); hp.connect(rainBus); s.start();
      next = ctx.currentTime + .4; timer = setInterval(tick, 120);
    } catch (err) { ctx = null; }
  }
  function tone(f, t, len, vol, type = 'sine', bus = master) { if (!ctx) return; const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; o.frequency.value = f; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .008); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g); g.connect(bus); o.start(t); o.stop(t + len + .05); }
  const box = (n, t, v) => { tone(hz(n), t, 1.6, v, 'sine', musicBus); tone(hz(n + 12), t, .7, v * .35, 'sine', musicBus); tone(hz(n + 24), t, .25, v * .12, 'triangle', musicBus); };
  /* A slow waltz in A minor that never quite repeats. */
  const BARS = [[45, 57, 60, 64], [41, 57, 60, 65], [38, 57, 62, 65], [40, 56, 59, 64], [45, 60, 64, 69], [43, 55, 59, 62], [41, 57, 60, 65], [40, 56, 62, 64]];
  function tick() {
    if (!ctx || !on.music) { if (ctx) next = Math.max(next, ctx.currentTime + .2); return; }
    while (next < ctx.currentTime + .5) {
      const bar = BARS[Math.floor(step / 3) % BARS.length], beat = step % 3;
      if (beat === 0) tone(hz(bar[0]), next, 2.2, .16, 'triangle', musicBus); else { box(bar[1], next, .045); box(bar[2], next, .045); }
      if (Math.random() < (beat === 0 ? .75 : .4)) { const n = bar[1 + Math.floor(Math.random() * 3)] + 12; box(n, next, .13); if (Math.random() < .25) box(n + (Math.random() < .5 ? 3 : -2), next + .29, .08); }
      next += .58; step++;
    }
  }
  function burst(len, freq, vol, type = 'bandpass', q = 1) { if (!ctx || !on.sound) return; const s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(), t = ctx.currentTime; s.buffer = noise(len + .1); f.type = type; f.frequency.value = freq; f.Q.value = q; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + len); s.connect(f); f.connect(g); g.connect(master); s.start(); }
  const seq = (notes, gap, vol = .16, type = 'sine', len = .7) => { if (!ctx || !on.sound) return; notes.forEach((n, i) => { tone(hz(n), ctx.currentTime + i * gap, len, vol, type); tone(hz(n + 12), ctx.currentTime + i * gap, len * .5, vol * .3, type); }); };
  const fx = {
    paper: () => { burst(.16, 2600, 1.4); },
    step: () => { burst(.09, 220, 2.2, 'lowpass'); setTimeout(() => burst(.09, 180, 1.8, 'lowpass'), 260); },
    clue: () => seq([76, 81, 88], .09),
    dud: () => seq([57, 55], .1, .08, 'triangle', .3),
    pin: () => { burst(.05, 900, 3, 'bandpass', 3); seq([69, 76], .07, .12); },
    nope: () => seq([52, 49], .12, .12, 'triangle', .3),
    unlock: () => { burst(.06, 1800, 3, 'bandpass', 4); setTimeout(() => seq([72, 76, 79, 84], .08), 120); },
    click: () => burst(.03, 2200, 2, 'bandpass', 5),
    win: () => seq([69, 73, 76, 81, 85, 88], .13, .16, 'sine', 1.4),
    lose: () => seq([64, 60, 57, 52], .24, .16, 'triangle', 1.2),
    bark: () => { if (!ctx || !on.sound) return; [0, .22].forEach(d => { const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + d; o.type = 'sawtooth'; o.frequency.setValueAtTime(520, t); o.frequency.exponentialRampToValueAtTime(240, t + .12); g.gain.setValueAtTime(.12, t); g.gain.exponentialRampToValueAtTime(.001, t + .14); o.connect(g); g.connect(master); o.start(t); o.stop(t + .16); }); },
    thunder: () => { burst(2.6, 110, 5, 'lowpass'); setTimeout(() => burst(1.6, 80, 4, 'lowpass'), 500); },
    key: i => { if (ctx && on.sound) { const n = [60, 62, 64, 65, 67, 69, 71, 72][i], t = ctx.currentTime; tone(hz(n), t, 1.3, .22, 'triangle'); tone(hz(n + 12), t, .6, .06); } },
  };
  window.Sound = { start, on, set(k, v) { on[k] = v; if (!ctx) return; if (k === 'music') musicBus.gain.setTargetAtTime(v ? .5 : 0, ctx.currentTime, .2); else rainBus.gain.setTargetAtTime(v ? .16 : 0, ctx.currentTime, .2); }, play: (k, a) => { try { if (ctx) fx[k](a); } catch (err) { /* sound is never worth stopping the game for */ } } };
})();

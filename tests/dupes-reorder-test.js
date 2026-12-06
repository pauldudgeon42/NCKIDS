// Duplicates and on-the-fly reordering (v1.5): node dupes-reorder-test.js (app served on :8765)
const { chromium } = require('playwright');
const path = require('path');
const OUT = __dirname + '/shots/';
const M = path.join(__dirname, 'media');

(async () => {
  const errors = [];
  const check = (name, ok, extra = '') => { console.log((ok ? 'ok   ' : 'FAIL ') + name + (extra ? ' | ' + extra : '')); if (!ok) errors.push(name); };
  const browser = await chromium.launch({ channel: process.env.CHROME_CHANNEL || 'chrome' });
  const page = await (await browser.newContext({ viewport: { width: 1440, height: 950 } })).newPage();
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('dialog', (d) => d.accept());
  await page.goto('http://localhost:8765/?demo');
  await page.waitForSelector('#build:not(.hidden)');
  const idle = () => page.waitForFunction(() => !document.querySelector('#busy').classList.contains('show'), null, { timeout: 30000 });
  const toastText = () => page.textContent('#toast');
  const choose = async (sel, files) => {
    const [fc] = await Promise.all([page.waitForEvent('filechooser'), page.click(sel)]);
    await fc.setFiles(files.map((f) => path.join(M, f)));
  };
  const copyAs = (src, name) => { const fs = require('fs'); const p = path.join(require('os').tmpdir(), name); fs.copyFileSync(path.join(M, src), p); return p; };

  // ---- Videos: the same file twice (second time with another name) ----
  await page.click('[data-tab=videos]');
  await choose('#media-import', ['Lesson_Video.mp4']); await idle();
  const [fc] = await Promise.all([page.waitForEvent('filechooser'), page.click('#media-import')]);
  await fc.setFiles([copyAs('Lesson_Video.mp4', 'Noah video (copy).mp4')]); await idle();
  check('same video twice is added once', (await page.evaluate(() => Store.data.videos.length)) === 1);
  check('…and says so', (await toastText()).includes('already in the library as “Lesson Video”'), await toastText());

  // ---- Backgrounds ----
  await page.click('[data-tab=backgrounds]');
  await choose('#media-import', ['bg_blue_loop.mp4', 'bg_space.mp4']); await idle();
  await choose('#media-import', ['bg_blue_loop.mp4', 'Slide2.jpg']); await idle();
  check('backgrounds: only the new one is added', (await page.evaluate(() => Store.data.backgrounds.map((b) => b.title).sort().join(','))) === 'Slide2,bg blue loop,bg space', await page.evaluate(() => Store.data.backgrounds.map((b) => b.title).join(',')));

  // ---- Lessons ----
  await page.click('[data-tab=lessons]');
  const newLesson = async (files, name) => {
    await choose('#lesson-files', files);
    await page.waitForSelector('.ask-input');
    await page.fill('.ask-input', name);
    await page.click('.ask-card .btn.primary'); await idle();
  };
  await newLesson(['Slide1.jpg', 'Slide2.jpg', 'Slide3.jpg', 'Slide10.jpg'], 'Noah');
  await newLesson(['Slide1.jpg', 'Slide2.jpg', 'Slide3.jpg', 'Slide10.jpg'], 'Noah again');
  check('the same lesson twice is kept once', (await page.evaluate(() => Store.data.lessons.length)) === 1);
  check('…and the existing one is opened', (await toastText()).includes('already a lesson: “Noah”'), await toastText());
  await choose('#lesson-add', ['Slide2.jpg', 'Slide1.jpg']); await idle();
  check('adding pictures it already has adds none', (await page.evaluate(() => Store.data.lessons[0].slides.length)) === 4 && (await toastText()).includes('2 were already in this lesson'), await toastText());

  // ---- Find duplicates (copies made before this version) ----
  await page.evaluate(async () => {
    const d = Store.data;
    const v = d.videos[0];
    const copyPath = await Store.writeFile('media/videos/oldcopy.mp4', await (await fetch(await Store.url(v.path))).blob());
    d.videos.push({ id: 'oldcopy', title: 'Lesson Video (old copy)', path: copyPath, thumb: v.thumb, duration: v.duration, added: Date.now() + 5 });
    const b = d.backgrounds.find((x) => x.title === 'bg space');
    const bPath = await Store.writeFile('media/backgrounds/oldbg.mp4', await (await fetch(await Store.url(b.path))).blob());
    d.backgrounds.push({ id: 'oldbg', title: 'Space (copy)', type: 'video', path: bPath, thumb: null, added: Date.now() + 5 });
    d.songs.push({ id: 's1', title: 'Deep and Wide', lyrics: 'Verse 1\nDeep and wide\nDeep and wide\n\nVerse 2\nThere’s a fountain flowing\nDeep and wide\n\nChorus\nDeep and wide', arrangement: '', background: 'oldbg' });
    d.playlists.push({ id: 'p1', title: 'Sunday', date: '2026-12-06', items: [
      { id: 'a', type: 'song', ref: 's1' }, { id: 'b', type: 'lesson', ref: d.lessons[0].id }, { id: 'c', type: 'video', ref: 'oldcopy' }, { id: 'd', type: 'label', title: 'Games' }, { id: 'e', type: 'timer', ref: d.timers[0].id }] });
    d.settings.lastPlaylist = 'p1';
    await Store.saveNow();
  });
  await page.click('[data-tab=settings]');
  await page.click('[data-sec=library]');
  await page.click('#set-dupes'); await idle();
  await page.waitForTimeout(300);
  const after = await page.evaluate(() => ({
    videos: Store.data.videos.map((v) => v.id), bgs: Store.data.backgrounds.length,
    ref: Store.data.playlists[0].items[2].ref, songBg: Store.data.songs[0].background,
  }));
  check('Find duplicates keeps one video and repoints the playlist', after.videos.length === 1 && after.ref === after.videos[0], JSON.stringify(after));
  check('…keeps one background and repoints the song', after.bgs === 3 && after.songBg !== 'oldbg', JSON.stringify(after));
  check('…reports it', (await toastText()).includes('Removed 2 extra copies'), await toastText());

  // ---- Present: rearrange on the fly ----
  await page.click('[data-mode=present]');
  await page.waitForSelector('#present-slides .slide-card');
  const order = () => page.evaluate(() => Store.data.playlists[0].items[1].slideOrder || null);
  const live = () => page.evaluate(() => NCApp._P.live && [NCApp._P.live.item, NCApp._P.live.slide]);
  const lessonCards = '#sec-1 .slide-card';
  // put lesson slide 2 (index 1) on the TV first
  await page.click(`${lessonCards}[data-slide="1"]`);
  check('lesson slide 2 is live', JSON.stringify(await live()) === '[1,1]');
  // drag the last slide to the front
  await page.dragTo ? null : null;
  await page.locator(`${lessonCards}[data-slide="3"]`).dragTo(page.locator(`${lessonCards}[data-slide="0"]`));
  await page.waitForTimeout(400);
  check('dragging a slide changes the order for this playlist', JSON.stringify(await order()) === '[3,0,1,2]', JSON.stringify(await order()));
  check('the lesson itself is unchanged', await page.evaluate(() => Store.data.lessons[0].slides.map((s) => s.name).join(',')) === 'Slide1.jpg,Slide2.jpg,Slide3.jpg,Slide10.jpg');
  check('what’s on the TV stays (now 3rd)', JSON.stringify(await live()) === '[1,2]', JSON.stringify(await live()));
  check('Order changed chip shows', await page.isVisible('#sec-1 .order-chip'));
  await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(200);
  check('Next follows the new order', JSON.stringify(await live()) === '[1,3]' && (await page.evaluate(() => NCApp._P.cache.get('b')[3].baseIndex)) === 2);
  await page.screenshot({ path: OUT + 'reorder-1-present.png' });
  // hide a slide
  await page.hover(`${lessonCards}[data-slide="0"]`);
  await page.click(`${lessonCards}[data-slide="0"] .slide-hide`);
  await page.waitForTimeout(400);
  check('hiding a slide', JSON.stringify(await order()) === '[0,1,2]' && (await page.$$(lessonCards)).length === 3, JSON.stringify(await order()));
  check('live slide still followed', JSON.stringify(await live()) === '[1,2]', JSON.stringify(await live()));
  // the live slide can't be hidden
  check('no hide button on the live slide', !(await page.$(`${lessonCards}.live .slide-hide`)) || !(await page.isVisible(`${lessonCards}.live .slide-hide`)));
  // reset
  await page.click('#sec-1 .order-chip');
  await page.waitForTimeout(400);
  check('Reset puts everything back', (await order()) === null && (await page.$$(lessonCards)).length === 4 && JSON.stringify(await live()) === '[1,2]', JSON.stringify([await order(), await live()]));
  // song slides can be rearranged too
  const songCards = '#sec-0 .slide-card';
  const n0 = (await page.$$(songCards)).length;
  await page.locator(`${songCards}[data-slide="2"]`).dragTo(page.locator(`${songCards}[data-slide="0"]`));
  await page.waitForTimeout(400);
  check('song slides can be rearranged', JSON.stringify(await page.evaluate(() => Store.data.playlists[0].items[0].slideOrder)) === '[2,0,1]' && n0 === 3,
    JSON.stringify(await page.evaluate(() => Store.data.playlists[0].items[0].slideOrder)));
  // move a whole item in the left list: the video above the song
  await page.locator('#present-items li[data-index="2"]').dragTo(page.locator('#present-items li[data-index="0"]'));
  await page.waitForTimeout(500);
  check('items can be moved in the left list', (await page.evaluate(() => Store.data.playlists[0].items.map((i) => i.id).join(''))) === 'cabde');
  check('…and what’s live follows its item', JSON.stringify(await live()) === '[2,2]', JSON.stringify(await live()));
  check('…the slides follow too', (await page.$eval('#sec-0 h2', (e) => e.textContent)) === 'Lesson Video');
  // the phone remote sees the new order
  const remoteOrder = await page.evaluate(async () => { const it = Store.data.playlists[0].items[1]; return (await NCApp._P.cache.get(it.id) || []).map((s) => s.label).join(','); });
  check('slide labels follow the new order', remoteOrder.startsWith('Chorus'), remoteOrder);
  await page.screenshot({ path: OUT + 'reorder-2-moved.png' });

  await browser.close();
  console.log('ERRORS:', errors.length ? errors.join(' ; ') : 'none');
  process.exit(errors.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });

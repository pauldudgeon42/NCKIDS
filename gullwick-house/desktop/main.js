// The Mac app: one window showing index.html. The game needs no internet and no other access to the computer.
const { app, BrowserWindow, Menu } = require('electron');
const path = require('path');
const smoke = process.argv.includes('--smoke-test');
let win;

function create() {
  win = new BrowserWindow({
    width: 1440, height: 900, minWidth: 720, minHeight: 540, backgroundColor: '#0d1517', title: 'Night at Gullwick House',
    icon: path.join(__dirname, '../build/icon.png'), webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false },
  });
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  win.webContents.on('will-navigate', e => e.preventDefault());
  win.on('closed', () => { win = null; });
  win.loadFile(path.join(__dirname, '../index.html'));
  if (smoke) selfCheck();
}

/* npm run smoke: opens the app, starts a case, checks the picture loads, then quits. */
function selfCheck() {
  const fail = why => { console.error('SMOKE TEST FAILED:', why); app.exit(1); };
  setTimeout(() => fail('took too long'), 45000);
  win.webContents.on('console-message', d => { if (d.level === 'error') fail(d.message); });
  win.webContents.once('did-finish-load', async () => {
    try {
      const r = await win.webContents.executeJavaScript(`(async () => {
        const wait = ms => new Promise(f => setTimeout(f, ms)), tap = q => document.querySelector(q).click();
        await wait(1500); tap('[data-a=new]'); await wait(800); tap('[data-a=begin]'); await wait(1200);
        document.querySelector('#spots [data-v=case]').click(); await wait(200);
        const im = document.querySelector('#scene img'); await document.fonts.load('20px Fell');
        return { clue: Game.S.known.includes('mark'), art: im.naturalWidth > 0, font: document.fonts.check('20px Fell'), saved: !!localStorage.getItem('gullwick.run3'), pictures: await Promise.all([Art.bust('tess'), Art.icon('gull')].map(h => { const i = new Image(); i.src = /src="([^"]+)/.exec(h)[1]; return i.decode().then(() => true, () => false); })).then(a => a.every(Boolean)) };
      })()`);
      if (Object.values(r).every(Boolean)) { console.log('SMOKE TEST PASSED', JSON.stringify(r)); app.exit(0); } else fail(JSON.stringify(r));
    } catch (err) { fail(err.stack); }
  });
}

app.setName('Night at Gullwick House');
if (!app.requestSingleInstanceLock()) app.quit();
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.whenReady().then(() => {
  Menu.setApplicationMenu(Menu.buildFromTemplate([
    ...(process.platform === 'darwin' ? [{ role: 'appMenu' }] : []),
    { role: 'editMenu' },
    { label: 'View', submenu: [{ role: 'togglefullscreen' }, { type: 'separator' }, { role: 'resetZoom' }, { role: 'zoomIn' }, { role: 'zoomOut' }] },
    { role: 'windowMenu' },
  ]));
  create();
  app.on('activate', () => { if (!BrowserWindow.getAllWindows().length) create(); });
});
app.on('window-all-closed', () => app.quit());

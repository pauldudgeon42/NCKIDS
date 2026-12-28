/* Checks the spelling of every line in the game against a British English dictionary, and looks for doubled words, stray spaces and American spellings.
   Needs the hunspell program with its en_GB dictionary. Run: node tests/spell-test.js */
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), ROOT = path.resolve(__dirname, '..');
/* Every string and template in a script, with the code inside ${...} taken out (strings inside that code are read too). */
function strings(src) {
  const out = []; let i = 0;
  const quoted = q => { let s = ''; i++; while (i < src.length && src[i] !== q) { if (src[i] === '\\') { s += src[i + 1] === 'n' ? ' ' : src[i + 1]; i += 2; } else if (q === '`' && src[i] === '$' && src[i + 1] === '{') { i += 2; code('}'); s += '\u0000'; } else s += src[i++]; } i++; out.push(s); };
  const code = end => { let depth = 0, last = ''; while (i < src.length) { const c = src[i]; if (c === end && !depth) { i++; return; } if (c === '{') depth++; if (c === '}') depth--; if ('"\'`'.includes(c)) { quoted(c); last = 'x'; continue; } if (c === '/' && src[i + 1] === '/') { while (i < src.length && src[i] !== '\n') i++; continue; } if (c === '/' && src[i + 1] === '*') { i = src.indexOf('*/', i) + 2; continue; }
    if (c === '/' && /[(,=:[!&|?{};>\s]/.test(last || ' ') && /[(,=:[!&|?{};>]\s*$/.test(src.slice(Math.max(0, i - 12), i))) { i++; let cls = false; while (src[i] !== '/' || cls) { if (src[i] === '\\') i++; else if (src[i] === '[') cls = true; else if (src[i] === ']') cls = false; i++; } i++; continue; } last = c; i++; } };
  code(''); return out;
}
const lines = [];
for (const f of ['data', 'case', 'game', 'puzzles']) for (const s of strings(fs.readFileSync(`${ROOT}/js/${f}.js`, 'utf8'))) {
  const t = s.replace(/<style[\s\S]*?<\/style>/g, '').replace(/(aria-label|title|placeholder|alt)="([^"]*)"/g, '>$2<').replace(/<\/?(?:b|i|em|span|u)\b[^<>]*>/g, '').replace(/<[^<>]*>/g, ' | ').replace(/&\w+;/g, ' ').replace(/[<>]/g, ' ').replace(/&nbsp;/g, ' ');
  if (/^[\w.$:|#\-\[\]="' \u0000]*$/.test(t) && !/[A-Za-z]{2,} [a-z]{2,}/.test(t)) continue;         // names of things in the code, not words on the screen
  lines.push([f, t]);
}
lines.push(['index', fs.readFileSync(ROOT + '/index.html', 'utf8').replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '').replace(/<[^>]*>/g, ' ')]);
const OK = new Set(`Arkwright Biscuit hatpin Brine Crane Dash Fairweather Fennick Gullwick Gullwicks Odette Pottle Quill Rory Sable Tess Thrupp Elmo Elmo’s`.split(' '));
const SHORT = /^(?:is|was|has|had|does|did|do|could|would|should|have|are|were|must|need|ca|wo)n't$|^(?:[a-z]+)'(?:s|ve|ll|re|d|m)$/i;
const words = [...new Set(lines.flatMap(([, t]) => t.replace(/\{o\w+\}|https?:\S+|\.\/\S+|(?:rgba|url)\([^)]*\)/g, ' ').replace(/[\u0000{}|]/g, ' ').replace(/’/g, "'").match(/[A-Za-zÀ-ÿ]+(?:'[a-z]+)?/g) || []))];
const bad = execFileSync('hunspell', ['-d', 'en_GB', '-l'], { input: words.map(w => SHORT.test(w) ? w.replace(/(?:n't|'\w+)$/, m => m === "n't" ? '' : '') : w).filter(w => !/^(ca|wo)$/i.test(w)).join('\n') }).toString().split('\n').filter(w => w && !OK.has(w) && !['Esc', 'svg'].includes(w));
const where = w => { const [f, t] = lines.find(([, t]) => t.replace(/’/g, "'").includes(w)); const i = t.replace(/’/g, "'").indexOf(w); return `${f}: …${t.slice(Math.max(0, i - 40), i + 40).replace(/\u0000/g, '_')}…`; };
const odd = lines.flatMap(([f, t]) => [[/\b([a-z]+) \1\b/i, 'said twice'], [/[a-z] {2,}[a-z]/i, 'two spaces'], [/ [,.;:!?](?!\.)/, 'space before a stop'], [/[a-z]'[a-z]/, 'straight apostrophe'], [/\b(color|favorite|gray|center|realize|theater|neighbor|honor)\b/i, 'American spelling'], [/—/, 'long dash']].flatMap(([r, n]) => { const m = r.exec(t); return m ? [`${n}: ${f}: …${t.slice(Math.max(0, m.index - 30), m.index + 40).replace(/\u0000/g, '_')}…`] : []; }));
for (const w of bad) console.log(w.padEnd(16), where(w)); for (const o of odd) console.log(o);
console.log(`${bad.length || odd.length ? 'LOOK' : 'ok  '} spelling: ${lines.length} pieces of text, ${words.length} different words, ${bad.length} not in the dictionary, ${odd.length} other oddities`); process.exit(bad.length || odd.length ? 1 : 0);

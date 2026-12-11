// Print the exercise book's reading page (#/exbook/read) to a PDF with headless Chrome.
// Usage: node tools/print_book.mjs <base-url> <out.pdf> [<folder for one PDF per family>]
// Start a throwaway server first (never on her real record), e.g.
//   python3 -m derive.web --data /tmp/somewhere --port 8791 --no-browser
import {spawn} from 'node:child_process';
import {writeFileSync, mkdtempSync, mkdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

const [,, base, out, each] = process.argv;
const sleep = ms => new Promise(r => setTimeout(r, ms));
// a fresh Chrome profile each time, so nothing from her own browser is involved
const profile = mkdtempSync(join(tmpdir(), 'derive-print-'));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', '--remote-debugging-port=9401', `--user-data-dir=${profile}`, '--no-first-run', '--window-size=1100,1400', 'about:blank'], {stdio: 'ignore'});
let target;
for (let i = 0; i < 40 && !target; i++) { try { target = (await (await fetch('http://127.0.0.1:9401/json')).json()).find(t => t.type === 'page'); } catch { /* not up yet */ } await sleep(250); }
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let seq = 0; const waiting = new Map();
ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } });
const send = (method, params = {}) => new Promise(r => { const id = ++seq; waiting.set(id, r); ws.send(JSON.stringify({id, method, params})); });
const evaluate = async expression => (await send('Runtime.evaluate', {expression, returnByValue: true})).result.result?.value;

await send('Page.enable');
// open one page of the app, wait until its families and maths are drawn, and print it to A4 with page numbers
async function print(hash, file) {
  await send('Page.navigate', {url: base + '/' + hash});
  for (let i = 0; i < 120; i++) { if (await evaluate("(document.querySelectorAll('.book-family').length > 0 || !!document.querySelector('.lesson')) && (!!document.querySelector('.katex') || !document.body.innerText.includes('$'))")) break; await sleep(250); }
  await evaluate("document.documentElement.dataset.theme = 'light'");   // light theme for paper
  await sleep(1200);
  // a family's lesson is one page; the app's full-height layout adds a blank second page, so print page 1 only
  const one = hash.startsWith('#/exbook/read/') && hash !== '#/exbook/read/lessons' && await evaluate("!!document.querySelector('.lesson')");
  const pdf = await send('Page.printToPDF', {...(one ? {pageRanges: '1'} : {}), printBackground: false, paperWidth: 8.27, paperHeight: 11.69, marginTop: 0.5, marginBottom: 0.5, marginLeft: 0.5, marginRight: 0.5,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span></div>'});
  const bytes = Buffer.from(pdf.result.data, 'base64');
  writeFileSync(file, bytes);
  return bytes;
}
const whole = await print('#/exbook/read', out);
console.log('wrote', out, Math.round(whole.length / 1024), 'KB');
if (each) {
  // one short PDF per family, read before starting it
  mkdirSync(each, {recursive: true});
  // every one-page lesson in one file, in the order she does the families
  const all = await print('#/exbook/read/lessons', join(each, 'all-lessons.pdf'));
  console.log('all lessons', (all.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length, 'pages');
  const fams = (await (await fetch(base + '/api/exbook')).json()).families.filter(f => !f.handed);
  for (const f of fams) {
    const bytes = await print('#/exbook/read/' + f.id, join(each, f.id + '.pdf'));
    const pages = (bytes.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
    console.log(f.id, pages, 'pages');
  }
}
ws.close(); chrome.kill();

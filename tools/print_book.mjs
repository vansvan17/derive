// Print the exercise book's reading page (#/exbook/read) to a PDF with headless Chrome.
// Usage: node tools/print_book.mjs <base-url> <out.pdf>
// Start a throwaway server first (never on her real record), e.g.
//   python3 -m derive.web --data /tmp/somewhere --port 8791 --no-browser
import {spawn} from 'node:child_process';
import {writeFileSync, mkdtempSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

const [,, base, out] = process.argv;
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
// light theme for paper, then open the book page and wait until its chapters and the maths are drawn
await send('Page.navigate', {url: base + '/#/exbook/read'});
for (let i = 0; i < 120; i++) { if (await evaluate("document.querySelectorAll('.book-chapter').length > 0 && !!document.querySelector('.katex')")) break; await sleep(250); }
await evaluate("document.documentElement.dataset.theme = 'light'");
await sleep(1500);
const pdf = await send('Page.printToPDF', {printBackground: false, paperWidth: 8.27, paperHeight: 11.69, marginTop: 0.5, marginBottom: 0.5, marginLeft: 0.5, marginRight: 0.5,
  displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span></div>'});
writeFileSync(out, Buffer.from(pdf.result.data, 'base64'));
console.log('wrote', out, Math.round(Buffer.from(pdf.result.data, 'base64').length / 1024), 'KB');
ws.close(); chrome.kill();

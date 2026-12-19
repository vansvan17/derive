/* Shell: start-up, navigation, and the helpers every page uses.
   Every number on screen comes from the local API. */
import katex from './vendor/math.js';
import {renderMap} from './map.js';
import {renderChain} from './chain.js';
import {renderSolve, renderProblem} from './problem.js';
import {renderMastery, renderSettings} from './record.js';
import {renderBio} from './bio.js';
import {renderContest} from './contest.js';
import {renderPuzzles} from './puzzles.js';
import {renderTasks, renderTask, renderPredictions, renderLadder, renderDrills} from './tasks.js';
import {renderTools, renderTool} from './tools.js';
import {renderCses} from './cses.js';
import {renderAdvanced} from './advanced.js';
import {renderAtlas} from './atlas.js';
import {renderToday, todayBanner} from './today.js';
import {renderBreaks, renderBreak} from './breaks.js';
import {renderNotebook} from './notebook.js';
import {renderRecognise} from './recognise.js';
import {renderSprint} from './sprint.js';
import {renderDiscover, renderDiscoverList} from './discover.js';
import {renderExbook, renderExFamily, renderExReview, renderExToday, renderExRead, renderSections, renderSection} from './exbook.js';
import {renderLabList, renderBench, renderGrid, renderIdentities} from './lab/lab.js';
import {renderRevise} from './revise.js';
import {renderSession, sittingStart, sittingPoke, sittingRepaint, sittingAdopt} from './session.js';

const state = {boot: null, token: 0, cleanups: [], root: null};

export const escape = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));

const ICONS = {
  map: '<circle cx="6" cy="7" r="2.2"/><circle cx="18" cy="6" r="2.2"/><circle cx="12" cy="17" r="2.2"/><path d="M8 7.5l8-1M7 9l4 6M17 8l-4 7"/>',
  chain: '<path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1"/>',
  target: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6" fill="currentColor"/>',
  chart: '<path d="M4 20V5M4 20h16"/><path d="M8 16l4-5 3 3 4-6"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
  menu: '<path d="M4 7h16M4 12h16M4 17h16"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  play: '<path d="M8 5l11 7-11 7z"/>',
  external: '<path d="M14 5h5v5M19 5l-8 8"/><path d="M11 6H6a1 1 0 00-1 1v11a1 1 0 001 1h11a1 1 0 001-1v-5"/>',
  star: '<path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>',
  box: '<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
  layers: '<path d="M12 4l8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4M4 16l8 4 8-4"/>',
  code: '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>',
  question: '<circle cx="12" cy="12" r="8.5"/><path d="M9.8 9.6a2.3 2.3 0 114 1.6c-.9.8-1.8 1.2-1.8 2.4"/><circle cx="12" cy="16.6" r=".6" fill="currentColor"/>',
  bulb: '<path d="M9.5 17.5h5M10.5 20.5h3"/><path d="M8.5 14.5a6 6 0 117 0c-.6.5-1 1.2-1 2h-5c0-.8-.4-1.5-1-2z"/>',
  bolt: '<path d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/>',
  peak: '<path d="M3 19l6-11 4 6 2.5-3.5L21 19z"/>',
  flag: '<path d="M6 21V4"/><path d="M6 4h11l-2 4 2 4H6"/>',
  eye: '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
  clock: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
  compass: '<circle cx="12" cy="12" r="8.5"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
  person: '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.6-3.8 3.4-6 7-6s6.4 2.2 7 6"/>',
  sliders: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
  lock: '<rect x="6" y="11" width="12" height="9" rx="2"/><path d="M9 11V8a3 3 0 016 0v3"/>',
  pulse: '<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>',
};
export const icon = name => ICONS[name] ? `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${ICONS[name]}</svg>` : '';
const EMBLEM = '<svg viewBox="0 0 40 40" fill="none" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#22365a"/><path d="M11 27c4-14 8-14 9-7s5 7 9-7" stroke="#dce7fc" stroke-width="2.2" stroke-linecap="round"/><circle cx="11" cy="27" r="2" fill="#8fb0ff"/><circle cx="29" cy="13" r="2" fill="#8fb0ff"/></svg>';

/* ---------- Text with maths ----------
   A small escaped Markdown renderer. $...$ and $$...$$ are typeset by the bundled KaTeX. */
// the minus sign KaTeX draws is U+2212; a normal hyphen is drawn instead so copying (also from the printed PDFs) gives '-'
const tex = (source, display) => { try { return katex.renderToString(source, {throwOnError: false, displayMode: display}).replace(/\u2212/g, '-'); } catch { return escape(source); } };
export function inline(source) {
  const held = [];
  const hold = html => { held.push(html); return `\u0000${held.length - 1}\u0000`; };
  let s = String(source ?? '').replace(/\$\$([\s\S]+?)\$\$/g, (_, m) => hold(tex(m, true))).replace(/\$([^$\n]+?)\$/g, (_, m) => hold(tex(m, false)));
  s = escape(s).replace(/`([^`]+)`/g, (_, c) => hold(`<code>${c}</code>`));
  s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
  return s.replace(/\u0000(\d+)\u0000/g, (_, n) => held[n]);
}
export function markdown(source) {
  // Fenced code (``` on its own line, with or without a language) is shown as it is written, line by line; the text
  // around it is laid out as usual. A fence left open runs to the end.
  const text = String(source ?? '').replace(/\r\n?/g, '\n');
  if (/^```/m.test(text)) {
    return `<div class="prose">${text.split(/^```[^\n]*$/m).map((piece, n) => n % 2 ? `<pre class="card-code">${escape(piece.replace(/^\n|\n$/g, ''))}</pre>` : piece.trim() ? markdownText(piece) : '').join('')}</div>`;
  }
  return `<div class="prose">${markdownText(text)}</div>`;
}

function markdownText(source) {
  const blocks = String(source).split(/\n{2,}/).filter(b => b.trim());
  return `${blocks.map(block => {
    const lines = block.split('\n');
    if (lines.every(l => /^\s*[-*]\s+/.test(l))) return `<ul>${lines.map(l => `<li>${inline(l.replace(/^\s*[-*]\s+/, ''))}</li>`).join('')}</ul>`;
    // Numbered steps: "1. ..." on consecutive lines. The first number is kept, so a list can carry on after a paragraph.
    if (lines.every(l => /^\s*\d+[.)]\s+/.test(l))) return `<ol start="${parseInt(lines[0], 10) || 1}">${lines.map(l => `<li>${inline(l.replace(/^\s*\d+[.)]\s+/, ''))}</li>`).join('')}</ol>`;
    // A table: rows of | cells |, with a |---| line under the head.
    if (lines.length >= 2 && lines.every(l => /^\s*\|.*\|\s*$/.test(l)) && /^\s*\|[\s:|-]+\|\s*$/.test(lines[1])) {
      const cells = l => l.trim().replace(/^\||\|$/g, '').split('|').map(c => inline(c.trim()));
      return `<table class="prose-table"><thead><tr>${cells(lines[0]).map(c => `<th>${c}</th>`).join('')}</tr></thead><tbody>${lines.slice(2).map(l => `<tr>${cells(l).map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
    }
    // A lead-in line followed by a list in the same block.
    const at = lines.findIndex(l => /^\s*([-*]|\d+[.)])\s+/.test(l));
    if (at > 0 && lines.slice(at).every(l => /^\s*[-*]\s+/.test(l))) return `<p>${inline(lines.slice(0, at).join(' '))}</p><ul>${lines.slice(at).map(l => `<li>${inline(l.replace(/^\s*[-*]\s+/, ''))}</li>`).join('')}</ul>`;
    if (at > 0 && lines.slice(at).every(l => /^\s*\d+[.)]\s+/.test(l))) return `<p>${inline(lines.slice(0, at).join(' '))}</p><ol>${lines.slice(at).map(l => `<li>${inline(l.replace(/^\s*\d+[.)]\s+/, ''))}</li>`).join('')}</ol>`;
    return `<p>${inline(lines.join(' '))}</p>`;
  }).join('')}`;
}

/* ---------- API ---------- */
async function request(path, {method = 'GET', body} = {}) {
  const headers = {Accept: 'application/json'};
  const init = {method, headers, cache: 'no-store'};
  if (method !== 'GET') {
    headers['Content-Type'] = 'application/json';
    headers['X-Derive-Token'] = state.boot?.csrf || '';
    init.body = JSON.stringify(body ?? {});
  }
  let response;
  try { response = await fetch('/api' + path, init); }
  catch { throw new Error('The app is not responding. Check that ./launch.sh is still running.'); }
  let data = null;
  try { data = await response.json(); } catch { /* handled below */ }
  return {response, data};
}
export async function api(path, options = {}) {
  let {response, data} = await request(path, options);
  // The write token changes when the app restarts; fetch the new one once and retry.
  if (response.status === 403 && options.method === 'POST' && !options.retried) {
    const fresh = await request('/bootstrap');
    if (fresh.response.ok && fresh.data.csrf !== state.boot?.csrf) { state.boot = fresh.data; return api(path, {...options, retried: true}); }
  }
  if (!response.ok) { const error = new Error(data?.error || `The request failed (${response.status}).`); error.status = response.status; throw error; }
  return data;
}
export const post = (path, body) => api(path, {method: 'POST', body}).then(result => { if (!path.startsWith('/session/')) sittingPoke(); return result; });

/* Background work (running code, grading a proof): poll until it is finished. */
export async function waitFor(job, alive = () => true) {
  for (;;) {
    const j = await api('/jobs/' + job);
    if (j.status === 'done' || j.status === 'error') return j;
    await new Promise(resolve => setTimeout(resolve, 400));
    if (!alive()) return null;
  }
}

/* ---------- Toasts and dialogs ---------- */
export function toast(message, type = 'info') {
  const node = document.createElement('div');
  node.className = `toast toast-${type === 'success' || type === 'error' ? type : 'info'}`;
  node.setAttribute('role', type === 'error' ? 'alert' : 'status');
  node.textContent = String(message || '').trim().slice(0, 400);
  document.getElementById('toasts').append(node);
  setTimeout(() => node.remove(), type === 'error' ? 8000 : 4500);
}
/* Resolves false on cancel; true, or the typed text when an input was asked for. */
export function dialog({title, body = '', html = '', confirm = 'Continue', cancel = 'Cancel', danger = false, input = null, wide = false, extra = ''}) {
  return new Promise(resolve => {
    const node = document.createElement('dialog');
    node.className = 'modal' + (wide ? ' modal-wide' : '');
    node.setAttribute('aria-labelledby', 'modal-title');
    node.innerHTML = `<form method="dialog"><div class="modal-body"><h2 id="modal-title">${escape(title)}</h2>${body ? `<p class="muted">${escape(body)}</p>` : ''}${html}${input ? `<label class="field">${escape(input.label)}<textarea name="value" rows="${input.rows || 3}" placeholder="${escape(input.placeholder || '')}">${escape(input.value || '')}</textarea></label>` : ''}${extra ? `<p><button type="button" class="btn btn-ghost btn-sm" data-extra>${escape(extra)}</button></p>` : ''}</div><div class="modal-actions">${cancel ? `<button type="button" class="btn btn-secondary" data-cancel>${escape(cancel)}</button>` : ''}<button type="submit" class="btn ${danger ? 'btn-danger' : 'btn-primary'}">${escape(confirm)}</button></div></form>`;
    document.body.append(node);
    let result = false;
    node.querySelector('form').addEventListener('submit', () => { result = input ? node.querySelector('textarea').value.trim() || true : true; });
    node.querySelector('[data-cancel]')?.addEventListener('click', () => node.close());
    node.querySelector('[data-extra]')?.addEventListener('click', () => { result = 'extra'; node.close(); });
    node.addEventListener('close', () => { node.remove(); resolve(result); });
    node.showModal();
  });
}

/* ---------- Shell ---------- */
export const MOD = /Mac|iPhone|iPad/.test(navigator.platform) ? '⌘' : 'Ctrl+';
/* The sidebar, in groups. Each entry: route, icon, label. */
const NAV = [
  ['', [['exbook', 'layers', 'Exercise book'], ['drills', 'code', 'Implementation'], ['solve', 'target', 'Solve'], ['contest', 'clock', 'Contest'], ['tools', 'box', 'Toolbox'], ['atlas', 'layers', 'Idea atlas'], ['bio', 'pulse', 'Bio'], ['settings', 'sliders', 'Settings']]],
  // everything else, folded away (she asked for less on screen); nothing is gone, each page is one click away
  ['More', [['today', 'flag', 'Today'], ['map', 'map', 'The map'], ['sprint', 'clock', 'Five-hour session'], ['session', 'person', 'Sit with a tutor'], ['lab', 'sliders', 'Lab'], ['derive', 'chain', 'Derive'], ['cses', 'layers', 'DP sets'], ['advanced', 'peak', 'Advanced'],
    ['sections', 'code', 'Coding chapters'], ['discover', 'compass', 'Discover'], ['code', 'code', 'Code'], ['puzzles', 'question', 'Puzzles'], ['think', 'bulb', 'Think it up'], ['break', 'bolt', 'Break it'], ['recognise', 'eye', 'Recognise'],
    ['predictions', 'compass', 'Predictions'], ['revise', 'star', 'Revise'], ['mastery', 'chart', 'What you can do']], 'fold'],
];
/* Which sidebar entry the address belongs to. A task page belongs to the page that lists it. */
const section = () => {
  const [name = '', id = ''] = location.hash.replace(/^#\/?/, '').split('/');
  if (name === 'task') return /^(t\d+|tr|tw)-/.test(id) ? 'think' : /^p\d+-/.test(id) ? 'predictions' : /^drill-/.test(id) ? 'drills' : 'code';
  if (name === '') return 'exbook';
  return name === 'chain' ? (id.startsWith('pat-') ? 'think' : 'derive') : name === 'problem' ? 'solve' : name === 'tool' || name === 'notebook' ? 'tools' : name === 'section' ? 'sections' : name;
};
function paintNav() {
  const host = document.querySelector('[data-nav-host]');
  if (!host) return;
  const here = section(), c = state.boot?.counts;
  const stars = state.boot?.stars ? Object.keys(state.boot.stars).length : 0;
  const keep = host.scrollTop;
  const link = ([name, glyph, label]) => `<a class="nav-link" href="#/${name}" ${name === here ? 'aria-current="page"' : ''}>${icon(glyph)}<span>${label}</span>${name === 'revise' && stars ? `<span class="nav-count">${stars}</span>` : ''}${name === 'today' && state.boot?.training && state.boot.training.total > state.boot.training.done ? `<span class="nav-count">${state.boot.training.total - state.boot.training.done}</span>` : ''}</a>`;
  // a folded group opens by itself when the page shown is inside it; otherwise it stays as she left it
  const openMore = (() => { try { return localStorage.getItem('derive-more-open') === '1'; } catch { return false; } })();
  host.innerHTML = NAV.map(([title, items, fold]) => fold
    ? `<details class="nav-group nav-more" ${openMore || items.some(([name]) => name === here) ? 'open' : ''}><summary class="nav-label">${title}</summary>${items.map(link).join('')}</details>`
    : `<div class="nav-group">${title ? `<p class="nav-label">${title}</p>` : ''}${items.map(link).join('')}</div>`).join('');
  // only her own click on "More" is remembered (opening by itself for a page inside it is not)
  host.querySelector('.nav-more > summary')?.addEventListener('click', ev => { const open = !ev.target.parentElement.open; try { localStorage.setItem('derive-more-open', open ? '1' : '0'); } catch { /* not remembered */ } });
  host.scrollTop = keep;
  const count = document.querySelector('[data-side-count]');
  if (count) count.innerHTML = c ? `${c.derived} of ${c.chains} chains derived<br>${c.cold} cold solves · working at ${state.boot.band.band}` : '';
}
export function applyTheme(theme) {
  const actual = theme === 'system' || !theme ? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light') : theme;
  document.documentElement.dataset.theme = actual;
  // The switch says what a click will do, so it reads "Dark mode" while the page is light.
  document.querySelectorAll('[data-theme-toggle]').forEach(b => { b.textContent = actual === 'dark' ? '☀ Light mode' : '☾ Dark mode'; b.setAttribute('aria-label', actual === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'); });
}
/* One click, from any page: flip between light and dark and remember it. */
async function toggleTheme() {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(next);
  if (state.boot) state.boot.settings.theme = next;
  try { await post('/settings', {theme: next}); } catch (error) { toast('The theme was switched but could not be saved: ' + error.message, 'error'); }
}
function buildShell() {
  const app = document.getElementById('app');
  app.innerHTML = `<div class="shell">
    <header class="topbar"><button class="menu-btn" type="button" data-menu aria-label="Open navigation" aria-expanded="false" aria-controls="sidebar">${icon('menu')}</button><a class="brand" href="#/">${EMBLEM}<span class="brand-name">derive</span></a><span class="spacer"></span><button class="theme-toggle theme-toggle-top" type="button" data-theme-toggle></button></header>
    <aside class="sidebar" id="sidebar" aria-label="Navigation">
      <button class="side-toggle" type="button" data-side-toggle></button>
      <a class="brand" href="#/">${EMBLEM}<span><span class="brand-name">derive</span><span class="brand-sub">nothing is told, only asked</span></span></a>
      <nav data-nav-host aria-label="Sections"></nav>
      <div class="sidebar-foot"><p class="sidebar-count" data-side-count></p><button class="theme-toggle" type="button" data-theme-toggle></button></div>
    </aside>
    <div class="scrim" data-scrim></div>
    <main class="main" id="main-content" tabindex="-1"><div class="sitting" data-sitting hidden></div><div class="main-inner" data-root></div></main>
  </div>`;
  const shell = app.querySelector('.shell'), menu = app.querySelector('[data-menu]');
  app.querySelectorAll('[data-theme-toggle]').forEach(b => b.addEventListener('click', toggleTheme));
  applyTheme(document.documentElement.dataset.theme || state.boot?.settings?.theme);       // gives the switch its label
  sittingStart({state, ctx, api, escape, toast, dialog, navigate});
  // The sidebar can be folded down to a thin strip to give the page the full width; remembered in this browser.
  const SIDE = 'derive-sidebar-hidden', fold = app.querySelector('[data-side-toggle]');
  const setHidden = (hidden, keep = true) => {
    shell.classList.toggle('side-hidden', hidden);
    fold.textContent = hidden ? '»' : '«';
    fold.title = `${hidden ? 'Show' : 'Hide'} the sidebar (${MOD}\\)`; fold.setAttribute('aria-label', hidden ? 'Show the sidebar' : 'Hide the sidebar'); fold.setAttribute('aria-expanded', String(!hidden));
    if (keep) { try { localStorage.setItem(SIDE, hidden ? '1' : '0'); } catch { /* the choice just does not persist */ } window.dispatchEvent(new Event('resize')); }
  };
  let hiddenAtStart = false; try { hiddenAtStart = localStorage.getItem(SIDE) === '1'; } catch { /* shown */ }
  setHidden(hiddenAtStart, false);
  fold.addEventListener('click', () => setHidden(!shell.classList.contains('side-hidden')));
  document.addEventListener('keydown', event => { if ((event.metaKey || event.ctrlKey) && !event.altKey && event.key === '\\') { event.preventDefault(); setHidden(!shell.classList.contains('side-hidden')); } });
  const setOpen = open => { shell.classList.toggle('nav-open', open); menu.setAttribute('aria-expanded', String(open)); };
  menu.addEventListener('click', () => setOpen(!shell.classList.contains('nav-open')));
  app.querySelector('[data-scrim]').addEventListener('click', () => setOpen(false));
  app.querySelector('.sidebar').addEventListener('click', event => { if (event.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') setOpen(false); });
}

/* ---------- What every page is handed ---------- */
let build = null;
async function sync() {
  state.boot = await api('/bootstrap');
  // The pages were updated since this tab loaded them: load the new ones, once, before showing anything stale.
  if (build && state.boot.build && state.boot.build !== build) { location.reload(); await new Promise(() => {}); }
  build = state.boot.build || build;
  paintNav(); sittingAdopt(state.boot.session); return state.boot;
}
function navigate(hash) { const target = hash.startsWith('#') ? hash : '#' + hash; if (location.hash === target) route(); else location.hash = target; }
/* ---------- Stars ----------
   Any page can drop in star(kind, ref). Pages rebuild their HTML often, so one listener on the document serves every button. */
export const star = (kind, ref) => { const key = kind + ':' + ref, on = state.boot?.stars && key in state.boot.stars;
  return `<button class="star-btn ${on ? 'is-on' : ''}" type="button" data-star="${escape(key)}" aria-pressed="${on ? 'true' : 'false'}" title="${on ? 'Starred for revision: click to remove' : 'Star for revision'}" aria-label="Star for revision">${icon('star')}</button>`; };
document.addEventListener('click', async event => {
  const button = event.target.closest?.('[data-star]');
  if (!button) return;
  event.preventDefault();                          // a star inside a fold-out heading must not fold it
  const key = button.dataset.star, cut = key.indexOf(':');
  // Starring asks for a note to yourself; a star that is already on opens its note for editing, with a way to remove it.
  const has = state.boot?.stars && key in state.boot.stars;
  const answer = await dialog({title: has ? 'Starred for revision' : 'Star for revision', confirm: has ? 'Save the note' : 'Star it', extra: has ? 'Remove the star' : '',
    input: {label: 'A note to yourself (optional)', rows: 4, value: has ? state.boot.stars[key] : '', placeholder: 'e.g. Missed that only the parity matters. Try small cases first next time.'}});
  if (answer === false) return;
  const taken = answer === 'extra' ? false : true, note = typeof answer === 'string' && answer !== 'extra' ? answer : '';
  try {
    const r = await post('/star', {kind: key.slice(0, cut), ref: key.slice(cut + 1), on: taken, note});
    if (state.boot) state.boot.stars = r.stars;
    document.querySelectorAll('[data-star]').forEach(b => { if (b.dataset.star !== key) return; b.classList.toggle('is-on', r.on); b.setAttribute('aria-pressed', r.on ? 'true' : 'false'); b.title = r.on ? 'Starred for revision: click to remove' : 'Star for revision'; });
    paintNav();
    toast(!r.on ? 'Star removed.' : has ? 'Note saved.' : 'Starred. It is on the Revise page.');
    document.dispatchEvent(new CustomEvent('derive-star'));
  } catch (error) { toast(error.message, 'error'); }
});

const ctx = {
  get root() { return state.root; },
  get boot() { return state.boot; },
  api, post, waitFor, escape, icon, inline, markdown, toast, dialog, navigate, sync, star,
  onCleanup: fn => state.cleanups.push(fn),
  get stars() { return state.boot?.stars || {}; },        // what she has starred, as "kind:ref" -> note
};

async function route() {
  const token = ++state.token;
  for (const fn of state.cleanups.splice(0)) { try { fn(); } catch { /* a page's cleanup must never block navigation */ } }
  const [name = '', ...rest] = location.hash.replace(/^#\/?/, '').split('/').map(part => { try { return decodeURIComponent(part); } catch { return part; } });
  // Each visit paints into a fresh node, so a slow earlier page cannot overwrite this one.
  const root = document.createElement('div');
  root.className = 'main-inner';
  root.setAttribute('data-root', '');
  root.innerHTML = '<div class="loading-block" role="status"><span class="spinner"></span>Opening…</div>';
  document.querySelector('[data-root]').replaceWith(root);
  state.root = root;
  paintNav();
  sittingRepaint();
  window.scrollTo(0, 0);
  try {
    await sync();
    if (token !== state.token) return;
    if (name === '') await renderExbook(ctx);                    // home: the exercise book, where she works
    else if (name === 'map') { await renderMap(ctx); todayBanner(ctx, state.boot.training); }
    else if (name === 'today') await renderToday(ctx);
    else if (name === 'derive') {
      // "Derive" goes to the chain in progress, or the next one that is open.
      if (state.boot.next_chain) return navigate('#/chain/' + state.boot.next_chain);
      await renderMap(ctx, {notice: 'Every chain written so far is derived. More are on the way; the problems are waiting.'});
    }
    else if (name === 'chain' && rest[0]) await renderChain(ctx, rest[0]);
    else if (name === 'solve') await renderSolve(ctx);
    else if (name === 'problem' && rest[0]) await renderProblem(ctx, rest[0]);
    else if (name === 'puzzles') await renderPuzzles(ctx, rest[0] || '');
    else if (name === 'tools') await renderTools(ctx);
    else if (name === 'notebook') await renderNotebook(ctx);
    else if (name === 'recognise') await renderRecognise(ctx);
    else if (name === 'sprint') await renderSprint(ctx);
    else if (name === 'sections') await renderSections(ctx);
    else if (name === 'section' && rest[0]) await renderSection(ctx, rest[0]);
    else if (name === 'exbook') await (rest[0] === 'review' ? renderExReview(ctx) : rest[0] === 'today' ? renderExToday(ctx, rest[1] || null) : rest[0] === 'read' ? renderExRead(ctx, rest[1] || null) : rest[0] ? renderExFamily(ctx, rest[0], rest[1] || null) : renderExbook(ctx));
    else if (name === 'lab') await (rest[0] === 'bench' ? renderBench(ctx, rest[1]) : rest[0] === 'grid' ? renderGrid(ctx, rest[1]) : rest[0] === 'identities' ? renderIdentities(ctx, rest[1]) : renderLabList(ctx));
    else if (name === 'discover') await (rest[0] ? renderDiscover(ctx, rest[0], rest[1] === 's' ? '#/sprint' : null) : renderDiscoverList(ctx));
    else if (name === 'cses') await renderCses(ctx);
    else if (name === 'advanced') await renderAdvanced(ctx);
    else if (name === 'atlas') await renderAtlas(ctx, rest[0] || '');
    else if (name === 'tool' && rest[0]) await renderTool(ctx, rest[0]);
    else if (name === 'code') await renderTasks(ctx);
    else if (name === 'predictions') await renderPredictions(ctx);
    else if (name === 'drills') await renderDrills(ctx);
    else if (name === 'think') await renderLadder(ctx);
    else if (name === 'task' && rest[0]) await renderTask(ctx, rest[0]);
    else if (name === 'break') await (rest[0] ? renderBreak(ctx, rest[0]) : renderBreaks(ctx));
    else if (name === 'contest') await renderContest(ctx);
    else if (name === 'revise') await renderRevise(ctx);
    else if (name === 'session') await renderSession(ctx);
    else if (name === 'mastery') await renderMastery(ctx);
    else if (name === 'bio') await renderBio(ctx);
    else if (name === 'settings') await renderSettings(ctx);
    else root.innerHTML = '<section class="surface empty-state"><h1>Nothing lives at this address</h1><a class="btn btn-primary" href="#/">Back to the exercise book</a></section>';
  } catch (error) {
    if (token !== state.token) return;
    root.innerHTML = `<section class="surface"><h1>This page needs another try</h1><p class="inline-error" role="alert">${escape(error.message)}</p><p style="margin-top:1rem"><button class="btn btn-primary" data-retry>Try again</button> <a class="btn btn-secondary" href="#/">The exercise book</a></p></section>`;
    root.querySelector('[data-retry]').addEventListener('click', route);
  }
  if (token === state.token) document.title = (root.querySelector('h1')?.textContent?.trim() || 'The map') + ' · derive';
}

async function boot() {
  try { state.boot = await api('/bootstrap'); }
  catch (error) {
    document.getElementById('app').innerHTML = `<div class="boot-state"><p class="inline-error" role="alert">${escape(error.message)}</p><button class="btn btn-primary" data-reload>Reload</button></div>`;
    document.querySelector('[data-reload]').addEventListener('click', () => location.reload());
    return;
  }
  applyTheme(state.boot.settings.theme);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => applyTheme(state.boot.settings.theme));
  buildShell();
  document.querySelector('.skip-link')?.addEventListener('click', event => { event.preventDefault(); document.getElementById('main-content')?.focus(); });
  window.addEventListener('hashchange', route);
  await route();
}
boot();

// Copying from the app gives text you can paste into code or an answer box: each piece of typeset maths becomes the
// numbers and symbols as you would type them (from its source), never the hidden one-symbol-per-line copy, and every
// minus sign or long dash becomes a normal hyphen.
const TEX_WORDS = [[/\\bmod/g, ' mod '], [/\\pmod\{([^}]*)\}/g, ' (mod $1)'], [/\\cdot|\\times/g, '*'], [/\\le(q)?/g, '<='], [/\\ge(q)?/g, '>='],
  [/\\ne(q)?/g, '!='], [/\\[lc]?dots/g, '...'], [/\\[,;:! ]/g, ' '], [/\\(left|right)/g, ''], [/\\text\{([^}]*)\}/g, '$1'], [/\\[a-zA-Z]+/g, m => m.slice(1)], [/[{}]/g, '']];
export function plainCopy(fragment) {
  const box = document.createElement('div');
  box.appendChild(fragment);
  box.querySelectorAll('.katex').forEach(k => {
    const source = k.querySelector('annotation')?.textContent;
    k.replaceWith(source != null ? TEX_WORDS.reduce((t, [a, b]) => t.replace(a, b), source).replace(/\s+/g, ' ').trim() : (k.querySelector('.katex-html')?.textContent || ''));
  });
  box.querySelectorAll('.katex-mathml').forEach(m => m.remove());          // half a formula selected: keep only what is drawn
  box.querySelectorAll('br').forEach(b => b.replaceWith('\n'));
  box.querySelectorAll('p, li, div, h1, h2, h3, h4, tr, pre, blockquote').forEach(b => b.append('\n'));
  return box.textContent.replace(/[−–—‐‑‒]/g, '-').replace(/\n{3,}/g, '\n\n').trim();
}
document.addEventListener('copy', ev => {
  const sel = window.getSelection();
  if (!sel || !sel.rangeCount || !ev.clipboardData) return;
  const target = ev.target instanceof Element ? ev.target : ev.target?.parentElement;
  if (target?.closest('input, textarea, .cm-editor')) return;          // copying inside a box or the code editor stays as it is
  const frag = document.createDocumentFragment();
  for (let i = 0; i < sel.rangeCount; i++) frag.appendChild(sel.getRangeAt(i).cloneContents());
  ev.clipboardData.setData('text/plain', plainCopy(frag));
  ev.preventDefault();
});

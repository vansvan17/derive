/* Implement tasks: a statement that names no technique (hints only on request), real code in the editor, judged on this computer
   against generated tests with a time limit. */
import {makeEditor} from './problem.js';
import {sideButton, wireSplit} from './split.js';
const MOD = /Mac|iPhone|iPad/.test(navigator.platform) ? '⌘' : 'Ctrl+';

/* A task can rest on a chain she has not derived or a Toolbox page she has not done. Say so, with links; say nothing once she has them.
   A chain that is not derived is never named, only its area. */
function basisLinks(basis, e) {
  return basis.map(b => b.kind === 'chain' ? `<a href="#/chain/${e(b.id)}">a chain in ${e(b.area)}</a>` : `<a href="#/tool/${e(b.id)}">${e(b.title)}</a> in the Toolbox`).join(', ');
}
/* For a prediction: where its topic is taught, folded away so that the topic is not given until she asks for it. */
function behindFold(behind, e) {
  if (!(behind || []).length) return '';
  return `<details class="after-set behind-fold"><summary>Cannot solve it? See what it rests on (this gives away the topic)</summary><p class="muted small">Work through these, then come back to the problem.</p><ul class="plain-list">${behind.map(b => b.kind === 'tool'
    ? `<li><a href="#/tool/${e(b.id)}">${e(b.title)}</a> <span class="muted small">· Toolbox page</span></li>`
    : `<li><a href="#/chain/${e(b.id)}">${b.name ? e(b.name) : `A chain in ${e(b.area)}`}</a> <span class="muted small">· ${b.name ? 'derived, revise it' : 'a chain of questions, not derived yet'}</span></li>`).join('')}</ul></details>`;
}

/* One row of a task list: a numbered ring that turns into a tick when the task is accepted, the title, and what is known about it.
   The whole row is the link; links inside the note stay clickable. */
function taskRow(t, k, e, note = '') {
  const mark = t.solved ? `<span class="row-mark is-done" title="Accepted"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span class="sr-only">Accepted</span></span>` : `<span class="row-mark${t.tries ? ' is-tried' : ''}">${k}</span>`;
  const state = t.solved ? '' : t.tries ? `<span class="row-state">${e(t.last)} · ${t.tries} ${t.tries === 1 ? 'try' : 'tries'}</span>` : '';
  return `<li class="row">${mark}<a class="row-title" href="#/task/${e(t.id)}">${e(String(t.title).replace(/^(\d+|[A-Z])\.\s+/, ''))}</a>${note ? `<span class="row-note">${note}</span>` : ''}${state}</li>`;
}
/* The heading of one group of tasks, with how many are accepted and a thin bar. */
function groupHead(title, about, list, e) {
  const done = list.filter(t => t.solved).length;
  return `<div class="group-head"><div><h2>${e(title)}</h2>${about ? `<p class="muted small">${e(about)}</p>` : ''}</div><div class="group-count" aria-label="${done} of ${list.length} accepted"><span>${done} / ${list.length}</span><div class="meter"><span style="width:${list.length ? Math.round(100 * done / list.length) : 0}%"></span></div></div></div>`;
}

function basisNote(basis, e) {
  if (!basis || !basis.length) return '';
  const chains = basis.filter(b => b.kind === 'chain'), tools = basis.filter(b => b.kind === 'tool');
  return `<aside class="basis-note" role="note">${chains.length ? `<p>Based on ${chains.length === 1 ? 'a concept' : 'concepts'} you have not derived yet: ${basisLinks(chains, e)}.</p>` : ''}${tools.length ? `<p>Goes with a Toolbox page you have not done yet: ${basisLinks(tools, e)}.</p>` : ''}</aside>`;
}

export async function renderTasks(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/tasks');
  if (ctx.root !== root) return;
  page.tasks = page.tasks.filter(t => !OWN_PAGE.includes(t.track) && !isDrill(t.track));          // those have their own pages
  page.tracks = page.tracks.filter(t => !OWN_PAGE.includes(t.id) && !isDrill(t.id));
  const done = page.tasks.filter(t => t.solved).length;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Write it</p><h1>Code</h1><p class="muted">Short tasks where you write the program yourself. No topic is given; the tests include inputs large enough that the first loop you think of is too slow. ${done} of ${page.tasks.length} accepted.</p></div></header>
    ${page.tracks.map(track => { const mine = page.tasks.filter(t => t.track === track.id); return mine.length ? `<section class="surface">${groupHead(track.title, track.about, mine, e)}
      <ol class="rows">${mine.map((t, k) => taskRow(t, k + 1, e, t.basis.length ? `rests on ${basisLinks(t.basis, e)}` : '')).join('')}</ol></section>` : ''; }).join('')}`;
}

const OWN_PAGE = ['predictions', 'ladder', 'transfer', 'twist'];
const isDrill = track => String(track).startsWith('drill-');
const clockText = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
/* Times are kept in the record (drill_runs). Those of before that were kept in this browser only; they are still shown until a new one exists. */
const oldDrillTimes = id => { try { return JSON.parse(localStorage.getItem('drill-times:' + id) || '[]'); } catch { return []; } };
const DRILL_STATE = {tried: ['badge-warning', 'Not accepted yet'], again: ['badge-primary', 'Write it again'], later: ['', 'Again another day'], learnt: ['badge-success', 'Learnt']};
const DRILL_WHY = {tried: 'You started this one and it is not accepted yet.', again: 'Accepted before, not learnt yet: write it once more from an empty editor.', new: 'A new one.'};
/* A link to a drill; a repeat is marked so that the click empties the editor first (the accepted program is kept on the server). */
const drillLink = (d, label, cls) => `<a class="btn ${cls}" href="#/task/${d.id}" ${d.state === 'again' ? `data-again="${d.id}"` : ''}>${label}</a>`;
function wireAgain(ctx, host) {
  host.querySelectorAll('[data-again]').forEach(a => a.addEventListener('click', async event => {
    event.preventDefault();
    try { await ctx.post('/drill/again', {id: a.dataset.again}); location.hash = '#/task/' + a.dataset.again; } catch (error) { ctx.toast(error.message, 'error'); }
  }));
}

/* Implementation drills: the idea is given, only the code is trained. What to do next, then every drill topic by topic. */
export async function renderDrills(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const [page, progress] = await Promise.all([api('/tasks'), api('/drills')]);
  if (ctx.root !== root) return;
  const mine = page.tasks.filter(t => isDrill(t.track)), of = t => progress.drills[t.id];
  const count = state => mine.filter(t => of(t).state === state).length;
  const next = progress.next;
  const note = t => {
    const d = of(t), times = d.times.length ? d.times : oldDrillTimes(t.id).slice(-3), [cls, label] = DRILL_STATE[d.state] || [];
    return `${e(t.level || '')} · target ${t.target} min${times.length ? ' · yours ' + times.map(clockText).join(', ') : ''}${t.level === 'pattern' && d.days && d.state !== 'learnt' ? ` · ${d.days} of ${d.need} days` : ''}${label ? ` <span class="badge ${cls}">${label}</span>` : ''}`;
  };
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Type it fast and right</p><h1>Implementation</h1><p class="muted">The idea is written in each statement. The job is only the code: a clock starts when you open a drill and stops at the first accept. A pattern is learnt when you are under its target on three practice days in a row, a handover when you are under it once; until then it comes back on another day.</p></div></header>
    <section class="surface"><div class="group-head"><div><h2>${next ? `Next: ${e(next.title)}` : 'Nothing left for today'}</h2><p class="muted small">${next ? `${DRILL_WHY[next.state]} ${e(next.level)} · target ${next.target} min` : 'The repeats come back tomorrow.'}</p></div>${next ? drillLink(next, 'Start', 'btn-primary') : ''}</div>
      <p class="muted small">${mine.filter(t => t.solved).length} of ${mine.length} accepted · ${count('learnt')} learnt · ${count('again')} to write again · ${count('tried')} not accepted yet</p></section>
    ${page.tracks.filter(t => isDrill(t.id)).map(track => { const here = mine.filter(t => t.track === track.id); return here.length ? `<section class="surface">${groupHead(track.title.replace(/^Drills: /, '').replace(/^./, c => c.toUpperCase()), track.about, here, e)}
      <ol class="rows">${here.map((t, k) => taskRow(t, k + 1, e, note(t))).join('')}</ol></section>` : ''; }).join('')}`;
  wireAgain(ctx, root);
}
const RUNGS = ['', 'One observation', 'Look twice', 'Find the pattern, then explain it', 'Two steps', 'Genuinely hard'];

/* Think it up: problems that no named technique solves, in rungs from easy to hard. Nothing is locked. */
export async function renderLadder(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/tasks');
  if (ctx.root !== root) return;
  const mine = page.tasks.filter(t => t.track === 'ladder');
  const rungs = [...new Set(mine.map(t => t.rung))].sort((a, b) => a - b);
  const done = mine.filter(t => t.solved).length;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Come up with it yourself</p><h1>Think it up</h1><p class="muted">No named technique solves these. Each one gives way to an observation you find yourself, and the program is short once you have it. The rungs go from easy to genuinely hard; nothing is locked, but starting at the bottom is the point. ${done} of ${mine.length} accepted.</p></div></header>
    <section class="surface attack"><h2>How to attack one</h2><ol><li>Work out the answer for the smallest cases by hand and write the answers in a row.</li><li>Look for a pattern, or for something a move can never change, or for a choice that is forced.</li><li>Guess a rule, test it on one more small case, then ask why it is true.</li><li>Stay with it for a while before opening a hint. The first hint is always a nudge towards small cases, not the idea.</li></ol></section>
    ${(page.patterns || []).length ? `<section class="surface">${groupHead('Ways of thinking', 'One at a time: a short chain of questions walks you into a way of attacking problems, on a fresh example, and names it at the end. Then a few problems to use it on. More of these are on the way.', [], e).replace(/<div class="group-count"[\s\S]*?<\/div><\/div>/, '')}
      ${page.patterns.map((p, k) => { const use = page.tasks.filter(t => t.pattern === p.id); return `<ol class="rows"><li class="row"><span class="row-mark${p.derived ? ' is-done' : p.started ? ' is-tried' : ''}">${p.derived ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>' : k + 1}</span><a class="row-title" href="#/chain/${e(p.id)}">${p.derived ? e(p.name) : `A way of thinking, not named yet`}</a><span class="row-note">${p.derived ? 'worked through' : `${p.steps} questions${p.started ? ', started' : ''}`}</span></li></ol>
        ${use.length ? `<p class="muted small use-head">Then use it on these (same way of thinking, different surface):</p><ol class="rows use-rows">${use.map((t, j) => taskRow(t, j + 1, e)).join('')}</ol>` : ''}`; }).join('')}</section>` : ''}
    ${rungs.map(r => { const here = mine.filter(t => t.rung === r); return `<section class="surface">${groupHead(`Rung ${r} · ${RUNGS[r] || ''}`, '', here, e)}
      <ol class="rows">${here.map((t, k) => taskRow(t, k + 1, e)).join('')}</ol></section>`; }).join('')}
    ${(() => { const tw = page.tasks.filter(t => t.track === 'twist'); return tw.length ? `<section class="surface">${groupHead('Twists: the obvious way is blocked', 'Each of these has a familiar task with one rule added that forbids the natural approach. The work is finding the way round. Each one shows how it could have been found once you are through it.', tw, e)}
      <ol class="rows">${tw.map((t, k) => taskRow(t, k + 1, e)).join('')}</ol></section>` : ''; })()}`;
}

/* Predictions: original problems written for this course in the style of a regional, kept apart from the real ones. */
export async function renderPredictions(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/tasks');
  if (ctx.root !== root) return;
  const mine = page.tasks.filter(t => t.track === 'predictions');
  const sets = [...new Set(mine.map(t => t.id.split('-')[0]))];
  const done = mine.filter(t => t.solved).length;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">This they can ask</p><h1>Predictions</h1><p class="muted">Original problems written the way a setter for an Indian ICPC regional might write them. They are guesses at the style and the topics, not real or leaked problems, and nobody knows what will actually be asked. No topic is shown; the judge runs on this computer. ${done} of ${mine.length} accepted.</p></div></header>
    ${sets.map((set, k) => { const here = mine.filter(t => t.id.startsWith(set + '-')); return `<section class="surface">${groupHead(`Set ${k + 1}`, 'Ordered roughly from easiest to hardest, like a real problem set. Treat it as a mock: read all of them first, then pick.', here, e)}
      <ol class="rows">${here.map((t, j) => taskRow(t, String.fromCharCode(65 + j), e, e(t.level || ''))).join('')}</ol></section>`; }).join('')}`;
}

/* The whole task (statement, editor, run, judge) inside any host element. Used by the task page and by code steps of a chain. */
export async function mountTask(ctx, host, id, {onAccepted = null, heading = true, before = '', after = '', hints = true} = {}) {
  const {api, post, waitFor, escape: e, markdown, inline, toast} = ctx;
  const root = ctx.root, alive = () => ctx.root === root && host.isConnected;
  let task = await api('/task/' + encodeURIComponent(id));
  // The server picks the language: the one she last wrote this task in, else Python where it fits the time limit (see Settings).
  let language = task.opens_in || ctx.boot.settings.language || 'cpp';
  let files = (await api(`/code/${encodeURIComponent(id)}?language=${language}`)).files;
  if (!alive()) return;
  let busy = false, saveTimer = null;
  const box = (title, text) => `<div class="io-box"><h4>${e(title)}</h4><pre>${e(text)}</pre></div>`;
  host.innerHTML = `${heading ? `<header class="page-head"><div><p class="eyebrow">${task.track === 'predictions' ? '<a href="#/predictions">Predictions</a>' : task.track === 'ladder' ? `<a href="#/think">Think it up</a> · rung ${e(task.rung)}` : task.track === 'transfer' ? '<a href="#/think">Think it up</a> · using a pattern' : task.track === 'twist' ? '<a href="#/think">Think it up</a> · a twist' : task.track === 'section' ? '<a href="#/sections">Coding chapters</a>' : isDrill(task.track) ? `<a href="#/drills">Implementation</a> · target ${task.target} min · <span data-drill-clock>0:00</span>` : '<a href="#/code">Code</a>'} · time limit ${task.seconds} s (C++)</p><h1>${e(task.title)} ${ctx.star('task', task.id)}</h1></div><div data-status></div></header>${basisNote(task.basis, e)}${behindFold(task.behind, e)}` : `<p class="muted small">Time limit ${task.seconds} s (C++). <span data-status></span></p>`}
    <div class="split" data-split><div class="split-pane split-text">${before}<section class="surface reading task-statement">${markdown(task.statement)}
      <h3>Example${task.samples.length > 1 ? 's' : ''}</h3>${task.samples.map(s => `<div class="io-grid">${box(task.interactive ? 'Hidden from your program' : 'Input', s[0])}${box(task.interactive ? 'One possible exchange' : 'Output', s[1])}</div>`).join('')}${task.interactive ? '<p class="muted small">This task is interactive: your program and the judge take turns. In the exchange, lines marked <code>you &gt;</code> are printed by your program; the other lines are what the judge sends back. Flush after every line you print.</p>' : '<p class="muted small task-cph"><button class="btn btn-ghost btn-sm" type="button" data-cph title="Needs VS Code open with the Competitive Programming Helper extension">Send to CPH</button> Opens this task in VS Code with the examples as test cases.</p>'}</section>${hints ? '<section class="surface task-hints" data-hints aria-live="polite"></section>' : ''}<div data-found aria-live="polite"></div>${heading && task.has_reference ? '<div data-code-first></div>' : !heading && (task.has_gaps || task.has_outline) ? '<div data-code-steps></div>' : ''}${after}</div>
    <div class="split-pane split-code"><section class="surface editor-card" aria-label="Code"><div class="editor-bar"><span class="muted small" data-save role="status">Saved</span><div class="editor-meta"><button class="btn btn-ghost btn-sm" type="button" data-reset-code title="Put the starting template back">Reset code</button>${sideButton()}<label><span class="sr-only">Language</span><select data-language><option value="cpp" ${language === 'cpp' ? 'selected' : ''}>C++20</option><option value="python" ${language === 'python' ? 'selected' : ''}>Python</option></select></label></div></div>
      <div class="editor-host" data-editor></div>
      <label class="field">${task.interactive ? 'Hidden input for a trial run (the judge keeps it; your program does not read it)' : 'Your own input'}<textarea data-input rows="3" spellcheck="false">${e(task.samples[0][0])}</textarea></label>
      <div class="run-bar"><button class="btn btn-secondary btn-sm" type="button" data-run title="Run (${MOD}Enter)">${task.interactive ? 'Trial run: show the exchange' : 'Run on this input'}</button><span class="spacer"></span><button class="btn btn-primary" type="button" data-judge title="Judge (${MOD}Shift+Enter)">Judge</button></div></section>
    <section class="surface results" aria-live="polite" data-results><h3>Results</h3><p class="results-empty">Run it on your own input, or judge it against the hidden tests.</p></section></div></div>`;
  // an implementation drill is timed from the moment it is opened to the first accept
  let drillStart = isDrill(task.track) ? Date.now() : 0;
  const drillClock = host.querySelector('[data-drill-clock]');
  if (drillClock) { const tick = setInterval(() => { if (!alive()) clearInterval(tick); else if (drillStart) drillClock.textContent = clockText((Date.now() - drillStart) / 1000); }, 1000); }
  wireSplit(host.querySelector('[data-split]'));
  const $ = s => host.querySelector(s);
  const status = () => { $('[data-status]').innerHTML = task.solved ? '<span class="badge badge-success">Accepted</span>' : task.tries ? `<span class="badge">${task.tries} ${task.tries === 1 ? 'try' : 'tries'} so far</span>` : ''; };
  status();
  // Hints open one at a time and stay open: first a question, then the observation, then the plan in words.
  const KINDS = ['A question to start from', 'The observation', 'The plan'];
  function paintHints() {
    const box = $('[data-hints]');
    if (!box) return;
    const left = task.hints_total - task.hints.length, next = KINDS[task.hints.length] || 'Next hint';
    box.innerHTML = `<h3>Hints</h3>${task.hints.length ? `<ol class="nudges">${task.hints.map(h => `<li>${inline(h)}</li>`).join('')}</ol>` : '<p class="muted small">Stuck? Hints open one at a time: a question first, then the observation, then the plan in words. Never code.</p>'}
      ${left ? `<p><button class="btn btn-ghost btn-sm" type="button" data-hint>Hint ${task.hints.length + 1} of ${task.hints_total}: ${next.toLowerCase()}</button></p>` : '<p class="muted small">That is every hint for this task.</p>'}`;
    box.querySelector('[data-hint]')?.addEventListener('click', async event => {
      event.target.disabled = true;
      try { Object.assign(task, await post('/task/hint', {id})); } catch (error) { toast(error.message, 'error'); }
      if (alive()) { paintHints(); paintFound(); }
    });
  }
  paintHints();
  // How the idea could have been found, with the name of the move. The server sends it only once the task is accepted
  // or every hint is open, and it stays folded until she opens it.
  function paintFound() {
    const box = $('[data-found]'), f = task.found;
    if (!box) return;
    if (!f) { box.innerHTML = ''; return; }
    const was = box.querySelector('details')?.open;
    box.innerHTML = `<details class="surface found" ${was ? 'open' : ''}><summary><span class="found-title">How you could have found it</span><span class="muted small">${task.solved ? 'the route from nothing to the idea, and the move to remember' : 'every hint is open; this is the whole route'}</span></summary>
      <ol class="found-steps">${f.steps.map(s => `<li>${inline(s)}</li>`).join('')}</ol>
      <div class="found-move"><p class="eyebrow">The move to remember</p><p class="found-name">${e(f.move_label)}</p><p>${inline(f.rule)}</p><p class="muted small"><strong>Where else it works:</strong> ${inline(f.elsewhere)}</p></div></details>`;
  }
  paintFound();
  // Study mode: read an accepted program first, then write your own from memory.
  function wireWays(box) {
    box.querySelector('[data-gaps]')?.addEventListener('click', async () => {
      if (!await ctx.dialog({title: 'Fill in the gaps?', body: 'The editor is replaced by a working program with its key lines left out. Each gap says what goes there. What is in the editor now is overwritten.', confirm: 'Give me the gaps'})) return;
      try { const got = await post('/task/gaps', {id}); editor.setLanguage('cpp'); language = 'cpp'; $('[data-language]').value = 'cpp'; editor.setValue(got.gaps); files.main = got.gaps; clearTimeout(saveTimer); await save(); toast('The gaps version is in the editor.'); } catch (error) { toast(error.message, 'error'); }
    });
    box.querySelector('[data-outline]')?.addEventListener('click', async () => {
      if (!await ctx.dialog({title: 'Start from an outline?', body: 'The editor is replaced by the plan of a working solution as comments, inside an empty main. You write the code under each comment. What is in the editor now is overwritten.', confirm: 'Give me the outline'})) return;
      try { const got = await post('/task/outline', {id}); editor.setLanguage('cpp'); language = 'cpp'; $('[data-language]').value = 'cpp'; editor.setValue(got.outline); files.main = got.outline; clearTimeout(saveTimer); await save(); toast('Outline in the editor.'); } catch (error) { toast(error.message, 'error'); }
    });
  }
  function paintCode() {
    // Inside a Toolbox page the page itself shows the code; here only the middle steps are offered.
    const steps = $('[data-code-steps]');
    if (steps) {
      steps.innerHTML = `<section class="surface"><h2>Not ready to write it cold?</h2><p class="muted small">Middle steps between reading the code above and writing it alone.</p><p class="step-actions">${task.has_gaps ? '<button class="btn btn-secondary btn-sm" type="button" data-gaps>Fill in the gaps</button>' : ''}${task.has_outline ? '<button class="btn btn-ghost btn-sm" type="button" data-outline>Start from an outline</button>' : ''}</p></section>`;
      wireWays(steps);
      return;
    }
    const box = $('[data-code-first]');
    if (!box) return;
    box.innerHTML = task.reference_due ? `<section class="surface"><h2>Write it again, without the code</h2><p class="muted small">You read the code for this a couple of days ago. Press <strong>Reset code</strong> above the editor, write it from memory and get it judged. If you really cannot, you may look again, and it will come back in two days.</p><p><button class="btn btn-ghost btn-sm" type="button" data-show-code>I cannot: show me the code again</button></p></section>` : task.reference
      ? `<section class="surface"><h2>A reference version</h2><p class="muted small">${task.solved ? 'Yours is accepted. Compare the structure and the edge cases with your own.' : 'Read it until you could explain every line. Then fold it away and type your own from memory; do not copy it across. It comes back in two days to be written again without looking.'}</p><details ${task.reference_seen ? '' : 'open'} class="after-set"><summary>The code</summary><pre class="tool-code">${e(task.reference)}</pre></details></section>`
      : `<section class="surface"><h2>Rather see the code first?</h2><p class="muted small">Study mode: read a clean accepted program, close it, then write your own from memory.</p><p class="step-actions"><button class="btn btn-secondary btn-sm" type="button" data-show-code>Show me the code</button>${task.has_gaps ? '<button class="btn btn-ghost btn-sm" type="button" data-gaps>Fill in the gaps</button>' : ''}${task.has_outline ? '<button class="btn btn-ghost btn-sm" type="button" data-outline>Start from an outline</button>' : ''}</p>
        <p class="muted small">Ways in, from most help to least: read the code and type it from memory;${task.has_gaps ? ' fill in the gaps (a working program with its key lines left out);' : ''} start from an outline (the plan as comments, you write every line); or write it cold. Each one you do makes the next easier.</p></section>`;
    wireWays(box);
    box.querySelector('[data-show-code]')?.addEventListener('click', async () => {
      try { task.reference = (await post('/task/reference', {id})).reference; task.reference_due = false; const fresh = !task.reference_seen; task.reference_seen = true; paintCode(); if (fresh) box.querySelector('details').open = true; } catch (error) { toast(error.message, 'error'); }
    });
  }
  paintCode();
  // Send the task to Competitive Programming Helper in VS Code: CPH makes the file and loads the examples as its test cases.
  $('[data-cph]')?.addEventListener('click', async () => {
    try { const got = await post('/task/cph', {id, page: location.href}); toast(`Sent to CPH with ${got.tests} test case${got.tests === 1 ? '' : 's'}. Look in VS Code.`); } catch (error) { toast(error.message, 'error'); }
  });
  const save = async () => { try { await post('/code', {id, language, file: 'main', code: files.main}); if (host.isConnected) $('[data-save]').textContent = 'Saved'; } catch { if (host.isConnected) $('[data-save]').textContent = 'Not saved'; } };
  const changed = value => { files.main = value; $('[data-save]').textContent = 'Editing…'; clearTimeout(saveTimer); saveTimer = setTimeout(save, 800); };
  const editor = await makeEditor($('[data-editor]'), {value: files.main, language, fontSize: ctx.boot.settings.font_size, tabSize: 4, onChange: changed, onRun: () => go('run'), onSubmit: () => go('judge'), onSave: () => { clearTimeout(saveTimer); save(); }});
  if (!alive()) { editor.destroy(); return; }
  ctx.onCleanup(() => { clearTimeout(saveTimer); try { files.main = editor.getValue(); save(); editor.destroy(); } catch { /* already gone */ } });
  $('[data-reset-code]').addEventListener('click', async () => {
    if (!await ctx.dialog({title: 'Reset your code?', body: 'Everything in the editor for this task is replaced by the starting template. This cannot be undone.', confirm: 'Reset', danger: true})) return;
    try {
      const fresh = (await api(`/code/${encodeURIComponent(id)}?language=${language}`)).template;
      editor.setValue(fresh); files.main = fresh; clearTimeout(saveTimer); await save(); toast('Code reset.');
    } catch (error) { toast(error.message, 'error'); }
  });
  $('[data-language]').addEventListener('change', async event => {
    files.main = editor.getValue(); await save();
    language = event.target.value;
    files = (await api(`/code/${encodeURIComponent(id)}?language=${language}`)).files;
    editor.setLanguage(language); editor.setValue(files.main);
  });
  // an accepted drill: her time against the target, and the next drill
  async function afterDrill(results, took) {
    const {drills, next} = await api('/drills');
    if (!alive()) return;
    const mine = drills[id], fast = took <= task.target * 60;
    results.insertAdjacentHTML('beforeend', `<p><strong>${clockText(took)}</strong>, target ${task.target} min. ${mine.state === 'learnt' ? 'Learnt.' : fast ? `Under the target: ${mine.days} of ${mine.need} days. It comes back on another day.` : 'Over the target. Compare with the reference; it comes back on another day.'}</p>${next ? `<div class="step-actions">${drillLink(next, `Next: ${e(next.title)}`, 'btn-primary')}<a class="btn btn-ghost" href="#/drills">All drills</a></div>` : ''}`);
    wireAgain(ctx, results);
  }
  async function go(kind) {
    if (busy) return;
    busy = true; files.main = editor.getValue();
    host.querySelectorAll('[data-run],[data-judge]').forEach(b => { b.disabled = true; });
    const results = $('[data-results]');
    results.innerHTML = `<h3>Results</h3><p><span class="spinner"></span> ${kind === 'judge' ? 'Judging…' : 'Running…'}</p>`;
    let accepted = false;
    const took = kind === 'judge' && drillStart ? Math.round((Date.now() - drillStart) / 1000) : null;      // a drill's time ends when she presses Judge
    try {
      const queued = kind === 'judge' ? await post('/task/judge', {id, language, main: files.main, ...(took == null ? {} : {seconds: took})}) : await post('/run', {kind: 'run', id, language, main: files.main, input: $('[data-input]').value});
      const job = await waitFor(queued.job, alive);
      if (!job || !alive()) return;
      const r = job.result || {};
      if (job.status === 'error') { results.innerHTML = `<h3>Results</h3><p class="inline-error">${e(r.error || 'The run could not finish.')}</p>`; return; }
      const good = r.verdict === 'AC' || r.verdict === 'OK';
      results.innerHTML = `<h3>${kind === 'judge' ? 'Verdict' : 'Run'}</h3><div class="result-head"><span class="verdict ${good ? 'verdict-ok' : 'verdict-bad'}">${e(r.verdict)}</span>${kind === 'judge' ? `<strong>${r.passed} of ${r.of} tests passed</strong>` : `<span class="muted">${r.seconds != null ? Number(r.seconds).toFixed(2) + ' s' : ''}</span>`}</div>
        ${r.detail ? `<p class="result-detail">${e(r.detail)}</p>` : ''}<div class="io-grid">${r.input != null ? box(task.interactive ? 'Hidden input of the test' : 'The test', r.input) : ''}${r.expected != null && !task.interactive ? box('Expected', r.expected) : ''}${r.output != null && (kind === 'run' || r.verdict !== 'AC') ? box(task.interactive ? 'The exchange (you > marks your lines)' : 'Your output', r.output) : ''}</div>`;
      if (kind === 'judge') { task = await api('/task/' + encodeURIComponent(id)); status(); paintHints(); paintFound(); ctx.sync(); accepted = r.verdict === 'AC'; if (accepted && took != null) { drillStart = 0; if (drillClock) drillClock.textContent = clockText(took); await afterDrill(results, took); } }
    } catch (error) { toast(error.message, 'error'); results.innerHTML = '<h3>Results</h3><p class="results-empty">Nothing was run.</p>'; }
    finally { busy = false; if (alive()) host.querySelectorAll('[data-run],[data-judge]').forEach(b => { b.disabled = false; }); }
    if (accepted && onAccepted) onAccepted();
  }
  $('[data-run]').addEventListener('click', () => go('run'));
  $('[data-judge]').addEventListener('click', () => go('judge'));
}

export async function renderTask(ctx, id) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  // The tasks in the order the Code page lists them: track by track.
  const page = await api('/tasks');
  const order = page.tracks.flatMap(track => page.tasks.filter(t => t.track === track.id));
  const at = order.findIndex(t => t.id === id);
  await mountTask(ctx, root, id);
  if (ctx.root !== root || at < 0) return;
  const prev = order[at - 1], next = order[at + 1];
  const track = page.tracks.find(t => t.id === order[at].track);
  const mine = order.filter(t => t.track === order[at].track);
  const link = (t, label, cls) => t ? `<a class="btn ${cls} btn-sm" href="#/task/${e(t.id)}" title="${e(t.title)}">${label}</a>` : `<span class="btn btn-ghost btn-sm" aria-disabled="true">${label}</span>`;
  const nav = document.createElement('nav');
  nav.className = 'task-nav';
  nav.setAttribute('aria-label', 'Other tasks');
  nav.innerHTML = `<span class="muted small">${e(track?.title || '')} · ${mine.findIndex(t => t.id === id) + 1} of ${mine.length}</span>${link(prev, '← Previous', 'btn-ghost')}${link(next, 'Next →', 'btn-secondary')}`;
  root.querySelector('.page-head')?.append(nav);
  window.dispatchEvent(new Event('resize'));                 // the split below is re-fitted now that this row is above it
}

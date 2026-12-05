/* The lab: places to handle mathematics, not questions. Nothing here asks her anything.
   - #/lab                  the list
   - #/lab/bench[/op]       the workbench: an array under an operation, shown in several forms at once, quantities she
                            types tracked live and searched over every reachable state, and the rule rewritten step by step
   - #/lab/grid[/system]    the contribution grid: operations by objects, totals read both ways */
import {OPERATIONS, REPRESENTATIONS, explore, verdict, quantity, changedCells} from './engine.js';
import {REWRITES, PRESETS, BENCH, GRIDS} from './content.js';

export async function renderLabList(ctx) {
  ctx.root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Handle it</p><h1>Lab</h1>
    <p class="muted">Places to move mathematics around and watch what happens. Nothing here asks you anything.</p></div></header>
    <section class="surface"><ul class="rows">
      <li class="row"><span class="row-main"><a class="row-title" href="#/lab/bench">Workbench</a><span class="row-when">Apply a move to an array and watch it in several forms at once. Type any quantity and see whether it stays, only grows, only falls, or changes. Rewrite the rule step by step.</span></span></li>
      <li class="row"><span class="row-main"><a class="row-title" href="#/lab/grid">Contribution grid</a><span class="row-when">Operations as rows, objects as columns. Read the same grid by rows and by columns, in coins, handshakes, lamps and shifts.</span></span></li>
    </ul></section>`;
}

// ---------- the workbench ----------
export async function renderBench(ctx, opId) {
  const {escape: e, markdown, inline, toast} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  const all = BENCH.flatMap(g => g.ops);
  const pick = all.find(([id]) => id === opId) || all[0];
  const op = pick[0], rule = OPERATIONS[op];
  let start = pick[1].slice(), state = start.slice(), history = [], lastMove = null;
  let shown = new Set(['values', 'gaps']);
  let watched = [PRESETS[0][1]];                                       // quantities on the board
  let results = {};                                                    // search results per quantity text
  let formId = REWRITES[op]?.start, formPath = [];

  function cells(row, lit) { return row.map((v, k) => `<span class="lab-cell${lit.includes(k) ? ' is-lit' : ''}${v === '|' ? ' is-bar' : ''}">${e(String(v))}</span>`).join(''); }

  function watchRow(text) {
    let fn, now, trend = '';
    try { fn = quantity(text); now = fn(state); } catch (error) { return `<tr><td><code>${e(text)}</code></td><td colspan="3" class="inline-error">${e(error.message)}</td><td><button class="link-btn" type="button" data-unwatch="${e(text)}">remove</button></td></tr>`; }
    // over her own moves: the value after each move compared with before
    const seq = [start, ...history.map(h => h.b)].map(a => { try { return fn(a); } catch { return NaN; } });
    const ups = seq.slice(1).some((x, k) => x > seq[k]), downs = seq.slice(1).some((x, k) => x < seq[k]);
    trend = history.length ? (!ups && !downs ? 'the same after every move so far' : ups && downs ? 'has gone up and down' : ups ? 'only up so far' : 'only down so far') : '';
    const r = results[text];
    const search = !r ? `<button class="btn btn-ghost btn-sm" type="button" data-search="${e(text)}">Search every reachable state</button>`
      : `<span class="lab-verdict is-${r.kind}">${{kept: 'Never changes', rises: 'Only goes up', falls: 'Only goes down', changes: 'Goes both up and down'}[r.kind]}, over every move between the ${r.states} arrays reachable from this start${r.cut ? ' (search cut off: there are more)' : ''}.</span>
         ${r.kind !== 'kept' ? ` <button class="link-btn" type="button" data-replay="${e(text)}">show a move where it ${r.kind === 'rises' ? 'goes up' : r.kind === 'falls' ? 'goes down' : 'changes'}</button>` : ''}`;
    return `<tr><td><code>${e(text)}</code></td><td class="lab-num">${e(String(Number.isInteger(now) ? now : now.toFixed(3)))}</td><td class="muted small">${e(trend)}</td><td>${search}</td><td><button class="link-btn" type="button" data-unwatch="${e(text)}">remove</button></td></tr>`;
  }

  function paint() {
    const moves = rule.moves(state);
    const rw = REWRITES[op], form = rw && rw.forms[formId];
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/lab">Lab</a> · workbench</p><h1>${e(rule.name)}</h1></div></header>
      <section class="surface"><label class="field">Operation<select data-op>${BENCH.map(g => `<optgroup label="${e(g.title)}">${g.ops.map(([id]) => `<option value="${e(id)}" ${id === op ? 'selected' : ''}>${e(OPERATIONS[id].name)}</option>`).join('')}</optgroup>`).join('')}</select></label>
        <div class="prose lab-rule">${markdown(rule.rule)}</div></section>
      <section class="surface"><h2>The array, in several forms</h2>
        <p class="lab-forms">${Object.entries(REPRESENTATIONS).map(([k, r]) => `<label class="choice lab-chip"><input type="checkbox" data-rep="${k}" ${shown.has(k) ? 'checked' : ''}><span>${inline(r.name)}</span></label>`).join('')}</p>
        <div class="lab-rows">${[...shown].map(k => `<div class="lab-repr"><span class="muted small">${inline(REPRESENTATIONS[k].name)}</span><div class="lab-line">${cells(REPRESENTATIONS[k].of(state), lastMove ? changedCells(lastMove.a, state, k) : [])}</div></div>`).join('')}</div>
        <p class="muted small">${lastMove ? `Last move: ${e(lastMove.label)}. Lit cells are the ones it changed, in each form.` : 'Make a move below. The cells it changes light up in every form shown.'}</p>
        <div class="lab-moves">${moves.length ? moves.slice(0, 60).map((m, k) => `<button class="btn btn-secondary btn-sm" type="button" data-move="${k}">${e(m.label)}</button>`).join('') : '<span class="muted small">No move is possible from here.</span>'}${moves.length > 60 ? `<span class="muted small">and ${moves.length - 60} more</span>` : ''}</div>
        <p class="step-actions"><button class="btn btn-ghost btn-sm" type="button" data-undo ${history.length ? '' : 'disabled'}>Undo</button><button class="btn btn-ghost btn-sm" type="button" data-random-move ${moves.length ? '' : 'disabled'}>Random move</button><button class="btn btn-ghost btn-sm" type="button" data-random10 ${moves.length ? '' : 'disabled'}>10 random moves</button>
          <label class="lab-start">Start from <input type="text" data-start value="${e(start.join(' '))}" spellcheck="false"></label><button class="btn btn-ghost btn-sm" type="button" data-restart>Restart</button></p>
        ${history.length ? `<p class="muted small">Moves so far (${history.length}): ${history.slice(-14).map(h => e(h.label)).join(' · ')}${history.length > 14 ? ' …' : ''}</p>` : ''}</section>
      <section class="surface"><h2>Quantities</h2>
        <p class="muted small">Any expression in <code>a[i]</code>, <code>n</code>, <code>+ - * / % ^</code>, comparisons, <code>abs min max gcd</code>, and <code>sum(i, 1, n, …)</code>, <code>count(…)</code>, <code>max(i, 1, n, …)</code>.</p>
        <p class="lab-forms">${PRESETS.map(([name, text]) => `<button class="btn btn-ghost btn-sm" type="button" data-preset="${e(text)}" title="${e(text)}">${e(name)}</button>`).join('')}</p>
        <form data-own class="lab-own"><input type="text" name="q" placeholder="sum(i,1,n,i*a[i]) % 3" spellcheck="false" autocomplete="off"><button class="btn btn-secondary btn-sm" type="submit">Watch it</button></form>
        ${watched.length ? `<table class="prose-table lab-table"><thead><tr><th>Quantity</th><th>Now</th><th>Over your moves</th><th>Over every reachable array</th><th></th></tr></thead><tbody>${watched.map(watchRow).join('')}</tbody></table>` : ''}</section>
      ${form ? `<section class="surface"><h2>The rule, rewritten</h2>
        <p class="muted small">${inline('$a$ is the array before the move, $b$ after it. Every form below is checked on random arrays for every move.')}</p>
        ${formPath.length ? `<p class="muted small">Steps taken: ${formPath.map((f, k) => `<button class="link-btn" type="button" data-form-back="${k}">${inline(f.label)}</button>`).join(' → ')}</p>` : ''}
        <div class="lab-eq">${inline('$$' + form.tex + '$$')}</div>
        <p>${inline(form.shows)}</p>
        ${form.steps.length ? `<p class="lab-forms">${form.steps.map(([label, to]) => `<button class="btn btn-secondary btn-sm" type="button" data-step="${e(to)}">${inline(label)}</button>`).join('')}</p>` : ''}
        ${formPath.length ? '<p><button class="btn btn-ghost btn-sm" type="button" data-form-start>Back to the rule</button></p>' : ''}</section>` : ''}`;
    wire(moves);
  }

  function apply(m) { lastMove = {a: state, label: m.label}; history.push({a: state, b: m.b, label: m.label}); state = m.b; }
  function wire(moves) {
    const $ = s => root.querySelector(s), on = (s, f) => root.querySelectorAll(s).forEach(b => b.addEventListener('click', f));
    $('[data-op]').addEventListener('change', event => ctx.navigate('#/lab/bench/' + event.target.value));
    root.querySelectorAll('[data-rep]').forEach(b => b.addEventListener('change', () => { b.checked ? shown.add(b.dataset.rep) : shown.delete(b.dataset.rep); paint(); }));
    on('[data-move]', event => { apply(moves[Number(event.currentTarget.dataset.move)]); paint(); });
    on('[data-undo]', () => { const h = history.pop(); state = h.a; lastMove = history.length ? {a: history.at(-1).a, label: history.at(-1).label} : null; paint(); });
    on('[data-random-move]', () => { apply(moves[Math.floor(Math.random() * moves.length)]); paint(); });
    on('[data-random10]', () => { for (let k = 0; k < 10; k++) { const ms = rule.moves(state); if (!ms.length) break; apply(ms[Math.floor(Math.random() * ms.length)]); } paint(); });
    on('[data-restart]', () => {
      const values = $('[data-start]').value.trim().split(/[\s,]+/).map(Number);
      if (!values.length || values.some(x => !Number.isInteger(x) || Math.abs(x) > 1e6) || values.length < 3 || values.length > 12) return toast('Give 3 to 12 whole numbers.', 'error');
      start = values; state = values.slice(); history = []; lastMove = null; results = {}; paint();
    });
    on('[data-preset]', event => { const t = event.currentTarget.dataset.preset; if (!watched.includes(t)) watched.push(t); paint(); });
    $('[data-own]').addEventListener('submit', event => { event.preventDefault(); const t = event.target.elements.q.value.trim(); if (t && !watched.includes(t)) watched.push(t); paint(); });
    on('[data-unwatch]', event => { watched = watched.filter(t => t !== event.currentTarget.dataset.unwatch); paint(); });
    on('[data-search]', event => {
      const t = event.currentTarget.dataset.search;
      try { results[t] = verdict(op, start, quantity(t)); } catch (error) { return toast(error.message, 'error'); }
      paint();
    });
    on('[data-replay]', event => {
      // set the board to the state before a breaking move, then make that move, so the change is lit up
      const r = results[event.currentTarget.dataset.replay], hit = r.up || r.down;
      state = hit.a; history = []; lastMove = null; apply(hit.m); paint();
      toast(`From ${hit.a.join(' ')}, the move ${hit.m.label}: ${hit.before} became ${hit.after}.`);
    });
    on('[data-step]', event => { const to = event.currentTarget.dataset.step; formPath.push({from: formId, label: REWRITES[op].forms[formId].steps.find(s => s[1] === to)[0]}); formId = to; paint(); });
    on('[data-form-back]', event => { const k = Number(event.currentTarget.dataset.formBack); formId = formPath[k].from; formPath = formPath.slice(0, k); paint(); });
    on('[data-form-start]', () => { formId = REWRITES[op].start; formPath = []; paint(); });
  }
  if (alive()) paint();
}

// ---------- the contribution grid ----------
export async function renderGrid(ctx, systemId) {
  const {escape: e, markdown} = ctx;
  const root = ctx.root;
  const sys = GRIDS.find(g => g.id === systemId) || GRIDS[0];
  // the cells: a fixed grid is computed; a free grid starts with a valid choice (the first rowSum columns of each row, shifted)
  let grid = [...Array(sys.nRows)].map((_, r) => [...Array(sys.nCols)].map((_, c) => sys.fixed ? sys.fixed(r + 1, c + 1) : sys.rowSum ? +(((c - r * 2) % sys.nCols + sys.nCols) % sys.nCols < sys.rowSum) : +(c === r % sys.nCols)));

  function paint() {
    const rowT = grid.map(row => row.reduce((x, y) => x + y, 0)), colT = grid[0].map((_, c) => grid.reduce((s, row) => s + row[c], 0));
    const total = rowT.reduce((x, y) => x + y, 0), odd = colT.filter(x => x % 2).length;
    const bad = r => sys.rowSum != null && !sys.fixed && rowT[r] !== sys.rowSum || (!sys.fixed && sys.rowSum == null && rowT[r] === 0);
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/lab">Lab</a> · contribution grid</p><h1>${e(sys.title)}</h1></div></header>
      <section class="surface"><p class="lab-forms">${GRIDS.map(g => `<a class="btn ${g.id === sys.id ? 'btn-primary' : 'btn-ghost'} btn-sm" href="#/lab/grid/${e(g.id)}">${e(g.title)}</a>`).join('')}</p>
        <div class="prose">${markdown(sys.intro)}</div></section>
      <section class="surface"><div class="lab-grid-wrap"><table class="lab-grid"><thead><tr><th></th>${colT.map((_, c) => `<th>${e(sys.cols)} ${c + 1}</th>`).join('')}<th>row total</th></tr></thead><tbody>
        ${grid.map((row, r) => `<tr${bad(r) ? ' class="is-bad"' : ''}><th>${e(sys.rows)} ${r + 1}</th>${row.map((x, c) => `<td><button type="button" class="lab-cellbtn${x ? ' is-on' : ''}" data-cell="${r},${c}" ${sys.fixed ? 'disabled' : ''} aria-label="${e(sys.rows)} ${r + 1}, ${e(sys.cols)} ${c + 1}: ${x}">${x || ''}</button></td>`).join('')}<td class="lab-num">${rowT[r]}${bad(r) ? (sys.rowSum != null ? ` <span class="inline-error">should be ${sys.rowSum}</span>` : ' <span class="inline-error">empty</span>') : ''}</td></tr>`).join('')}
        <tr class="lab-totals"><th>column total</th>${colT.map(x => `<td class="lab-num">${x}</td>`).join('')}<td class="lab-num"><strong>${total}</strong></td></tr>
        <tr class="lab-totals"><th>odd?</th>${colT.map(x => `<td class="lab-num${x % 2 ? ' is-odd' : ''}">${x % 2 ? 'odd' : ''}</td>`).join('')}<td class="lab-num">${odd} odd</td></tr></tbody></table></div>
        <p class="muted small">${sys.fixed ? 'This grid is fixed by its rule.' : 'Click a cell to switch it. Rows that break the rule are marked.'} Total by rows: ${rowT.join(' + ')} = ${total}. By columns: ${colT.join(' + ')} = ${total}.</p></section>
      <section class="surface"><h2>Reading it both ways</h2><div class="prose">${markdown(sys.reads)}</div></section>`;
    root.querySelectorAll('[data-cell]').forEach(b => b.addEventListener('click', () => { const [r, c] = b.dataset.cell.split(',').map(Number); grid[r][c] = 1 - grid[r][c]; paint(); }));
  }
  paint();
}

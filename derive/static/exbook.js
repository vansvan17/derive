import {makeEditor} from './problem.js';
import {blocks} from './atlas.js';
import {askTutor} from './tutor.js';
import {STUCK} from './stuck.js';

/* The stuck list as a fold: each question links to the idea family that practises it. */
function stuckBlock(e) {
  return `<details class="after-set"><summary class="small muted">Stuck? Questions to ask yourself</summary><ol class="small">${STUCK.map(([q, fam]) => `<li>${e(q)}${fam ? ` <a href="#/exbook/${e(fam)}">practise it</a>` : ''}</li>`).join('')}</ol></details>`;
}
/* The exercise book: families of short checked exercises, practised in order (with a cue, no cue, find it yourself,
   with another move), and a mixed review on later days where no family is named. Solutions are always one click away. */
const pct = m => m.of ? `${m.right} of ${m.of}` : '–';

export async function renderExbook(ctx) {
  const {api, escape: e, inline} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  const page = await api('/exbook');
  if (!alive()) return;
  // two orders: Codeforces 1600-2000 (the content's order) or the ICPC regional; finished families stay at the end
  const sortBy = localStorage.getItem('exbook-sort') === 'regional' ? 'regional' : 'cf';
  page.families.sort((a, b) => (!a.practice_left - !b.practice_left) || (sortBy === 'regional' ? a.regional - b.regional : a.rank - b.rank));
  const whyOf = f => sortBy === 'regional' && f.why_regional ? f.why_regional : f.why;
  // one door: carry on with the family she is in, in the book's order. Families come back in the review on later days.
  const byId = Object.fromEntries(page.families.map(f => [f.id, f]));
  const here = byId[page.carry_on];
  const ordered = page.order.map(id => byId[id]).filter(Boolean);
  const left = ordered.reduce((n, f) => n + f.practice_left, 0);
  const handed = page.families.filter(f => f.handed), later = page.families.filter(f => f.later);
  const draw = () => `<header class="page-head"><div><p class="eyebrow">Train it until it stays</p><h1>Exercise book</h1>
      <p class="muted">One family at a time, in order. Read its cards first (<a href="#/exbook/read">the book</a>, also <a href="/assets/regional-book.pdf" target="_blank" rel="noopener">as a PDF</a>). A finished family comes back in the review on later days, so it stays.</p></div></header>
    <section class="surface notice">${here ? `<p><strong>Carry on:</strong> ${e(here.title)} <span class="muted small">· ${here.practice_total - here.practice_left} of ${here.practice_total} done${here.real.filter(r => r.state === 'open').length ? ` · then ${here.real.filter(r => r.state === 'open').length} real problem${here.real.filter(r => r.state === 'open').length === 1 ? '' : 's'} to code` : ''} · ${left} questions left in the book</span></p><p><a class="btn btn-primary" href="#/exbook/${e(here.id)}">${here.practice_left === here.practice_total ? 'Start' : 'Carry on'}</a></p>` : '<p>Every family is done.</p>'}
      ${(() => { const n = Object.keys(ctx.stars).filter(k => k.startsWith('exercise:') || k.startsWith('family:')).length; return n ? `<p class="muted small">${n} starred from the book · <a href="#/revise">see them in Revise</a></p>` : ''; })()}
      ${page.review_due ? `<p>${page.review_due} exercise${page.review_due === 1 ? '' : 's'} due in the review. <a class="btn btn-secondary btn-sm" href="#/exbook/review">Do the review</a></p>` : ''}</section>
    ${(() => { const d = page.doses; if (!d || !d.count) return '';
      const cur = d.current, done = d.done.length;
      return `<section class="surface"><p class="eyebrow">Graphs, trees and segment trees · one a day</p>
        ${cur ? `<p><strong>Today:</strong> ${e(cur.title)} <span class="muted small">· ${cur.total - cur.left} of ${cur.total} done</span></p><p><a class="btn btn-primary" href="#/exbook/${e(cur.id)}">${cur.left === cur.total ? 'Start today\'s dose' : 'Carry on'}</a></p>`
          : d.tomorrow ? `<p>Today's dose is done. Tomorrow: ${e(d.tomorrow.title)}.</p>` : '<p>All doses are done.</p>'}
        ${done ? `<details><summary class="small muted">Earlier doses · ${done}</summary><ul class="plain-list">${d.done.map(r => `<li><a href="#/exbook/${e(r.id)}">${e(r.title)}</a></li>`).join('')}</ul></details>` : ''}</section>`; })()}
    <details class="surface" open><summary><strong>Your order: best payoff at the regional first</strong> <span class="muted small">· ${ordered.length} families</span></summary>
      <ol class="exbook-order">${ordered.map(f => `<li class="${f.practice_left === 0 && !f.real.some(r => r.state === 'open') ? 'is-done' : ''} ${here && f.id === here.id ? 'is-current' : ''}"><a href="#/exbook/${e(f.id)}">${e(f.title)}</a> <span class="muted small">· ${f.practice_left} left</span></li>`).join('')}</ol></details>
    <section class="surface">${stuckBlock(e)}</section>
    <h2 class="small muted">By chapter</h2>
    ${page.chapters.map(c => { const rows = ordered.filter(f => f.chapter === c.id); return rows.length ? `<details class="surface" ><summary><strong>${e(c.title)}</strong> <span class="muted small">· ${rows.length} famil${rows.length === 1 ? 'y' : 'ies'} · ${rows.reduce((n, f) => n + f.practice_left, 0)} left</span></summary>${c.about ? `<p class="muted small">${inline(c.about)}</p>` : ''}${table(rows)}</details>` : ''; }).join('')}
    ${page.families.some(f => f.puzzle) ? `<p class="muted small">The "Which tool?" recognition drill is in <a href="#/puzzles">Puzzles</a>.</p>` : ''}
    <p class="muted small"><a href="#/exbook/today">Mixed sitting</a>: a couple from each family in turn, if you ever want it.</p>
    ${later.length ? `<details class="surface"><summary><strong>For later</strong> <span class="muted small">· ${later.map(f => e(f.title)).join(' · ')}</span></summary>${table(later)}</details>` : ''}
    ${handed.length ? `<details class="surface"><summary><strong>Handed to your teammates</strong> <span class="muted small">· ${handed.map(f => e(f.title)).join(' · ')}</span></summary>${table(handed)}</details>` : ''}`;
  function table(rows) {
    return `<section class="surface"><table class="prose-table"><thead><tr><th>Family</th><th>Practice</th><th title="right on the first try, no hint, during practice">Right first try in practice</th><th title="right on the first try in the mixed review, with no family named">Right first try in the mixed review</th><th title="judged tasks accepted">Judged tasks accepted</th><th></th></tr></thead><tbody>
      ${rows.map(f => `<tr><td><strong>${e(f.title)}</strong><br><span class="muted small">${inline(f.move)}</span>${whyOf(f) && f.practice_left ? `<br><span class="small"><em>Why here:</em> ${inline(whyOf(f))}</span>` : ''}</td><td>${f.practice_total - f.practice_left} of ${f.practice_total}</td>
        <td>${pct(f.measures.execution)}</td><td>${pct(f.measures.recognition)}${f.in_review ? `<br><span class="muted small">next review ${e(f.next_review)}</span>` : ''}</td>
        <td>${pct(f.measures.application)}${f.tasks.length ? `<br>${f.tasks.map(t => `<a class="small" href="#/task/${e(t.id)}">${e(t.title)}</a>`).join(', ')}` : ''}</td>
        <td><a class="btn btn-secondary btn-sm" href="#/exbook/${e(f.id)}">${f.practice_left === f.practice_total ? 'Start' : f.practice_left ? 'Carry on' : 'Look again'}</a></td></tr>`).join('')}</tbody></table></section>`;
  }
  root.innerHTML = draw();
  // the sort buttons: remember the choice on this computer and draw the page again
  root.querySelectorAll('[data-sort]').forEach(b => b.addEventListener('click', () => {
    localStorage.setItem('exbook-sort', b.dataset.sort);
    renderExbook(ctx);
  }));
}

/* A code editor beside every exercise, for working it out or brute-forcing a large one. Code is kept per exercise. */
async function codeBox(ctx, host, owner) {
  const {api, post, waitFor, escape: e} = ctx;
  let language = ctx.boot.settings.language || 'cpp';
  let files = (await api(`/code/${encodeURIComponent(owner)}?language=${language}`)).files;
  if (!host.isConnected) return null;
  host.innerHTML = `<section class="surface exbook-code"><div class="editor-bar"><span class="muted small" data-save role="status">Saved</span><div class="editor-meta">
      <label><span class="sr-only">Language</span><select data-language><option value="cpp" ${language === 'cpp' ? 'selected' : ''}>C++20</option><option value="python" ${language === 'python' ? 'selected' : ''}>Python</option></select></label></div></div>
    <div class="editor-host" data-editor></div>
    <label class="field">Input <span class="muted small">(optional)</span><textarea data-input rows="2" spellcheck="false"></textarea></label>
    <p class="step-actions"><button class="btn btn-secondary btn-sm" type="button" data-run>Run (Ctrl or Cmd + Enter)</button><button class="btn btn-ghost btn-sm" type="button" data-cph title="Needs VS Code open with the Competitive Programming Helper extension">Send to CPH</button></p>
    <pre class="codepad-out" data-out aria-live="polite">Output appears here.</pre></section>`;
  const $ = s => host.querySelector(s);
  let timer = null, busy = false;
  const save = async () => { try { await post('/code', {id: owner, language, file: 'main', code: files.main}); if (host.isConnected) $('[data-save]').textContent = 'Saved'; } catch { if (host.isConnected) $('[data-save]').textContent = 'Not saved'; } };
  const run = async () => {
    if (busy) return;
    busy = true; files.main = editor.getValue();
    const out = $('[data-out]'); out.textContent = 'Running…'; out.className = 'codepad-out';
    try {
      const job = await waitFor((await post('/run', {kind: 'run', id: owner, language, main: files.main, input: $('[data-input]').value})).job, () => host.isConnected);
      if (!job || !host.isConnected) return;
      const r = job.result || {};
      if (job.status === 'error') { out.textContent = r.error || 'The run could not finish.'; out.classList.add('is-bad'); }
      else if (r.verdict === 'OK') out.textContent = (r.output === '' ? '(no output)' : r.output) + (r.seconds != null ? `\n\n[${Number(r.seconds).toFixed(2)} s]` : '');
      else { out.textContent = `${r.verdict}${r.detail ? ': ' + r.detail : ''}${r.output ? '\n' + r.output : ''}`; out.classList.add('is-bad'); }
    } catch (error) { out.textContent = error.message; out.classList.add('is-bad'); }
    finally { busy = false; }
  };
  const editor = await makeEditor($('[data-editor]'), {value: files.main, language, fontSize: ctx.boot.settings.font_size, tabSize: 4, onRun: run,
    onChange: value => { files.main = value; $('[data-save]').textContent = 'Editing…'; clearTimeout(timer); timer = setTimeout(save, 800); }});
  $('[data-run]').addEventListener('click', run);
  // open this exercise in VS Code through Competitive Programming Helper, to write the code there instead
  $('[data-cph]').addEventListener('click', async () => {
    try { await post('/task/cph', {id: owner, page: location.href}); ctx.toast('Sent to CPH. Look in VS Code.'); } catch (error) { ctx.toast(error.message, 'error'); }
  });
  $('[data-language]').addEventListener('change', async event => {
    files.main = editor.getValue(); await save();
    language = event.target.value;
    files = (await api(`/code/${encodeURIComponent(owner)}?language=${language}`)).files;
    editor.setLanguage(language); editor.setValue(files.main);
  });
  return {destroy: () => { clearTimeout(timer); try { files.main = editor.getValue(); save(); editor.destroy(); } catch { /* gone */ } }};
}

/* She talks to ChatGPT while solving: ready prompts she can copy, built from the question on screen.
   Before it is answered they must not give the solution away; afterwards they dig into other ways and transfers. */
function gptPrompts(item, after) {
  const q = 'The problem:\n"""\n' + item.prompt + '\n"""\n';
  const me = 'I am about 1600 on Codeforces, training for an ICPC regional. Use short sentences and tiny worked examples.\n\n';
  if (!after) return [
    ['Lead me with questions', me + q + '\nDo NOT give the solution or name the technique. Ask me ONE short question at a time that leads me to the key observation. Wait for my answer each time. If I am stuck twice on the same question, give a smaller question, not the answer.'],
    ['Which tools could hide here?', me + q + '\nDo not solve it. List 6 standard tools that could plausibly hide in this statement (for example a heap, binary search on the answer, a difference array, prefix sums, two pointers, a stack, sorting by a key, counting by contribution, ternary search, a bitmask, gcd grouping). For each give the ONE sign in a statement that would make it the right tool. Do not tell me which one is right here.'],
    ['Check my idea', me + q + '\nMy idea: [WRITE YOUR IDEA HERE]\n\nTell me only: is it correct, and is it fast enough? If it is wrong, give the smallest input where it breaks and nothing else. Do not give the right approach.'],
    ['Break my code', me + q + '\nMy code:\n```cpp\n[PASTE YOUR CODE HERE]\n```\nFind a small input where this code gives a wrong answer or is too slow, and show what it prints against what it should print. Do not fix the code and do not explain the right approach.'],
    ['Try small cases with me', me + q + '\nDo not solve it. Give me 4 tiny inputs to work out by hand, from easiest to hardest, chosen so that the pattern becomes visible. After I answer each one, say right or wrong, then give the next.'],
  ];
  const sol = '\nThe solution I was given:\n"""\n' + after.solution + '\n"""\n';
  return [
    ['4 other ways', me + q + sol + '\nGive me 4 genuinely different ways to solve this (different tools or ideas, not the same idea reworded), each with its complexity and the one sentence that unlocks it. Mark the one most people would never think of. For each way give a 10-line C++ sketch.'],
    ['Same idea, new costumes', me + q + sol + '\nName the core move of this solution in one plain sentence with no story in it. Then give me 5 new problems that use the SAME move in very different settings (strings, counting, number theory, a game, queries). Give them one at a time, without saying how the move applies, and wait for my attempt before the next.'],
    ['Why did I miss it?', me + q + sol + '\nWhat I tried first: [WRITE WHAT YOU TRIED]\n\nTell me which words or numbers in the statement were the sign for the right tool, why my first idea was tempting, and one rule of thumb I can reuse. Keep it under 150 words.'],
    ['Make it harder', me + q + sol + '\nChange ONE condition of this problem so that the same solution no longer works and a different tool is needed. Give me 3 such variants, one at a time, and let me say which tool fits before you confirm.'],
    ['Quiz me on it', me + q + sol + '\nAsk me 5 short questions that test whether I really understood this solution (edge cases, why each step is needed, what breaks if a condition changes). One at a time, and correct me briefly.'],
  ];
}

let liveBox = null;                 // the editor of the exercise on screen; closed (and saved) when the next one is drawn

/* One exercise on screen: the prompt, an answer box (or options), check, a hint if there is one, and the solution. */
function exercise(ctx, host, item, mode, onNext) {
  const {post, escape: e, inline, markdown, toast} = ctx;
  const seed = [...item.id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7);
  const order = item.options ? item.options.map((_, k) => k).sort((a, b) => ((a * 37 + seed) % 11) - ((b * 37 + seed) % 11) || a - b) : null;
  let after = item.done || null, hintText = null, message = '';
  host.innerHTML = '<div data-q></div><div data-code></div>';
  const qHost = host.querySelector('[data-q]');
  if (liveBox) { liveBox.destroy(); liveBox = null; }
  codeBox(ctx, host.querySelector('[data-code]'), item.id).then(box => {
    if (!box) return;
    liveBox = box;
    ctx.onCleanup(() => { if (liveBox === box) { box.destroy(); liveBox = null; } });
  });
  let typed = '';                     // what she typed, kept when a wrong answer redraws the box
  function paint() {
    qHost.innerHTML = `<section class="surface">${ctx.star('exercise', item.id)}${item.stage ? `<p class="eyebrow">${e(item.stage)}</p>` : ''}<div class="prose">${markdown(item.prompt)}</div>
      ${item.kind === 'choice' ? `<ul class="plain-list">${order.map(k => `<li><label class="choice"><input type="radio" name="pick" value="${k}" ${after ? 'disabled' : ''}><span>${inline(item.options[k])}</span></label></li>`).join('')}</ul>`
        : `<label class="field">${item.kind === 'list' ? 'Your answer (numbers separated by spaces)' : item.kind === 'build' ? 'Your construction (numbers separated by spaces; any correct one is accepted)' : item.kind === 'formula' ? 'Your answer (a formula)' : 'Your answer'}<input type="text" data-answer autocomplete="off" spellcheck="false" ${after ? 'disabled' : ''}></label>`}
      ${after ? '' : `<p class="step-actions"><button class="btn btn-primary" type="button" data-check>Check</button>${item.has_hint && !hintText ? '<button class="btn btn-ghost btn-sm" type="button" data-hint>A hint</button>' : ''}<button class="btn btn-ghost btn-sm" type="button" data-show>Show the solution</button><button class="btn btn-ghost btn-sm" type="button" data-tutor>Ask a tutor</button></p>`}
      ${message ? `<p class="inline-error" role="status">${e(message)}</p>` : ''}
      ${hintText ? `<p class="muted">${inline(hintText)}</p>` : ''}
      ${after ? `<div class="exbook-after"><p class="badge ${after.right ? 'badge-success' : ''}">${after.right ? 'Right' : 'The answer'}: ${e(Array.isArray(after.answer) ? after.answer.join(' ') : String(after.answer))}</p>
        ${after.family || item.reveal ? `<p class="muted small">This one was: <strong>${e(after.family || item.reveal)}</strong>.</p>` : ''}<div class="prose">${markdown(after.solution)}</div>
        ${after.move ? `<div class="surface"><p class="eyebrow">The move, without the story</p><p><strong>${e(after.move.name)}</strong></p><p class="muted">${e(after.move.sentence)}</p>
          ${after.move.used.length ? `<p class="small">You already used it in: ${after.move.used.map(f => `<a href="#/exbook/${e(f.id)}">${e(f.title)}</a>`).join(' · ')}</p>` : ''}
          ${after.move.later.length ? `<p class="small">It comes back in: ${after.move.later.map(f => `<a href="#/exbook/${e(f.id)}">${e(f.title)}</a>`).join(' · ')}</p>` : ''}</div>` : ''}
        <p class="step-actions"><button class="btn btn-primary" type="button" data-next>Next</button><button class="btn btn-ghost btn-sm" type="button" data-tutor>Have a tutor explain it</button></p></div>` : ''}
      ${after ? '' : stuckBlock(e)}
      <details class="after-set"><summary class="small muted">Prompts to copy into ChatGPT${after ? ' · other ways, same idea elsewhere' : ' · none of them gives the answer away'}</summary><p class="step-actions">${gptPrompts(item, after).map((p, k) => `<button class="btn btn-ghost btn-sm" type="button" data-gpt="${k}">${e(p[0])}</button>`).join('')}</p></details></section>`;
    const $ = s => qHost.querySelector(s);
    if ($('[data-answer]') && !after) { $('[data-answer]').value = typed; if (typed) $('[data-answer]').focus(); }
    $('[data-check]')?.addEventListener('click', async () => {
      const pick = qHost.querySelector('input[name=pick]:checked');
      const answer = item.kind === 'choice' ? (pick ? Number(pick.value) : null) : $('[data-answer]').value;
      if (item.kind !== 'choice') typed = answer;
      if (answer === null || answer === '') return toast('Write an answer first.', 'error');
      try { const got = await post('/exbook/answer', {id: item.id, mode, answer}); if (got.right) { after = got; message = ''; } else message = got.message || 'Not yet.'; paint(); }
      catch (error) { toast(error.message, 'error'); }
    });
    $('[data-hint]')?.addEventListener('click', async () => { try { hintText = (await post('/exbook/hint', {id: item.id, mode})).hint; paint(); } catch (error) { toast(error.message, 'error'); } });
    $('[data-show]')?.addEventListener('click', async () => { try { after = await post('/exbook/show', {id: item.id, mode}); message = ''; paint(); } catch (error) { toast(error.message, 'error'); } });
    $('[data-next]')?.addEventListener('click', onNext);
    qHost.querySelectorAll('[data-gpt]').forEach(b => b.addEventListener('click', async () => {
      const p = gptPrompts(item, after)[Number(b.dataset.gpt)];
      try { await navigator.clipboard.writeText(p[1]); toast('Copied: ' + p[0] + '. Paste it into ChatGPT.'); }
      catch (error) {               // no clipboard on plain http from another device: show the text, selected, to copy by hand
        let box = qHost.querySelector('[data-gpt-text]');
        if (!box) { box = document.createElement('textarea'); box.dataset.gptText = ''; box.rows = 8; box.style.width = '100%'; b.closest('details').append(box); }
        box.value = p[1]; box.focus(); box.select();
      }
    }));
    // before it is answered the tutor only asks questions; afterwards it explains the solution in full
    $('[data-tutor]')?.addEventListener('click', () => askTutor(ctx, {scope: 'exercise', id: item.id, mode}, {unfinished: !after}));
    $('[data-answer]')?.addEventListener('keydown', ev => { if (ev.key === 'Enter') $('[data-check]')?.click(); });
  }
  paint();
}

export async function renderExFamily(ctx, family, at = null) {
  const {api, escape: e, markdown, inline} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  async function load() {
    const page = await api('/exbook/f/' + encodeURIComponent(family) + (at ? '/' + encodeURIComponent(at) : ''));
    if (!alive()) return;
    const f = page.family;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a> · ${page.done} of ${page.total} done</p><h1>${e(f.title)}</h1><p class="muted">${inline(f.move)}</p></div></header>
      <details class="surface exbook-reading"><summary><strong>Notes and cards</strong> <span class="muted small">· optional, folded away</span></summary>
      <p class="muted small"><a href="#/exbook/read/${e(family)}">This family's pages</a>: the facts, a worked example and the easy questions solved.</p>
      ${(f.cards || []).length ? `<section class="surface"><h2>The cards: ${f.cards.length} card${f.cards.length === 1 ? '' : 's'}</h2><p class="muted small">The facts this family drills. Open each one; it then comes back for recall after a few days, like every atlas card.</p>
        ${f.cards.map(c => `<details class="after-set" data-card="${e(c.id)}"><summary><strong>${e(c.name)}</strong> ${c.state === 'new' ? '<span class="badge badge-primary">not read yet</span>' : '<span class="muted small">· read</span>'}<br><span class="muted small">${inline(c.statement)}</span></summary><div class="atlas-card" data-card-body></div></details>`).join('')}</section>` : ''}
      <details class="surface exbook-example"><summary><strong>A worked example</strong> <span class="muted small">· read it first, or skip if you know it</span></summary><div class="prose">${markdown(f.example)}</div></details>
      </details>
      ${page.stages ? `<ol class="exbook-stages">${page.stages.map(s => `<li class="${s.current ? 'is-current' : ''} ${s.skipped ? 'is-skipped' : ''} ${s.done === s.total ? 'is-done' : ''}"><strong>${e(s.name)}</strong><span>${s.current ? 'you are here · ' : ''}${s.done} of ${s.total} done${s.skipped ? ' · rest skipped' : ''}</span>${s.skipped && s.done < s.total ? `<button class="link-btn small" type="button" data-unskip="${e(s.key)}">put them back</button>` : ''}</li>`).join('')}</ol>` : ''}
      <p class="step-actions exbook-nav">${page.prev ? `<a class="btn btn-ghost btn-sm" href="#/exbook/${e(family)}/${e(page.prev)}">← Previous</a>` : ''}
        <span class="muted small">${page.exercise ? `Question ${page.number} of ${page.of}${page.level ? ` · level ${page.level} of 5` : ''}` : ''}</span>
        ${page.next ? `<a class="btn btn-ghost btn-sm" href="#/exbook/${e(family)}/${e(page.next)}">Next →</a>` : ''}
        ${!page.at_frontier ? `<a class="btn btn-ghost btn-sm" href="#/exbook/${e(family)}">Back to where I was</a>` : ''}
        ${page.can_skip ? (() => { const i = page.stages.findIndex(s => s.current), to = page.stages.slice(i + 1).find(s => !s.skipped && s.done < s.total); return to ? `<button class="btn btn-secondary btn-sm" type="button" data-harder title="Skip the rest of “${e(page.stages[i].name)}”; they stay open below">Too easy? Go to “${e(to.name)}” →</button>` : ''; })() : ''}</p>
      ${page.extras && page.extras.length ? `<details class="muted small"><summary>${page.extras.length} skipped exercise${page.extras.length === 1 ? '' : 's'}, open any time</summary><p>${page.extras.map(x => `<a href="#/exbook/${e(family)}/${e(x.id)}">question ${x.number}</a> <span>(${e(x.stage)})</span>`).join(' · ')}</p></details>` : ''}
      ${page.exercise && (page.real || []).length ? `<p class="muted small">At the end: ${page.real.length} real problem${page.real.length === 1 ? '' : 's'} to code start to finish.</p>` : ''}
      <div data-ex></div>`;
    root.querySelectorAll('[data-unskip]').forEach(b => b.addEventListener('click', async () => {
      try { await ctx.post('/exbook/unskip', {family, stage: b.dataset.unskip}); ctx.toast('Back on the path.'); if (at) ctx.navigate('#/exbook/' + family); else load(); } catch (error) { ctx.toast(error.message, 'error'); }
    }));
    root.querySelector('[data-harder]')?.addEventListener('click', async () => {
      try {
        await ctx.post('/exbook/harder', {family, stage: page.stage});
        const i = page.stages.findIndex(s => s.current);
        const to = page.stages.slice(i + 1).find(s => !s.skipped && s.done < s.total);
        ctx.toast(`Skipped${to ? ` to “${to.name}”` : ''}. The ones you skipped keep their numbers and stay open below.`);
        if (at) ctx.navigate('#/exbook/' + family); else load();
      } catch (error) { ctx.toast(error.message, 'error'); }
    });
    // a card is fetched (and counted as read) the first time she opens it
    root.querySelectorAll('[data-card]').forEach(d => d.addEventListener('toggle', async () => {
      const body = d.querySelector('[data-card-body]');
      if (!d.open || body.dataset.loaded) return;
      body.dataset.loaded = '1'; body.textContent = 'Loading…';
      try { const c = await ctx.post('/atlas/open', {id: d.dataset.card}); if (!body.isConnected) return; body.innerHTML = blocks(c, {e, inline, markdown}); ctx.typeset?.(body); }
      catch (error) { body.textContent = ''; delete body.dataset.loaded; ctx.toast(error.message, 'error'); }
    }));
    const host = root.querySelector('[data-ex]');
    // the family's real problems: code each one start to finish and get it accepted, or set it aside for later
    const real = page.real || [];
    const openReal = real.filter(r => r.state === 'open');
    const cses = page.cses || [];
    if (!page.exercise && !openReal.length && cses.some(t => !t.done)) {
      // CSES problems that use the family: code each one on CSES, then tick it here
      host.innerHTML = `<section class="surface"><h2>Code it start to finish</h2>
        <p class="muted">CSES problems that use what you just drilled. Read the statement there, write the whole program, submit it on CSES, and tick it here once it is accepted. They stay here if you move on.</p>
        <ul class="plain-list practice">${cses.map(t => `<li><label class="choice"><input type="checkbox" data-cses="${e(t.url)}" ${t.done ? 'checked' : ''}><span><a href="${e(t.url)}" target="_blank" rel="noopener noreferrer">${e(t.title)}</a> <span class="muted small">· CSES</span></span></label></li>`).join('')}</ul>
        <p><a class="btn btn-secondary btn-sm" href="${page.next_family ? '#/exbook/' + e(page.next_family) : '#/exbook'}">On to the next family</a></p></section>`;
      host.querySelectorAll('[data-cses]').forEach(box => box.addEventListener('change', async () => {
        try { await ctx.post('/practice', {url: box.dataset.cses, done: box.checked}); } catch (error) { box.checked = !box.checked; ctx.toast(error.message, 'error'); }
      }));
      return;
    }
    if (!page.exercise && openReal.length) {
      host.innerHTML = `<section class="surface"><h2>Code it start to finish</h2>
        <p class="muted">Real problems built on what you just drilled. Read the statement on the site, write the whole program, and submit it there; derive checks your accepted submission. If one is too much today, set it aside: it stays here.</p>
        <ul class="exbook-real">${real.map(r => `<li><strong>${e(r.title)}</strong> <span class="muted small">· ${e(r.site)}${r.rating ? ' ' + r.rating : ''}</span>
          ${r.state === 'solved' ? '<span class="badge badge-primary">accepted</span>' : `<a class="btn btn-primary btn-sm" href="#" data-real="${e(r.id)}">Open it here</a> <a class="btn btn-ghost btn-sm" href="${e(r.url)}" target="_blank" rel="noopener">Statement</a> ${r.state === 'aside' ? '<span class="muted small">set aside</span>' : `<button class="btn btn-ghost btn-sm" type="button" data-aside="${e(r.id)}">Set aside</button>`}`}</li>`).join('')}</ul></section>`;
      host.querySelectorAll('[data-real]').forEach(b => b.addEventListener('click', async ev => {
        ev.preventDefault();
        try { const opened = await ctx.post('/problem/open', {id: b.dataset.real, family}); ctx.navigate('#/problem/' + opened.id); } catch (error) { ctx.toast(error.message, 'error'); }
      }));
      host.querySelectorAll('[data-aside]').forEach(b => b.addEventListener('click', async () => {
        try { const got = await ctx.post('/exbook/aside', {id: b.dataset.aside, family}); if (got.next_family) { ctx.toast('Set aside. On to the next family.'); ctx.navigate('#/exbook/' + got.next_family); } else load(); } catch (error) { ctx.toast(error.message, 'error'); }
      }));
      return;
    }
    if (!page.exercise) {
      // no finish screen: the family's practice is done, so the next family in the book follows at once
      ctx.toast('This family is done; it comes back in the review on later days. On to the next one.');
      ctx.navigate(page.next_family ? '#/exbook/' + page.next_family : '#/exbook');
      return;
    }
    exercise(ctx, host, page.exercise, 'practice', () => { if (at) ctx.navigate('#/exbook/' + family + (page.next ? '/' + page.next : '')); else load(); });
    if (page.done) root.querySelector('.exbook-nav')?.scrollIntoView({block: 'start'});            // once she has started, open at the question, not the reading
  }
  await load();
}

/* The book: every chapter, each family's move and worked example, then its cards in full. Read it before the exercises;
   the same page is printed to derive/assets/regional-book.pdf. A card seen here is not marked read (nothing is recorded). */
export async function renderExRead(ctx, only = null) {
  const {api, escape: e, inline, markdown} = ctx;
  const root = ctx.root;
  const page = await api('/exbook/book' + (only && only !== 'lessons' ? '/' + encodeURIComponent(only) : ''));
  if (ctx.root !== root) return;
  // a card's parts, in the order of the atlas, without the recall machinery
  const card = c => `<article class="book-card"><h4>${e(c.name)}</h4><p class="muted">${inline(c.statement)}</p>
    <p class="atlas-label">When to think of it</p><ul>${c.trigger.map(t => `<li>${inline(t)}</li>`).join('')}</ul>
    <p class="atlas-label">The idea</p>${markdown(c.idea)}<p class="atlas-label">A small example</p>${markdown(c.example)}
    <p class="atlas-label">The usual mistake</p><p>${inline(c.trap)}</p>${c.code ? `<p class="atlas-label">In code</p><pre>${e(c.code)}</pre>` : ''}</article>`;
  // a family's one-page lesson: a question as the title, one tiny case in a box, the move, the facts, three to try
  const lessonHtml = f => { const L = f.lesson; return L ? `<article class="lesson"><span class="no-print">${ctx.star('family', f.id)}</span><p class="eyebrow">${e(f.title)}</p><h1>${inline(L.title)}</h1>
        <div class="lesson-case">${inline(L.case)}</div>${markdown(L.body)}
        ${(L.spot || []).length ? `<p class="atlas-label">You'll see this in the statement</p><ul class="lesson-spot">${L.spot.map(x => `<li>${inline(x)}</li>`).join('')}</ul>` : ''}
        <p class="atlas-label">The facts</p><ul class="lesson-facts">${L.facts.map(x => `<li>${inline(x.line)}</li>`).join('')}</ul>
        <p class="atlas-label">Your turn</p><ol>${L.turn.map(t => `<li>${inline(t.q)}</li>`).join('')}</ol>
        <p class="lesson-answers small muted">Answers: ${L.turn.map((t, i) => `${i + 1}) ${inline(t.a)}`).join(' &nbsp; ')}</p></article>` : ''; };
  // the easy (cued) questions, solved: read here, so practice can start at the medium ones
  const worked = f => (f.worked || []).length ? `<p class="atlas-label">Warm-ups, solved</p><ol class="book-worked">${f.worked.map(w => `<li>${markdown(w.prompt)}<p><strong>Answer:</strong> ${inline(String(w.answer))}</p>${markdown(w.solution)}</li>`).join('')}</ol>` : '';
  const family = f => `<section class="book-family"><h3>${e(f.title)}</h3>${markdown(f.move)}<p class="atlas-label">Worked example</p>${markdown(f.example)}${f.cards.map(card).join('')}${worked(f)}
        <p class="no-print"><a class="btn ${only ? 'btn-primary' : 'btn-secondary btn-sm'}" href="#/exbook/${e(f.id)}">${only ? 'Read it: start the family' : 'Do this family'}</a></p></section>`;
  if (only === 'lessons') {
    // every family's one-page lesson, one per printed page, in the order she does them
    const byId = Object.fromEntries(page.chapters.flatMap(c => c.families).map(f => [f.id, f]));
    const all = (page.order || []).map(id => byId[id]).filter(f => f && f.lesson);
    root.innerHTML = all.map(f => lessonHtml(f)).join('');
    ctx.typeset?.(root);
    return;
  }
  if (only) {
    // one family's reading: a one-page lesson (its own PDF); the full cards and the solved easy questions fold below
    const f = page.chapters.flatMap(c => c.families)[0];
    if (!f) { root.innerHTML = '<p>No such family.</p>'; return; }
    const L = f.lesson;
    const lesson = lessonHtml(f);
    root.innerHTML = `<header class="page-head no-print"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a> · read before you start · <a href="/assets/book/${e(f.id)}.pdf" target="_blank" rel="noopener">as a PDF</a></p></div></header>
      ${lesson}
      <p class="no-print step-actions"><a class="btn btn-primary" href="#/exbook/${e(f.id)}">Start the family</a><button class="btn btn-ghost" type="button" data-lesson-tutor="${e(f.id)}">Ask a tutor about this lesson</button></p>
      ${L ? `<details class="surface no-print"><summary><strong>The full cards and the easy questions, solved</strong> <span class="muted small">· if you want more than the page</span></summary><div class="book-chapter">${family(f)}</div></details>` : `<div class="book-chapter">${family(f)}</div>`}`;
    root.querySelector('[data-lesson-tutor]')?.addEventListener('click', () => askTutor(ctx, {scope: 'lesson', id: f.id}));
    ctx.typeset?.(root);
    return;
  }
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a></p><h1>The book</h1>
      <p class="muted">The basics, chapter by chapter: read a family's part, then do it. <a href="/assets/regional-book.pdf" target="_blank" rel="noopener">The same as a PDF</a>.</p></div></header>
    <nav class="surface book-toc"><ol>${page.chapters.map(c => `<li><a href="#book-${e(c.id)}" data-jump>${e(c.title)}</a> <span class="muted small">· ${c.families.length} famil${c.families.length === 1 ? 'y' : 'ies'}</span></li>`).join('')}</ol></nav>
    ${page.chapters.map((c, i) => `<section class="book-chapter" id="book-${e(c.id)}"><h2>${i + 1}. ${e(c.title)}</h2>${c.about ? `<p class="muted">${inline(c.about)}</p>` : ''}
      ${c.families.map(family).join('')}</section>`).join('')}`;
  // the contents links scroll inside the page instead of changing the app's address
  root.querySelectorAll('[data-jump]').forEach(a => a.addEventListener('click', ev => { ev.preventDefault(); root.querySelector(a.getAttribute('href'))?.scrollIntoView(); }));
  ctx.typeset?.(root);
}

export async function renderExToday(ctx, at = null) {
  const {api, escape: e} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  async function load() {
    const page = await api('/exbook/today' + (at ? '/' + encodeURIComponent(at) : ''));
    if (!alive()) return;
    // no "of N" and no finish line: the sitting keeps adding questions for as long as she works
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a> · mixed sitting · ${page.done} done so far</p><h1>Keep going</h1>
      <p class="muted">A couple from each family before the regional, in turn, for as long as you like. The family is named after you answer.</p></div></header>
      <p class="step-actions exbook-nav">${page.prev ? `<a class="btn btn-ghost btn-sm" href="#/exbook/today/${page.prev}">← Previous</a>` : ''}
        ${page.number ? `<span class="muted small">Question ${page.number}</span>` : ''}
        ${page.next ? `<a class="btn btn-ghost btn-sm" href="#/exbook/today/${page.next}">Next →</a>` : ''}
        ${page.at_frontier ? '' : '<a class="btn btn-ghost btn-sm" href="#/exbook/today">Back to where I was</a>'}</p><div data-ex></div>`;
    const host = root.querySelector('[data-ex]');
    if (!page.exercise) { host.innerHTML = `<section class="surface"><h2>Every family is done</h2><p>There is nothing left to practise in the book. The mixed review brings exercises back on their days.</p><p><a class="btn btn-primary" href="#/exbook">Back to the book</a></p></section>`; return; }
    // after an earlier one, "Next" steps forward through the answered ones and then back to where she was
    exercise(ctx, host, page.exercise, 'practice', () => { if (at) ctx.navigate(page.next ? '#/exbook/today/' + page.next : '#/exbook/today'); else load(); });
  }
  await load();
}

export async function renderExReview(ctx) {
  const {api} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  async function load() {
    const page = await api('/exbook/review');
    if (!alive()) return;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a> · mixed review${page.left ? ` · ${page.left} left today` : ''}</p><h1>Which move is it?</h1>
      <p class="muted">Exercises from different families, with nothing saying which. Some need none of the usual moves.</p></div></header><div data-ex></div>`;
    const host = root.querySelector('[data-ex]');
    if (!page.exercise) { ctx.toast('Today\'s review is done. Carrying on with the mixed sitting.'); ctx.navigate('#/exbook/today'); return; }
    exercise(ctx, host, page.exercise, 'mixed', load);
  }
  await load();
}

/* A coding chapter: worked examples (dry run and full code, always open to read) and exercise sets of judged tasks, in order.
   The next unsolved task is marked; each task's own page has its reference solution for when you are stuck. */
export async function renderSections(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/sections');
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Learn to code it</p><h1>Coding chapters</h1>
    <p class="muted">A chapter per skill, like a textbook: worked examples with a dry run and full code, then exercises from easy to contest level.</p></div></header>
    <section class="surface"><ul class="rows">${page.sections.map(s => `<li class="row"><span class="row-main"><a class="row-title" href="#/section/${e(s.id)}">${e(s.title)}</a><span class="row-when">${e(s.intro)}${s.tasks ? ` · ${s.done} of ${s.tasks} solved` : ''}</span></span></li>`).join('')}</ul></section>`;
}

export async function renderSection(ctx, id) {
  const {api, escape: e, markdown} = ctx;
  const root = ctx.root;
  const sec = await api('/section/' + encodeURIComponent(id));
  const all = sec.parts.flatMap(p => p.tasks || []);
  const next = all.find(t => !t.solved);
  const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/sections">Coding chapters</a>${all.length ? ` · ${all.filter(t => t.solved).length} of ${all.length} solved` : ' · reading'}</p><h1>${e(sec.title)}</h1><p class="muted">${e(sec.intro)}</p></div></header>
    ${!all.length ? '' : next ? `<section class="surface today-next"><p class="eyebrow">Start here</p><p>${e(next.title)}</p><p><a class="btn btn-primary" href="#/task/${e(next.id)}">Open it</a></p></section>` : '<section class="surface"><p><strong>Every exercise in this chapter is solved.</strong></p></section>'}
    ${sec.parts.map(p => p.kind === 'example'
      ? `<section class="surface section-example"><h2>${e(p.title)}</h2>${markdown(p.body)}<details ${all.some(t => t.tried) ? '' : 'open'}><summary>The code</summary><pre class="tool-code">${e(p.code)}</pre></details></section>`
      : `<section class="surface"><h2>${e(p.title)}</h2>${p.note ? `<p class="muted small">${e(p.note)}</p>` : ''}<ol class="rows tool-rows">${p.tasks.map(t => `<li class="row${next && t.id === next.id ? ' is-current' : ''}"><span class="row-mark${t.solved ? ' is-done' : ''}">${t.solved ? tick : ''}</span><span class="row-main"><a class="row-title" href="#/task/${e(t.id)}">${e(t.title)}</a><span class="row-when">${t.solved ? 'solved' : t.tried ? 'tried' : ''}</span></span></li>`).join('')}</ol></section>`).join('')}
    ${all.length ? '<p class="muted small">Stuck on an exercise? Its page has "Show me the code": read it, close it, write your own, then do the next exercise without looking.</p>' : ''}`;
}

/* The exercise book: families of short checked exercises, practised in order (with a cue, no cue, find it yourself,
   with another move), and a mixed review on later days where no family is named. Solutions are always one click away. */
const pct = m => m.of ? `${m.right} of ${m.of}` : '–';

export async function renderExbook(ctx) {
  const {api, escape: e, inline} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  const page = await api('/exbook');
  if (!alive()) return;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Practise until it is easy</p><h1>Exercise book</h1>
    <p class="muted">Short exercises that make the small moves automatic, between the chains and real problems. Each family starts with a cue and takes it away step by step. Families you are good at come back later in a mixed review, with nothing saying which move it is.</p></div></header>
    <section class="surface ${page.review_due ? 'notice' : ''}"><p><strong>Mixed review:</strong> ${page.review_due ? `${page.review_due} exercise${page.review_due === 1 ? '' : 's'} due.` : 'nothing due today.'}</p>
      ${page.review_due ? '<p><a class="btn btn-primary" href="#/exbook/review">Start the review</a></p>' : '<p class="muted small">A family joins the review once you get three of its harder exercises right on the first try.</p>'}</section>
    <section class="surface"><table class="prose-table"><thead><tr><th>Family</th><th>Practice</th><th title="right on the first try, no hint, during practice">Doing the move</th><th title="right on the first try in the mixed review, with no family named">Picking it unlabelled</th><th title="judged tasks accepted">Using it in code</th><th></th></tr></thead><tbody>
      ${page.families.map(f => `<tr><td><strong>${e(f.title)}</strong><br><span class="muted small">${inline(f.move)}</span></td><td>${f.practice_total - f.practice_left} of ${f.practice_total}</td>
        <td>${pct(f.measures.execution)}</td><td>${pct(f.measures.recognition)}${f.in_review ? `<br><span class="muted small">next review ${e(f.next_review)}</span>` : ''}</td>
        <td>${pct(f.measures.application)}${f.tasks.length ? `<br>${f.tasks.map(t => `<a class="small" href="#/task/${e(t.id)}">${e(t.title)}</a>`).join(', ')}` : ''}</td>
        <td><a class="btn btn-secondary btn-sm" href="#/exbook/${e(f.id)}">${f.practice_left === f.practice_total ? 'Start' : f.practice_left ? 'Carry on' : 'Look again'}</a></td></tr>`).join('')}</tbody></table></section>`;
}

/* One exercise on screen: the prompt, an answer box (or options), check, a hint if there is one, and the solution. */
function exercise(ctx, host, item, mode, onNext) {
  const {post, escape: e, inline, markdown, toast} = ctx;
  const seed = [...item.id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7);
  const order = item.options ? item.options.map((_, k) => k).sort((a, b) => ((a * 37 + seed) % 11) - ((b * 37 + seed) % 11) || a - b) : null;
  let after = null, hintText = null, message = '';
  function paint() {
    host.innerHTML = `<section class="surface">${item.stage ? `<p class="eyebrow">${e(item.stage)}</p>` : ''}<div class="prose">${markdown(item.prompt)}</div>
      ${item.kind === 'choice' ? `<ul class="plain-list">${order.map(k => `<li><label class="choice"><input type="radio" name="pick" value="${k}" ${after ? 'disabled' : ''}><span>${inline(item.options[k])}</span></label></li>`).join('')}</ul>`
        : `<label class="field">${item.kind === 'list' ? 'Your answer (numbers separated by spaces)' : item.kind === 'formula' ? 'Your answer (a formula)' : 'Your answer'}<input type="text" data-answer autocomplete="off" spellcheck="false" ${after ? 'disabled' : ''}></label>`}
      ${after ? '' : `<p class="step-actions"><button class="btn btn-primary" type="button" data-check>Check</button>${item.has_hint && !hintText ? '<button class="btn btn-ghost btn-sm" type="button" data-hint>A hint</button>' : ''}<button class="btn btn-ghost btn-sm" type="button" data-show>Show the solution</button></p>`}
      ${message ? `<p class="inline-error" role="status">${e(message)}</p>` : ''}
      ${hintText ? `<p class="muted">${inline(hintText)}</p>` : ''}
      ${after ? `<div class="exbook-after"><p class="badge ${after.right ? 'badge-success' : ''}">${after.right ? 'Right' : 'The answer'}: ${e(Array.isArray(after.answer) ? after.answer.join(' ') : String(after.answer))}</p>
        ${after.family ? `<p class="muted small">This one was: <strong>${e(after.family)}</strong>.</p>` : ''}<div class="prose">${markdown(after.solution)}</div>
        <p><button class="btn btn-primary" type="button" data-next>Next</button></p></div>` : ''}</section>`;
    const $ = s => host.querySelector(s);
    $('[data-check]')?.addEventListener('click', async () => {
      const pick = host.querySelector('input[name=pick]:checked');
      const answer = item.kind === 'choice' ? (pick ? Number(pick.value) : null) : $('[data-answer]').value;
      if (answer === null || answer === '') return toast('Write an answer first.', 'error');
      try { const got = await post('/exbook/answer', {id: item.id, mode, answer}); if (got.right) { after = got; message = ''; } else message = got.message || 'Not yet.'; paint(); }
      catch (error) { toast(error.message, 'error'); }
    });
    $('[data-hint]')?.addEventListener('click', async () => { try { hintText = (await post('/exbook/hint', {id: item.id, mode})).hint; paint(); } catch (error) { toast(error.message, 'error'); } });
    $('[data-show]')?.addEventListener('click', async () => { try { after = await post('/exbook/show', {id: item.id, mode}); message = ''; paint(); } catch (error) { toast(error.message, 'error'); } });
    $('[data-next]')?.addEventListener('click', onNext);
    $('[data-answer]')?.addEventListener('keydown', ev => { if (ev.key === 'Enter') $('[data-check]')?.click(); });
  }
  paint();
}

export async function renderExFamily(ctx, family) {
  const {api, escape: e, markdown, inline} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  async function load() {
    const page = await api('/exbook/f/' + encodeURIComponent(family));
    if (!alive()) return;
    const f = page.family;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/exbook">Exercise book</a> · ${page.done} of ${page.total} done</p><h1>${e(f.title)}</h1><p class="muted">${inline(f.move)}</p></div></header>
      <details class="surface exbook-example" ${page.done ? '' : 'open'}><summary><strong>A worked example</strong> <span class="muted small">· read it first, or skip if you know it</span></summary><div class="prose">${markdown(f.example)}</div></details>
      <div data-ex></div>`;
    const host = root.querySelector('[data-ex]');
    if (!page.exercise) {
      host.innerHTML = `<section class="surface"><h2>Practice done</h2><p>The rest of this family comes back in the mixed review on later days, unlabelled. That is where picking the move without being told is measured.</p><p><a class="btn btn-primary" href="#/exbook">Back to the book</a></p></section>`;
      return;
    }
    exercise(ctx, host, page.exercise, 'practice', load);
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
    if (!page.exercise) { host.innerHTML = '<section class="surface"><p>Nothing left in today\'s review. Families come back on their own days.</p><p><a class="btn btn-primary" href="#/exbook">Back to the book</a></p></section>'; return; }
    exercise(ctx, host, page.exercise, 'mixed', load);
  }
  await load();
}

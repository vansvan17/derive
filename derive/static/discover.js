/* Discover: drills for what to try when you do not know the trick yet.
   An item goes: read the situation, write what you notice (saved before anything else shows), answer one checked question
   (a lens item first picks a view from a fixed menu), with hints one at a time. Then its own list of observations shows
   which ones help and which are dead ends, and she ticks the ones she had. */
const LEVEL = {alone: 'found alone', prompted: 'after a hint or a retry', shown: 'shown'};

export async function renderDiscoverList(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  const page = await api('/discover');
  if (!alive()) return;
  const t = page.totals;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Before the trick</p><h1>Discover</h1>
    <p class="muted">Short drills for the moment you do not know what to try. Write what you notice before anything else; then one question, with hints if you need them. What counts is how little help you needed.</p></div></header>
    <section class="surface"><dl class="evidence"><div><dt>Found alone</dt><dd>${t.alone}</dd></div><div><dt>After a hint or a retry</dt><dd>${t.prompted}</dd></div><div><dt>Shown</dt><dd>${t.shown}</dd></div></dl></section>
    ${page.kinds.filter(k => k.items.length).map(k => `<section class="surface"><h2>${e(k.label)}</h2><ul class="rows">${k.items.map(i => `<li class="row"><span class="row-mark${i.level ? ' is-done' : ''}"></span><span class="row-main"><a class="row-title" href="#/discover/${e(i.id)}">${e(i.title)}</a><span class="row-when">${i.level ? e(LEVEL[i.level]) + (i.hints ? ` · ${i.hints} hint${i.hints === 1 ? '' : 's'}` : '') : i.started ? 'started' : ''}</span></span></li>`).join('')}</ul></section>`).join('')}`;
}

export async function renderDiscover(ctx, id, after = null) {
  const {api, post, escape: e, markdown, inline, toast} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  let item = await api('/discover/' + encodeURIComponent(id));
  if (!alive()) return;
  // a choice question's options in a fixed shuffled order for this item, so option 0 is not always first
  const seed = [...id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7);
  const order = item.question.options ? item.question.options.map((_, k) => k).sort((a, b) => ((a * 37 + seed) % 11) - ((b * 37 + seed) % 11) || a - b) : null;

  function paint() {
    const q = item.question;
    const stage = !item.saved && item.kind !== 'counter' ? 'notice' : item.finished ? 'after' : 'ask';
    // 1. the situation; 2. her observations; 3. the question (with the view menu for a lens item); 4. what helped, after
    const notice = item.kind === 'counter' ? '' : `<section class="surface"><h2>What do you notice?</h2>
      <p class="muted small">Anything: what changes, what never changes, what happens if you do it twice, small cases, extremes. Useless ones count too; you will see which ones lead somewhere. One per line.</p>
      <textarea class="discover-notes" data-notes rows="6" spellcheck="false" ${stage !== 'notice' ? 'readonly' : ''}>${e(item.observations_text)}</textarea>
      ${stage === 'notice' ? '<p><button class="btn btn-primary" type="button" data-save-notes>Save, then show the question</button></p>' : ''}</section>`;
    const lens = item.kind !== 'lens' || stage === 'notice' ? '' : `<section class="surface"><h2>Which view makes it simple?</h2>
      <p class="muted small">The same menu on every item of this kind. Sometimes the answer is the last line.</p>
      <ul class="plain-list discover-lenses">${item.lenses.map((l, k) => `<li><label class="choice"><input type="radio" name="lens" value="${k}" ${item.lens_ok && (item.finished ? item.lens_answer === k : item.lens_tries.at(-1) === k) ? 'checked' : ''} ${item.lens_ok || item.finished ? 'disabled' : ''}><span>${e(l)}${item.lens_tries.includes(k) && !(item.lens_ok && item.lens_tries.at(-1) === k) ? ' <span class="muted small">(tried)</span>' : ''}</span></label></li>`).join('')}</ul>
      ${item.lens_ok || item.finished ? '<p class="muted small">Right view.</p>' : `<p class="step-actions"><button class="btn btn-secondary btn-sm" type="button" data-lens>Check this view</button>${item.hints.length < item.hints_total ? '<button class="btn btn-ghost btn-sm" type="button" data-hint>Make this smaller</button>' : ''}<button class="btn btn-ghost btn-sm" type="button" data-show>Show me</button></p>
        ${item.hints.length ? `<ol class="discover-hints">${item.hints.map(h => `<li>${inline(h)}</li>`).join('')}</ol>` : ''}`}</section>`;
    const asking = stage === 'notice' || (item.kind === 'lens' && !item.lens_ok && !item.finished) ? '' : `<section class="surface"><h2>The question</h2><div class="prose">${markdown(q.prompt)}</div>
      ${q.kind === 'choice' ? `<ul class="plain-list">${order.map(k => `<li><label class="choice"><input type="radio" name="pick" value="${k}" ${item.finished ? 'disabled' : ''}><span>${inline(q.options[k])}</span></label></li>`).join('')}</ul>`
        : `<label class="field">${q.kind === 'counterexample' ? `Your input (${e(q.format)})` : q.kind === 'list' ? 'Your answer (numbers separated by spaces)' : 'Your answer'}<input type="text" data-answer autocomplete="off" spellcheck="false" ${item.finished ? 'disabled' : ''}></label>`}
      ${item.finished ? `<p class="badge ${item.level === 'shown' ? '' : 'badge-success'}">${e(LEVEL[item.level])}${item.answer != null ? ` · the answer: ${e(Array.isArray(item.answer) ? item.answer.join(' ') : q.kind === 'choice' ? q.options[item.answer] : item.answer)}` : ''}</p>`
        : `<p class="step-actions"><button class="btn btn-primary" type="button" data-check>Check</button>${item.hints.length < item.hints_total ? `<button class="btn btn-ghost btn-sm" type="button" data-hint>Make this smaller</button>` : ''}<button class="btn btn-ghost btn-sm" type="button" data-show>Show me</button></p><p class="inline-error" data-message role="status"></p>`}
      ${item.hints.length ? `<ol class="discover-hints">${item.hints.map(h => `<li>${inline(h)}</li>`).join('')}</ol>` : ''}</section>`;
    const afterBox = stage !== 'after' ? '' : `<section class="surface"><h2>What helped, and what did not</h2>
      ${item.observations.length ? `<p class="muted small">Tick the ones you had written yourself, in any words.</p><ul class="plain-list discover-obs">${item.observations.map((o, k) => `<li class="${o.useful ? 'is-useful' : 'is-dead'}"><label class="choice"><input type="checkbox" data-had="${k}" ${item.had.includes(k) ? 'checked' : ''}><span><strong>${o.useful ? (o.key ? 'The key' : 'Useful') : 'Dead end'}:</strong> ${inline(o.text)}<br><span class="muted small">${inline(o.why)}</span></span></label></li>`).join('')}</ul>` : ''}
      <div class="prose">${markdown(item.showed)}</div>
      <p class="step-actions">${after ? `<a class="btn btn-primary" href="${e(after)}">Back to the session</a>` : '<a class="btn btn-primary" href="#/discover">All drills</a>'}</p></section>`;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow">${after ? '<a href="#/sprint">Five-hour session</a> · ' : '<a href="#/discover">Discover</a> · '}${e(item.kind_label)}</p><h1>${e(item.title)}</h1></div></header>
      <section class="surface reading"><div class="prose">${markdown(item.setup)}</div></section>${notice}${lens}${asking}${afterBox}`;
    wire();
  }
  // every button posts to the server and repaints from what it says back
  const send = async (path, body) => { try { const got = await post(path, {id, ...body}); item = got; return got.result; } catch (error) { toast(error.message, 'error'); return null; } };
  function wire() {
    const $ = s => root.querySelector(s);
    $('[data-save-notes]')?.addEventListener('click', async () => { await send('/discover/observe', {text: $('[data-notes]').value}); if (alive()) paint(); });
    $('[data-lens]')?.addEventListener('click', async () => {
      const pick = root.querySelector('input[name=lens]:checked');
      if (!pick) return toast('Pick one of the views.', 'error');
      const got = await send('/discover/lens', {choice: Number(pick.value)});
      if (alive()) { paint(); if (got && !got.right) toast('Not that one. What does the move do in that view? Try another.', 'error'); }
    });
    $('[data-check]')?.addEventListener('click', async () => {
      const q = item.question, pick = root.querySelector('input[name=pick]:checked');
      const answer = q.kind === 'choice' ? (pick ? Number(pick.value) : null) : $('[data-answer]').value;
      if (answer === null || answer === '') return toast('Write an answer first.', 'error');
      const got = await send('/discover/answer', {answer});
      if (!alive() || !got) return;
      if (got.right) { paint(); root.querySelector('.discover-obs, .prose:last-of-type')?.scrollIntoView({behavior: 'smooth', block: 'center'}); }
      else { const box = $('[data-message]'); if (box) box.textContent = got.message || 'Not yet. Try a small case by hand.'; }
    });
    $('[data-hint]')?.addEventListener('click', async () => { await send('/discover/hint', {}); if (alive()) paint(); });
    $('[data-show]')?.addEventListener('click', async () => {
      if (!await ctx.dialog({title: 'See it?', body: 'The item ends as "shown". That is fine: the point is to know which question would have cracked it.', confirm: 'Show me'})) return;
      await send('/discover/show', {}); if (alive()) paint();
    });
    root.querySelectorAll('[data-had]').forEach(box => box.addEventListener('change', () => {
      const had = [...root.querySelectorAll('[data-had]:checked')].map(b => Number(b.dataset.had));
      send('/discover/had', {had});
    }));
  }
  paint();
}

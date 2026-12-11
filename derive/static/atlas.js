/* Study mode: the idea atlas. One card per idea, read openly: when to think of it, the idea, a tiny worked example,
   the trap. A card that was read comes back a few days later with only its front shown, to be recalled from memory. */
import {pairBlock} from './pairs.js';

const STATE = {new: '', studied: '<span class="badge badge-success">read</span>', due: '<span class="badge badge-warning">recall due</span>'};

export async function renderAtlas(ctx, id) {
  if (id === 'review') return review(ctx);
  if (id) return card(ctx, id);
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/atlas');
  if (ctx.root !== root) return;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Study mode</p><h1>Idea atlas</h1>
    <p class="muted">Every idea as a card you can simply read: when to think of it, what it is, one small worked example, the usual mistake. Read a few, then recall them when they come back. Opening a card shows its name, so if you would rather derive an idea yourself, do its chain first.</p></div>
    <div>${page.due ? `<a class="btn btn-primary" href="#/atlas/review">Recall ${page.due} due</a>` : ''}</div></header>
    <section class="surface"><p><strong>${page.read} of ${page.total} cards read.</strong> ${page.due ? `${page.due} due to be recalled.` : 'Nothing due to be recalled right now.'}</p>
      <p class="muted small">A good day in study mode: read three cards, do one task or problem for each, then try one problem cold.</p>
      <p class="muted small">Cards marked <span class="badge">derive</span> are ideas better worked out yourself (number theory, invariants, counting arguments, games): their names stay hidden here until you derive them or choose to read. The rest are techniques to read and type.</p>
      <p class="atlas-key"><span><i class="atlas-dot"></i> not read yet</span><span><i class="atlas-dot is-studied"></i> read</span><span><i class="atlas-dot is-due"></i> recall due</span></p></section>
    <div class="atlas-grid">${page.groups.map(g => `<section class="atlas-area"><h2>${e(g.title)} <span>${g.cards.filter(c => c.state !== 'new').length} of ${g.cards.length}</span></h2>
      <ul class="atlas-rows">${g.cards.map((c, n) => `<li><span class="atlas-dot is-${c.state}" title="${c.state === 'new' ? 'not read yet' : c.state === 'due' ? 'recall due' : 'read'}"></span><a href="#/atlas/${e(c.id)}">${c.mode === 'derive' && !c.derived && c.state === 'new' ? `<span class="muted">Idea ${n + 1}, to derive</span>` : e(c.name)}</a>${c.mode === 'derive' && !c.derived ? ' <span class="badge">derive</span>' : ''}${c.handed ? ' <span class="badge">teammate</span>' : ''}${c.state === 'due' ? STATE.due : ''}</li>`).join('')}</ul></section>`).join('')}
      </div>
      <section class="surface"><h2>Techniques with code</h2><p class="muted small">The ${page.tools.length} Toolbox pages: when to reach for it, the idea, the code, a task. ${page.tools.filter(t => t.written).length} written. <a href="#/tools">Browse them by area, or search</a>.</p></section>`;
}

/* The parts of a card, each in its own block. `only` limits it to the front (for recall) or the back. */
export function blocks(c, {e, inline, markdown}, only = 'all') {
  const label = (n, text) => `<p class="atlas-label"><span class="atlas-num">${n}</span>${text}</p>`;
  const front = `<section class="atlas-block atlas-when">${label(1, 'When to think of it')}<ul>${c.trigger.map(t => `<li>${inline(t)}</li>`).join('')}</ul></section>`;
  const uses = `<section class="atlas-block atlas-uses">${label(4, 'The same idea in other clothes')}<ul>${c.uses.map(t => `<li>${inline(t)}</li>`).join('')}</ul></section>`;
  if (only === 'front') return front + uses;
  const back = `<section class="atlas-block atlas-idea">${label(2, 'The idea')}${markdown(c.idea)}</section>
    <section class="atlas-block atlas-example">${label(3, 'A small example')}${markdown(c.example)}</section>`;
  const tail = `<section class="atlas-block atlas-trap">${label(5, 'The usual mistake')}<p>${inline(c.trap)}</p></section>
    ${c.code ? `<section class="atlas-block atlas-code">${label(6, 'In code')}<pre>${e(c.code)}</pre></section>` : ''}`;
  // two cases side by side come before the idea itself: compare first, the principle after
  const pairs = pairBlock(c.pairs, {escape: e, markdown});
  return only === 'back' ? pairs + back + tail : front + pairs + back + uses + tail;
}

async function card(ctx, id) {
  const {post, escape: e, inline, markdown, toast} = ctx;
  const root = ctx.root;
  let c;
  try {
    // An idea that is better derived asks first: reading its card gives the idea away.
    const peek = await ctx.api('/atlas/' + encodeURIComponent(id));
    if (ctx.root !== root) return;
    if (peek.mode === 'derive' && peek.has_chain && !peek.derived && peek.state === 'new' && !sessionStorage.getItem('atlas-read-' + id)) {
      root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/atlas">Idea atlas</a></p><h1>An idea to derive</h1></div></header>
        <section class="surface reading"><p><strong>This one is better worked out yourself.</strong> It is a piece of reasoning, not a technique, and it sticks far better when you find it. Its chain of ${peek.climb ? peek.climb.of : ''} questions starts small and climbs.</p>
        <div class="step-actions"><a class="btn btn-primary" href="#/chain/${e(id)}">Derive it</a><button class="btn btn-ghost" type="button" data-read-anyway>Read the card anyway</button></div>
        <p class="muted small">Reading the card shows the idea and its name. That is fine when time is short; the card also comes back for recall either way.</p></section>`;
      root.querySelector('[data-read-anyway]').addEventListener('click', () => { sessionStorage.setItem('atlas-read-' + id, '1'); card(ctx, id); });
      return;
    }
    c = await post('/atlas/open', {id});
  } catch (error) { root.innerHTML = `<section class="surface"><p>${e(error.message)}</p><p><a href="#/atlas">Back to the atlas</a></p></section>`; return; }
  if (ctx.root !== root) return;
  const state = t => t.state === 'solved' ? ' <span class="badge badge-success">solved</span>' : t.state === 'open' ? ' <span class="badge badge-primary">open</span>' : t.state === 'gave up' ? ' <span class="badge">given up</span>' : '';
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/atlas">Idea atlas</a></p><h1>${e(c.name)}</h1><p class="muted">${inline(c.statement)}</p></div></header>
    <div class="atlas-card">${blocks(c, {e, inline, markdown})}</div>
    ${c.worked.length ? `<section class="surface"><h2>Real problems, worked</h2><p class="muted small">Easier Codeforces problems where this idea is the key. Read the statement on Codeforces, then open how it falls.</p>
      ${c.worked.map(w => `<details class="after-set"><summary><a href="${e(w.url)}" target="_blank" rel="noopener noreferrer">${e(w.title)}</a> <span class="muted small">· rated ${e(w.rating)}</span> · how it falls</summary><ol class="observations">${w.observations.map(o => `<li>${inline(o)}</li>`).join('')}</ol></details>`).join('')}</section>` : ''}
    <section class="surface"><h2>Now use it, from easy to hard</h2>
      ${c.climb ? `<h3>1. Warm up</h3><p><a class="btn btn-secondary btn-sm" href="#/chain/${e(c.id)}">Its ${c.climb.of} questions</a> <span class="muted small">The first ${c.climb.warm} are the warm-up; the last ${c.climb.hard} are the hard part, and the chain counts as done only after them. ${c.climb.done} of ${c.climb.of} done.</span></p>` : ''}
      ${c.tasks.length ? `<h3>2. Write it: tasks judged here</h3><ul class="plain-list">${c.tasks.map(t => `<li><a href="${e(t.href)}">${e(t.title)}</a></li>`).join('')}</ul>` : ''}
      ${c.problems.length ? `<h3>3. Codeforces problems that need it, easiest first</h3><details class="after-set"><summary>${c.problems.length} problem${c.problems.length === 1 ? '' : 's'} (opening this list tells you their topic)</summary>
        <p class="muted small">Solve hands these out without a topic, which is how a solve counts as cold. One you open from here counts as applied instead, and on its page you can study how it falls before writing it. Leave the list closed if you would rather meet them cold.</p>
        <ul class="plain-list">${c.problems.map(p => `<li><button class="link-btn" type="button" data-open-problem="${e(p.id)}">${e(p.title)}</button> <span class="muted small">· rated ${e(p.rating)}</span>${state(p)}</li>`).join('')}</ul></details>` : ''}
      ${(c.cf || []).length ? `<h3>On Codeforces, for practice</h3><p class="muted small">Real problems that use it. Not part of Solve and not counted.</p><ul class="plain-list">${c.cf.map(q => `<li><a href="${e(q.url)}" target="_blank" rel="noopener noreferrer">${e(q.title)}</a> <span class="muted small">· ${e(q.code)} · rated ${e(q.rating)}</span></li>`).join('')}</ul>` : ''}
      ${!c.tasks.length && !c.problems.length ? '<p class="muted">No task or problem is tied to this idea yet.</p>' : ''}
</section>
    <p class="muted small">This card comes back in a few days with only its top part showing, for you to recall the rest.</p>`;
  root.querySelectorAll('[data-open-problem]').forEach(b => b.addEventListener('click', async () => {
    try { const opened = await post('/problem/open', {id: b.dataset.openProblem, idea: c.id}); ctx.navigate('#/problem/' + opened.id); } catch (error) { toast(error.message, 'error'); }
  }));
}

async function review(ctx) {
  const {api, post, escape: e, inline, markdown, toast} = ctx;
  const root = ctx.root;
  const draw = async page => {
    if (ctx.root !== root) return;
    if (!page.card) { root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/atlas">Idea atlas</a></p><h1>Recall</h1></div></header><section class="surface"><p><strong>Nothing is due.</strong> Cards come back 3 days after you read them, then after 7, 14 and 30 days if you knew them.</p><p><a class="btn btn-secondary" href="#/atlas">Back to the atlas</a></p></section>`; return; }
    const c = page.card;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow"><a href="#/atlas">Idea atlas</a> · ${page.left} due</p><h1>Recall</h1>
      <p class="muted">Which idea is this? Say or write its name, the idea, one small example and the usual mistake before you look. Then judge yourself honestly.</p></div></header>
      <div class="atlas-card">${blocks(c, {e, inline, markdown}, 'front')}</div>
      <section class="surface reading"><label class="field">Your recall (not checked, only for you)<textarea rows="4" spellcheck="false" placeholder="The idea in two lines, and a tiny example"></textarea></label>
        <div class="step-actions"><button class="btn btn-primary" type="button" data-show>Show the card</button></div></section><div data-back></div>`;
    root.querySelector('[data-show]').addEventListener('click', async event => {
      event.target.disabled = true;
      const full = await api('/atlas/' + encodeURIComponent(c.id));
      if (ctx.root !== root) return;
      root.querySelector('[data-back]').innerHTML = `<div class="atlas-card"><p class="eyebrow">The card</p><h2>${e(full.name)}</h2>${blocks(full, {e, inline, markdown}, 'back')}</div><section class="surface reading">
        <div class="step-actions"><button class="btn btn-primary" type="button" data-rate="1">I had it</button><button class="btn btn-secondary" type="button" data-rate="">I did not have it</button></div>
        <p class="muted small">"I had it" brings the card back after a longer gap. "I did not" brings it back tomorrow.</p></section>`;
      ctx.typeset?.(root);
      root.querySelectorAll('[data-rate]').forEach(b => b.addEventListener('click', async () => {
        try { await draw(await post('/atlas/rate', {id: c.id, knew: !!b.dataset.rate})); window.scrollTo(0, 0); } catch (error) { toast(error.message, 'error'); }
      }));
    });
    ctx.typeset?.(root);
  };
  await draw(await api('/atlas/review'));
}

/* Revise: everything you starred, as cards. A card shows its front; the back appears when you ask for it,
   and only exists for things you have finished. No due dates and no scores: you decide what to look at. */

export async function renderRevise(ctx) {
  const {api, post, escape: e, icon, inline, markdown, star, toast, dialog} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  let page = await api('/revise');
  if (!alive()) return;
  let filter = '', one = false, order = [], at = 0, editing = null;      // editing: null, 'new', or the id of one of her own cards
  const open = new Set();
  // Markdown, plus code between lines of three backticks shown as a code block (her own cards use it for templates).
  const rich = text => String(text || '').split(/^```[^\n]*$/m).map((piece, n) => n % 2 ? `<pre class="card-code">${e(piece.replace(/^\n|\n$/g, ''))}</pre>` : piece.trim() ? markdown(piece) : '').join('');
  const key = c => c.kind + ':' + c.ref;
  const shown = () => page.cards.filter(c => !filter || c.kind === filter);
  const shuffle = list => { const a = list.map(key); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  const part = b => `<div class="card-part"><h4>${e(b.label)}</h4>${b.list ? `<ol>${b.list.map(x => `<li>${inline(x)}</li>`).join('')}</ol>` : b.code != null ? `<pre class="card-code">${e(b.code)}</pre>` : b.plain != null ? `<p>${e(b.plain)}</p>` : `<div>${rich(b.text)}</div>`}</div>`;
  const card = (c, big) => { const k = key(c), flipped = open.has(k);
    return `<article class="surface revise-card ${big ? 'is-big' : ''}" data-card="${e(k)}">
      <div class="revise-head"><p class="eyebrow">${e(c.label)} · ${e(c.title)}</p>${c.own ? '' : star(c.kind, c.ref)}</div>
      ${c.my_note ? `<p class="card-mine"><span class="muted small">Your note</span>${e(c.my_note)}</p>` : ''}
      ${c.note != null ? (c.note.trim() ? `<pre class="card-note">${e(c.note)}</pre>` : '<p class="muted">These notes are empty.</p>') : `<div class="step-prompt">${rich(c.front)}</div>`}
      ${c.options ? `<ol class="card-options" type="A">${c.options.map(o => `<li>${inline(o)}</li>`).join('')}</ol>` : ''}
      ${c.url ? `<p><a class="btn btn-secondary btn-sm" href="${e(c.url)}" target="_blank" rel="noopener noreferrer">${icon('external')}Read it on ${e(c.site)}</a></p>` : ''}
      ${c.back && flipped ? `<div class="card-back">${c.back.map(part).join('')}</div>` : ''}
      <div class="step-actions">${c.back ? `<button class="btn ${flipped ? 'btn-ghost' : 'btn-primary'} btn-sm" type="button" data-flip="${e(k)}">${flipped ? 'Hide the back' : 'Show the back'}</button>` : ''}
        ${c.own ? `<button class="btn btn-ghost btn-sm" type="button" data-own-edit="${e(c.ref)}">Edit</button><button class="btn btn-ghost btn-sm" type="button" data-own-remove="${e(c.ref)}">Delete</button>` : `<a class="btn btn-ghost btn-sm" href="${e(c.link)}">Open it</a>`}${c.back || c.note != null || c.own ? '' : `<span class="muted small">${page.locked ? 'The back is hidden while a contest runs.' : c.finished ? '' : 'Not finished yet, so there is no back.'}</span>`}</div></article>`; };

  // The form for a card of her own: anything worth remembering, with no question behind it.
  const form = () => { const c = editing && editing !== 'new' ? page.cards.find(x => x.own && x.ref === editing) : null, v = c ? c.raw : {title: '', front: '', back: ''};
    return `<section class="surface"><h2>${c ? 'Edit your card' : 'A card of your own'}</h2>
      <p class="muted small">Anything you want to remember: a template, a mistake you keep making, a formula, a checklist for contests. Markdown works, code goes between lines of three backticks, and maths goes between dollar signs.</p>
      <form data-own><label class="field">Title<input class="input" name="title" maxlength="200" value="${e(v.title)}" placeholder="Before I submit"></label>
        <label class="field">Front<textarea class="input" name="front" rows="5" spellcheck="false" placeholder="What you want to see first">${e(v.front)}</textarea></label>
        <label class="field">Back (optional: shown when you ask for it)<textarea class="input" name="back" rows="5" spellcheck="false" placeholder="The answer, the code, the reason">${e(v.back)}</textarea></label>
        <div class="step-actions"><button class="btn btn-primary btn-sm">${c ? 'Save' : 'Add the card'}</button><button class="btn btn-ghost btn-sm" type="button" data-own-cancel>Cancel</button></div></form></section>`; };
  function wireOwn() {
    root.querySelector('[data-own-new]')?.addEventListener('click', () => { editing = 'new'; paint(); root.querySelector('[data-own] input')?.focus(); });
    root.querySelector('[data-own-cancel]')?.addEventListener('click', () => { editing = null; paint(); });
    root.querySelector('[data-own]')?.addEventListener('submit', async event => {
      event.preventDefault();
      const f = new FormData(event.target);
      try { page = await post('/revise/own', {act: editing === 'new' ? 'add' : 'edit', id: editing === 'new' ? null : Number(editing), title: f.get('title'), front: f.get('front'), back: f.get('back')}); editing = null; order = []; paint(); toast('Saved.'); }
      catch (error) { toast(error.message, 'error'); }
    });
    root.querySelectorAll('[data-own-edit]').forEach(b => b.addEventListener('click', () => { editing = b.dataset.ownEdit; paint(); window.scrollTo(0, 0); }));
    root.querySelectorAll('[data-own-remove]').forEach(b => b.addEventListener('click', async () => {
      if (!await dialog({title: 'Delete this card?', body: 'It is your own card and it cannot be brought back.', confirm: 'Delete', danger: true})) return;
      try { page = await post('/revise/own', {act: 'remove', id: Number(b.dataset.ownRemove)}); order = []; paint(); } catch (error) { toast(error.message, 'error'); }
    }));
  }
  function paint() {
    const list = shown();
    const head = `<header class="page-head"><div><p class="eyebrow">What you starred</p><h1>Revise</h1><p class="muted">Star a question, a problem, a task, a Toolbox page or your scratch notes with the <span class="inline-icon">${icon('star')}</span> button on its page, and it is kept here as a card, with the note you write when you star it. Click a card's star to edit the note or remove it. The back of a card is only there for things you have finished. You can also write cards of your own.</p></div><div><button class="btn btn-primary" type="button" data-own-new>Add your own card</button></div></header>${editing ? form() : ''}`;
    if (!page.cards.length) { root.innerHTML = head + `<section class="surface empty-state"><h2>Nothing starred yet</h2><p>Look for the star next to a chain question, a puzzle, a problem title, a task title, or your notes.</p><p>Or write a card of your own with the button above.</p><a class="btn btn-secondary" href="#/derive">Go to a chain</a></section>`; wireOwn(); return; }
    const chips = `<div class="puzzle-sets" role="tablist"><button class="btn ${filter ? 'btn-secondary' : 'btn-primary'} btn-sm" type="button" data-filter="">All · ${page.cards.length}</button>${page.kinds.filter(k => k.count).map(k => `<button class="btn ${filter === k.id ? 'btn-primary' : 'btn-secondary'} btn-sm" type="button" data-filter="${e(k.id)}">${e(k.label)} · ${k.count}</button>`).join('')}
      <span class="spacer"></span><button class="btn btn-secondary btn-sm" type="button" data-one>${one ? 'Show them all' : 'One at a time, shuffled'}</button></div>`;
    let body;
    if (one) {
      order = order.filter(k => list.some(c => key(c) === k)); if (!order.length) { order = shuffle(list); at = 0; }
      at = Math.min(at, order.length - 1);
      const current = list.find(c => key(c) === order[at]);
      body = `${card(current, true)}<div class="puzzle-nav"><button class="btn btn-ghost btn-sm" type="button" data-step="-1" ${at ? '' : 'disabled'}>← Previous</button><span class="muted small">${at + 1} of ${order.length}</span><button class="btn btn-ghost btn-sm" type="button" data-step="1" ${at < order.length - 1 ? '' : 'disabled'}>Next →</button></div>`;
    } else body = list.length ? `<div class="revise-grid">${list.map(c => card(c, false)).join('')}</div>` : '<p class="muted">Nothing of this kind is starred.</p>';
    root.innerHTML = head + (page.locked ? '<p class="muted small">A contest is running, so the backs of the cards are hidden until it ends.</p>' : '') + chips + body;
    root.querySelectorAll('[data-filter]').forEach(b => b.addEventListener('click', () => { filter = b.dataset.filter; order = []; paint(); }));
    root.querySelector('[data-one]').addEventListener('click', () => { one = !one; order = []; open.clear(); paint(); });
    root.querySelectorAll('[data-flip]').forEach(b => b.addEventListener('click', () => { open.has(b.dataset.flip) ? open.delete(b.dataset.flip) : open.add(b.dataset.flip); paint(); }));
    root.querySelectorAll('[data-step]').forEach(b => b.addEventListener('click', () => { at += Number(b.dataset.step); paint(); window.scrollTo(0, 0); }));
    wireOwn();
  }
  // A card that is unstarred here goes away once the server has dropped it.
  const onStar = async () => { page = await api('/revise'); if (alive()) paint(); };
  document.addEventListener('derive-star', onStar);
  ctx.onCleanup(() => document.removeEventListener('derive-star', onStar));
  paint();
}

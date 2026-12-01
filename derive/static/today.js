/* Today's training: the day's work, set by the app from what the regional rewards. Nothing is locked, but nothing
   is forgotten either: what is left undone comes back tomorrow, marked as owed. */
import {sittingAdopt} from './session.js';

const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span class="sr-only">Done</span>';

export async function renderToday(ctx) {
  const {api, post, escape: e, toast} = ctx;
  const root = ctx.root;
  const draw = page => {
    const left = page.total - page.done;
    const countdown = page.days_left === null ? '' : page.days_left > 0 ? `${page.days_left} day${page.days_left === 1 ? '' : 's'} to the regional.` : page.days_left === 0 ? 'The regional is today.' : '';
    const row = t => `<li class="row"><span class="row-mark${t.done ? ' is-done' : ''}">${t.done ? tick : ''}</span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a>
      ${t.owed && !t.done ? `<span class="badge badge-warning">owed since ${e(t.owed)}</span>` : ''}<span class="row-when">${e(t.label)}${t.progress ? ' · ' + e(t.progress) : ''}</span></span></li>`;
    const up = u => `<li class="row"><span class="row-mark${u.done ? ' is-done' : ''}">${u.done ? tick : ''}</span><span class="row-main">${u.url ? `<a class="row-title" href="${e(u.url)}" target="_blank" rel="noopener noreferrer">${e(u.title)}</a>` : `<span class="row-title">${e(u.title)}</span>`}
      <span class="row-when">from ${e(u.added)}${u.done ? ' · solved ' + e(u.done) : ''} · <button class="btn btn-ghost btn-sm" type="button" data-up-done="${u.id}" data-on="${u.done ? '' : '1'}">${u.done ? 'Not solved after all' : 'I solved it'}</button> <button class="btn btn-ghost btn-sm" type="button" data-up-remove="${u.id}">Remove</button></span></span></li>`;
    const open = page.upsolve.filter(u => !u.done), closed = page.upsolve.filter(u => u.done);
    const day = d => `<li><span class="muted small">${e(d.date)}</span> ${d.contest ? '<span class="badge badge-success">contest</span>' : d.done >= d.total ? '<span class="badge badge-success">all done</span>' : `<span class="badge">${d.done} of ${d.total}</span>`}</li>`;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow">${e(page.date)}${countdown ? ' · ' + e(countdown) : ''}</p><h1>Today</h1>
      <p class="muted">The day's work, in order. It is chosen for you from what decided ranks at past regionals: operations and invariants, constructions, number theory and greedy first. Work down the list.</p></div>
      <div>${page.plan.length ? '<button class="btn btn-primary" type="button" data-sit-today>Start a sitting on this</button>' : ''}</div></header>
      <section class="surface ${left ? 'notice' : ''}"><p><strong>${page.done} of ${page.total} done.</strong> ${e(page.say)}</p>
        <p class="muted small">${page.streak ? `${page.streak} full day${page.streak === 1 ? '' : 's'} in a row.` : 'No full day yet. Today can be the first.'}</p></section>
      <section class="surface">${page.contest ? '<p class="muted small">Optional today:</p>' : ''}<ul class="rows tool-rows">${page.items.map(row).join('')}</ul>
        <p class="step-actions"><button class="btn btn-secondary btn-sm" type="button" data-contest="${page.contest ? '' : '1'}">${page.contest ? 'Not a contest day after all' : 'Today is a contest day'}</button>
        ${page.contest_yesterday ? '' : '<button class="btn btn-ghost btn-sm" type="button" data-contest-yesterday>Yesterday was a contest day</button>'}
        <span class="muted small">On a contest day the contest is the work. The day counts as full and nothing from it is owed.</span></p></section>
      ${page.comeback.cards || page.comeback.code.length ? `<section class="surface"><h2>Come back to</h2>
        <p class="muted small">Things you read in study mode, due to be done from memory. Not counted in the day.</p>
        <ul class="rows tool-rows">${page.comeback.cards ? `<li class="row"><span class="row-mark"></span><span class="row-main"><a class="row-title" href="#/atlas/review">Recall ${page.comeback.cards} idea card${page.comeback.cards === 1 ? '' : 's'}</a><span class="row-when">Idea atlas</span></span></li>` : ''}
        ${page.comeback.code.map(t => `<li class="row"><span class="row-mark"></span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">Press Reset code, then write it again without looking</span></span></li>`).join('')}</ul></section>` : ''}
      <section class="surface"><h2>Upsolve</h2>
        <p class="muted small">Problems from a contest that you did not solve in time. Add them here straight after the contest and solve them within a few days, without the editorial if you can. This list is yours: it is not counted in the day, the streak or your level.</p>
        ${open.length ? `<ul class="rows tool-rows">${open.map(up).join('')}</ul>` : '<p class="muted">Nothing waiting.</p>'}
        <form data-up-add class="step-actions"><label class="muted small">Problem <input type="text" name="title" maxlength="120" placeholder="Contest and letter, or its name" required></label>
          <label class="muted small">Link (optional) <input type="url" name="url" maxlength="300" placeholder="https://"></label><button class="btn btn-secondary btn-sm">Add</button></form>
        ${closed.length ? `<details><summary class="muted small">${closed.length} solved</summary><ul class="rows tool-rows">${closed.slice().reverse().map(up).join('')}</ul></details>` : ''}</section>
      <section class="surface"><h2>The regional</h2><form data-date class="step-actions"><label class="muted small">Date of the regional <input type="date" name="date" value="${e(page.regional_date)}"></label><button class="btn btn-secondary btn-sm">Save</button></form>
        ${page.past.length ? `<h2 style="margin-top:1rem">Earlier days</h2><ul class="plain-list">${page.past.map(day).join('')}</ul>` : ''}</section>`;
    root.querySelector('[data-date]').addEventListener('submit', async event => {
      event.preventDefault();
      try { draw(await post('/training/date', {date: new FormData(event.target).get('date')})); toast('Saved.'); } catch (error) { toast(error.message, 'error'); }
    });
    const send = async (path, body) => { try { draw(await post(path, body)); } catch (error) { toast(error.message, 'error'); } };
    root.querySelector('[data-contest]').addEventListener('click', event => send('/training/contest', {on: !!event.currentTarget.dataset.contest}));
    root.querySelector('[data-contest-yesterday]')?.addEventListener('click', () => send('/training/contest', {on: true, yesterday: true}));
    root.querySelector('[data-up-add]').addEventListener('submit', event => { event.preventDefault(); const f = new FormData(event.target); send('/training/upsolve', {act: 'add', title: f.get('title'), url: f.get('url')}); });
    root.querySelectorAll('[data-up-done]').forEach(b => b.addEventListener('click', () => send('/training/upsolve', {act: 'done', id: Number(b.dataset.upDone), on: !!b.dataset.on})));
    root.querySelectorAll('[data-up-remove]').forEach(b => b.addEventListener('click', () => send('/training/upsolve', {act: 'remove', id: Number(b.dataset.upRemove)})));
    root.querySelector('[data-sit-today]')?.addEventListener('click', async () => {
      try {
        const next = await post('/session/start', {minutes: 120, goal: "Today's training, in the order on the Today page.", plan: page.plan, say: ''});
        sittingAdopt(next);
        if (next.stage) ctx.navigate(next.stage.href);
      } catch (error) { toast(error.message, 'error'); }
    });
  };
  const page = await api('/training');
  if (ctx.root !== root) return;
  draw(page);
}

/* On the map: one line saying how much of today is left, so opening the app never hides it. */
export function todayBanner(ctx, brief) {
  if (!brief || brief.done >= brief.total || !ctx.root) return;
  const left = brief.total - brief.done;
  const box = document.createElement('section');
  box.className = 'surface notice';
  box.innerHTML = `<p><strong>Today's training: ${left} of ${brief.total} still to do${brief.owed ? `, ${brief.owed} of them owed from an earlier day` : ''}.</strong>${brief.days_left > 0 ? ` ${brief.days_left} days to the regional.` : ''} <a class="btn btn-primary btn-sm" href="#/today">Open today</a></p>`;
  const head = ctx.root.querySelector('.page-head');
  if (head) head.after(box); else ctx.root.prepend(box);
}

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
    const day = d => `<li><span class="muted small">${e(d.date)}</span> ${d.done >= d.total ? '<span class="badge badge-success">all done</span>' : `<span class="badge">${d.done} of ${d.total}</span>`}</li>`;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow">${e(page.date)}${countdown ? ' · ' + e(countdown) : ''}</p><h1>Today</h1>
      <p class="muted">The day's work, in order. It is chosen for you from what decided ranks at past regionals: operations and invariants, constructions, number theory and greedy first. Work down the list.</p></div>
      <div>${page.plan.length ? '<button class="btn btn-primary" type="button" data-sit-today>Start a sitting on this</button>' : ''}</div></header>
      <section class="surface ${left ? 'notice' : ''}"><p><strong>${page.done} of ${page.total} done.</strong> ${e(page.say)}</p>
        <p class="muted small">${page.streak ? `${page.streak} full day${page.streak === 1 ? '' : 's'} in a row.` : 'No full day yet. Today can be the first.'}</p></section>
      <section class="surface"><ul class="rows tool-rows">${page.items.map(row).join('')}</ul>
        <p class="muted small">Once a week, replace the two Solve problems with a full mock: a Predictions set or a past regional, five hours, no help.</p></section>
      <section class="surface"><h2>The regional</h2><form data-date class="step-actions"><label class="muted small">Date of the regional <input type="date" name="date" value="${e(page.regional_date)}"></label><button class="btn btn-secondary btn-sm">Save</button></form>
        ${page.past.length ? `<h2 style="margin-top:1rem">Earlier days</h2><ul class="plain-list">${page.past.map(day).join('')}</ul>` : ''}</section>`;
    root.querySelector('[data-date]').addEventListener('submit', async event => {
      event.preventDefault();
      try { draw(await post('/training/date', {date: new FormData(event.target).get('date')})); toast('Saved.'); } catch (error) { toast(error.message, 'error'); }
    });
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

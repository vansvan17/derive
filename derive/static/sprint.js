/* The five-hour session: one page, the blocks in order, each ticked by the app as it is finished.
   Only the current block is open to press; the rest are listed so the whole shape of the session is visible. */
const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span class="sr-only">Done</span>';
const hours = m => m >= 60 ? `${Math.floor(m / 60)} h ${m % 60 ? `${m % 60} min` : ''}`.trim() : `${m} min`;

export async function renderSprint(ctx) {
  const {api, post, escape: e, toast} = ctx;
  const root = ctx.root, alive = () => ctx.root === root;
  let page = await api('/sprint');
  if (!alive()) return;

  function paint() {
    const percent = Math.round(100 * page.done / page.total);
    // one row per block: its mark, title, plan time, what it is for, and the button for the block that is current
    const rows = page.items.map((it, k) => {
      const button = !it.current || !page.started ? ''
        : it.kind === 'break' ? '<button class="btn btn-primary btn-sm" type="button" data-break>Break taken</button>'
        : it.kind === 'problem' && !it.opened ? `<button class="btn btn-primary btn-sm" type="button" data-open="${e(it.id)}">Open it</button>`
        : it.locked ? '<span class="muted small">Opens when the first block is done.</span>'
        : `<a class="btn btn-primary btn-sm" href="${e(it.href)}">${it.kind === 'discover' ? (it.progress.startsWith('0 ') ? 'Start' : 'Next item') : it.progress && !it.progress.startsWith('0 ') ? 'Carry on' : 'Start'}</a>`;
      const state = it.done ? (it.kind === 'problem' ? (it.solved ? 'Solved.' : 'Finished.') : 'Done.') : (it.progress || '');
      return `<li class="row sprint-row${it.current ? ' is-current' : ''}${it.done ? ' is-finished' : ''}"><span class="row-mark${it.done ? ' is-done' : ''}">${it.done ? tick : k + 1}</span>
        <span class="row-main"><span class="row-title">${e(it.title)}</span><span class="row-when">${hours(it.minutes)}${state ? ` · ${e(state)}` : ''}</span>
        ${it.current && it.note ? `<span class="muted small sprint-note">${e(it.note)}</span>` : ''}</span><span class="sprint-act">${button}</span></li>`;
    }).join('');
    const s = page.summary;
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow">One sitting, about ${hours(page.minutes_planned)}</p><h1>Five-hour session</h1>
      <p class="muted">Training what to try when you do not know the trick: noticing things, finding the view, switching the count, breaking claims, then four real problems with less and less help. Do the blocks in order; each ticks itself when you finish it. The measure is how little help you need, not how many you solve.</p></div></header>
      <section class="surface"><div class="sprint-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${page.total}" aria-valuenow="${page.done}"><span style="width:${percent}%"></span></div>
        <p class="muted small">${page.done} of ${page.total} blocks done${page.started ? ` · ${hours(page.minutes_so_far)} since you started` : ''}</p>
        ${page.started ? '' : '<p><button class="btn btn-primary" type="button" data-start>Start the session</button></p>'}
        <ol class="rows tool-rows sprint-list">${rows}</ol></section>
      ${page.finished && s ? `<section class="surface sprint-done"><h2>Done. All of it.</h2>
        <p>${hours(s.minutes)} from start to finish, ${s.drills} drills and ${s.problems.length} real problems.</p>
        <h3>How much help you needed</h3>
        <table class="prose-table"><thead><tr><th></th><th>Found alone</th><th>After a hint</th><th>Shown</th><th>Hints opened</th></tr></thead><tbody>
          <tr><td>First half of the drills</td><td>${s.first.alone}</td><td>${s.first.prompted}</td><td>${s.first.shown}</td><td>${s.first.hints}</td></tr>
          <tr><td>Second half</td><td>${s.second.alone}</td><td>${s.second.prompted}</td><td>${s.second.shown}</td><td>${s.second.hints}</td></tr></tbody></table>
        ${s.problems.length ? `<ul class="plain-list">${s.problems.map(q => `<li><strong>${e(q.title)}</strong>: ${q.solved ? 'solved' : 'given up'}, help needed: ${e(q.help)}${q.cause ? `, what got in the way: ${e(q.cause)}` : ''}</li>`).join('')}</ul>` : ''}
        <p class="muted small">That is a full day of real training. Rest now.</p></section>` : ''}`;
    root.querySelector('[data-start]')?.addEventListener('click', act('/sprint/start'));
    root.querySelector('[data-break]')?.addEventListener('click', act('/sprint/break'));
    root.querySelector('[data-open]')?.addEventListener('click', async event => {
      try { location.hash = (await post('/sprint/open', {id: event.currentTarget.dataset.open})).href; } catch (error) { toast(error.message, 'error'); }
    });
  }
  // a button that posts, then repaints from what the server says
  const act = path => async () => { try { page = await post(path, {}); if (alive()) paint(); } catch (error) { toast(error.message, 'error'); } };
  paint();
}

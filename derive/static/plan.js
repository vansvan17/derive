/* The year plan: twelve months, one theme each. The numbers come from work already recorded elsewhere
   (exercise-book questions answered, chains derived); this page keeps no record of its own and owes nothing. */

export async function renderPlan(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const page = await api('/plan');
  if (ctx.root !== root) return;
  const bar = (done, total) => `<span class="muted small">${done} of ${total}</span>`;
  const month = m => `<details class="surface" ${m.current || (!page.started && m.n === 1) ? 'open' : ''}>
      <summary><strong>${m.n}. ${e(m.title)}</strong> <span class="muted small">· ${e(m.month)}${m.current ? ' · this month' : ''}</span></summary>
      <p class="muted">${e(m.why)}</p>
      ${m.chapters.length ? `<p class="eyebrow">Exercise book</p><ul class="plain-list">${m.chapters.map(c => `<li><a href="#/exbook">${e(c.title)}</a> · ${c.families} famil${c.families === 1 ? 'y' : 'ies'} · ${bar(c.done, c.total)} questions</li>`).join('')}</ul>` : ''}
      ${m.areas.length ? `<p class="eyebrow">The map</p><ul class="plain-list">${m.areas.map(a => `<li><a href="#/">${e(a.title)}</a> · ${bar(a.done, a.total)} chains derived</li>`).join('')}</ul>` : ''}
      ${m.pages.length ? `<p class="eyebrow">Also</p><ul class="plain-list">${m.pages.map(p => `<li><a href="#/${e(p.id)}">${e(p.label)}</a></li>`).join('')}</ul>` : ''}
    </details>`;
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">Twelve months</p><h1>Year plan</h1><p class="muted">${e(page.about)}</p></div></header>
    <section class="surface"><p class="eyebrow">Every week, all year</p><ul class="plain-list">${page.weekly.map(w => `<li>${e(w)}</li>`).join('')}</ul></section>
    ${page.months.map(month).join('')}`;
}

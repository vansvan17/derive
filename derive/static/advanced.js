/* The advanced section: one list of every hard topic, grouped. Each row says when you need it, where derive
   teaches it (a Toolbox page or a chain) and how far you are. Topics not written here yet point to further reading. */

export async function renderAdvanced(ctx) {
  const {api, escape: e, inline} = ctx;
  const root = ctx.root;
  const page = await api('/advanced');
  if (ctx.root !== root) return;
  const all = page.groups.flatMap(g => g.topics), here = all.filter(t => t.state !== 'missing');
  const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span class="sr-only">Done</span>';
  const badge = t => t.state === 'started' ? '<span class="badge badge-primary">started</span>' : t.state === 'locked' ? '<span class="badge">opens after an earlier chain</span>' : t.state === 'missing' ? '<span class="badge">not written here yet</span>' : '';
  const read = t => t.guide ? `<a class="muted small" href="${e(t.guide.url)}" target="_blank" rel="noopener noreferrer">Read more: USACO Guide, ${e(t.guide.title)}</a>` : '';
  const row = t => {
    const name = t.title ? inline(t.title) : inline(t.when);
    const main = t.href && t.state !== 'locked' ? `<a class="row-title" href="${e(t.href)}">${name}</a>` : `<span class="row-title">${name}</span>`;
    const when = t.title ? `<span class="row-when">Reach for it when you see: ${inline(t.when)}</span>` : '<span class="row-when">Its name appears once you have derived it.</span>';
    return `<li class="row"><span class="row-mark${t.state === 'done' ? ' is-done' : ''}">${t.state === 'done' ? tick : ''}</span><span class="row-main">${main} ${badge(t)}${when}
      <span class="muted small">${t.where ? e(t.where) : ''}${t.where && t.guide ? ' · ' : ''}</span>${read(t)}</span></li>`;
  };
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">The hard topics, in one place</p><h1>Advanced</h1>
    <p class="muted">Everything a strong contestant is expected to know, grouped by area. Each row opens the place where derive teaches it. ${here.filter(t => t.state === 'done').length} of ${here.length} done; ${all.length - here.length} more are not written here yet and point to further reading for now.</p></div></header>
    ${page.groups.map(g => `<section class="surface"><h2>${e(g.title)}</h2><p class="muted small">${e(g.about)}</p><ul class="rows tool-rows">${g.topics.map(row).join('')}</ul>
      <p class="muted small">Practice on CSES: ${g.cses.map(c => `${e(c.title)} (${c.count} tasks)`).join(', ')}${g.id === 'dp' ? ' · <a href="#/cses">worked through here, task by task</a>' : ''} · <a href="https://cses.fi/problemset/" target="_blank" rel="noopener noreferrer">open the CSES problem set</a></p></section>`).join('')}`;
}

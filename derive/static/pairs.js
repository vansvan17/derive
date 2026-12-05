/* Two cases side by side with the same move under different stories. Research on learning by comparison: comparing two
   cases beats studying each alone, and it works best when the learner looks for what is the same first and is given the
   shared principle after. So the shared move is folded away until she opens it. Nothing to write, nothing counted. */
export function pairBlock(pairs, {escape: e, markdown}) {
  if (!pairs || !pairs.length) return '';
  return pairs.map(({pair, own}) => `<section class="surface pair-block"><h2>Two cases, side by side</h2>
    <div class="pair-grid">${[pair.a, pair.b].map(c => `<div class="pair-case"><h3>${e(c.title)}</h3>${markdown(c.body)}</div>`).join('')}</div>
    <details class="pair-shared"><summary>What do the two have in common? Look first, then open.</summary>${markdown(pair.shared)}</details>
    ${own && own.length ? `<p class="muted small">The same idea in problems you have finished: ${own.map(p => `<a href="#/problem/${e(p.id)}">${e(p.title)}</a>`).join(', ')}</p>` : ''}</section>`).join('');
}

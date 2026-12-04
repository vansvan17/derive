/* What the record shows (never one blended percentage), and the settings. */
import {applyTheme} from './app.js';

export async function renderMastery(ctx) {
  const {api, escape: e} = ctx;
  const root = ctx.root;
  const m = await api('/mastery');
  if (ctx.root !== root) return;
  const name = (n, id) => n ? e(n) : '<span class="zero">not yet derived</span>';
  const num = n => n ? n : '<span class="zero">0</span>';
  const tick = on => on ? '<span class="badge badge-success">yes</span>' : '<span class="zero">–</span>';
  const when = iso => new Date(iso).toLocaleDateString([], {day: 'numeric', month: 'short'});
  const total = m.causes.reduce((a, c) => a + c.count, 0);
  root.innerHTML = `<header class="page-head"><div><p class="eyebrow">The record</p><h1>What you can do</h1><p class="muted">Four different kinds of evidence, kept apart. Reading or being shown something is not on this page at all.</p></div></header>
    <div class="start-grid">
      <section class="surface"><p class="eyebrow">Working level</p><h2>${m.band.band}</h2><p class="muted">${m.band.cold} of your last ${m.band.recent} problems at this level were solved cold. Seven of ten moves you up by 100.</p><div class="meter" role="img" aria-label="${m.band.cold} of 7 cold solves"><span style="width:${Math.min(100, Math.round(100 * m.band.cold / 7))}%"></span></div></section>
      <section class="surface"><dl class="evidence big"><div><dt>Chains derived</dt><dd>${m.counts.derived}<small> of ${m.counts.chains}</small></dd></div><div><dt>Problems accepted</dt><dd>${m.counts.solved}<small> of ${m.counts.problems}</small></dd></div><div><dt>Of those, cold</dt><dd>${m.counts.cold}</dd></div><div><dt>Ideas owed a return</dt><dd>${new Set(m.returns.map(r => r.idea)).size}</dd></div></dl></section>
    </div>
    <section class="surface"><h2>By idea</h2><p class="muted small"><strong>Derived</strong>: finished its chain. <strong>Applied</strong>: a real judge accepted a problem that needs it. <strong>Recognised</strong>: accepted with no help and no topic given. <strong>Combined</strong>: recognised in a problem needing two or more ideas.</p>
      <div class="table-scroll"><table class="table"><thead><tr><th>Idea</th><th>Derived</th><th>Applied</th><th>Recognised</th><th>Combined</th><th>Problems in set</th></tr></thead><tbody>
      ${m.areas.map(area => `<tr class="table-group"><th colspan="6">${e(area.title)}</th></tr>` + m.ideas.filter(i => i.area === area.id).map(i => `<tr><td>${name(i.name)}${i.has_chain ? '' : ' <span class="muted small">· chain not written</span>'}</td><td>${tick(i.derived)}</td><td>${num(i.applied)}</td><td>${num(i.recognised)}</td><td>${num(i.combined)}</td><td>${num(i.problems)}</td></tr>`).join('')).join('')}
      </tbody></table></div></section>
    <section class="surface"><h2>Connections</h2><p class="muted small">Knowing two ideas separately is not the same as seeing them together. Only pairs you have derived both ends of are listed.</p>
      ${m.pairs.length ? `<div class="table-scroll"><table class="table"><thead><tr><th>Pair</th><th>Applied together</th><th>Recognised together</th><th>Problems in set</th></tr></thead><tbody>${m.pairs.map(p => `<tr><td>${e(p.a_name)} + ${e(p.b_name)}</td><td>${p.applied}</td><td>${p.recognised}</td><td>${p.problems}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted">Nothing yet: no problem in the set joins two ideas you have derived.</p>'}</section>
    <div class="start-grid">
      <section class="surface"><h2>What got in the way</h2>${total ? `<ul class="bars">${m.causes.map(c => `<li><span>${e(c.label)}</span><span class="bar"><span style="width:${Math.round(100 * c.count / total)}%"></span></span><strong>${c.count}</strong></li>`).join('')}</ul>` : '<p class="muted">Recorded after each problem. Different causes need different practice, so they are counted separately.</p>'}</section>
      <section class="surface"><h2>Owed a return</h2>${m.returns.length ? `<ul class="plain-list">${m.returns.map(r => `<li>${name(r.name)} <span class="muted small">· ${e(r.reason)} · due ${when(r.due)}</span></li>`).join('')}</ul>` : '<p class="muted">Nothing. An idea lands here when you needed help with it, and leaves when you solve a different problem on it cold.</p>'}</section>
    </div>
    ${patterns(m.patterns, e)}`;
}

/* Where the mistakes are, cut several ways. Counts only: a sentence drawn from a handful of rows would say more than is known. */
function patterns(p, e) {
  const any = p.moves.length || p.lessons.length || p.by_area.length || p.chains.length || p.code.verdicts.length || p.breaks.broken || p.recognise.some(r => r.count) || p.puzzles.length;
  const stat = (label, value, note = '') => `<div><dt>${e(label)}</dt><dd>${value}${note ? `<small> ${e(note)}</small>` : ''}</dd></div>`;
  const chain = c => c.title ? `CSES: ${e(c.title)}` : c.name ? e(c.name) : `<span class="muted">a chain in ${e(c.area || 'the map')}, not yet derived</span>`;
  const tried = p.code.verdicts.reduce((a, v) => a + v.count, 0), rated = p.recognise.reduce((a, r) => a + r.count, 0);
  return `<section class="surface"><h2>Where it goes wrong</h2><p class="muted small">The same record cut by place, so that practice can go where the mistakes are. These are counts, not conclusions: a row with two or three entries says very little.</p>
    ${any ? '' : '<p class="muted">Nothing yet. This fills in as you answer chain steps, solve problems, write code, break solutions and rate yourself on Recognise.</p>'}
    ${p.by_area.length ? `<h3>Problems: what got in the way, by area</h3><div class="table-scroll"><table class="table"><thead><tr><th>Area</th><th>Misses</th><th>Causes</th></tr></thead><tbody>${p.by_area.map(a => `<tr><td>${e(a.area)}</td><td>${a.total}</td><td>${a.causes.map(c => `${e(c.label)} <strong>× ${c.count}</strong>`).join('<br>')}</td></tr>`).join('')}</tbody></table></div>` : ''}
    ${p.moves.length ? `<h3>Problems: the move that cracks it</h3><p class="muted small">Named by you after each problem. A move with a high "missed" count is the habit to drill: start the next few problems by making that move on purpose.</p><div class="table-scroll"><table class="table"><thead><tr><th>Move</th><th>You made it</th><th>You missed it</th></tr></thead><tbody>${[...p.moves].sort((a, b) => b.missed - a.missed).map(m => `<tr><td>${e(m.label)}</td><td>${m.made}</td><td>${m.missed ? `<strong>${m.missed}</strong>` : 0}</td></tr>`).join('')}</tbody></table></div>` : ''}
    ${p.lessons.length ? `<details><summary>Your one-sentence lessons (${p.lessons.length})</summary><ul class="plain-list lessons">${p.lessons.map(l => `<li>${e(l.lesson)} <span class="muted small">· <a href="#/problem/${e(l.id)}">${e(l.title)}</a>${l.move ? ' · ' + e(l.move) + (l.made === 0 ? ' (missed)' : '') : ''}</span></li>`).join('')}</ul></details>` : ''}
    ${p.chains.length ? `<h3>Chains that cost the most</h3><div class="table-scroll"><table class="table"><thead><tr><th>Chain</th><th>Wrong answers</th><th>Smaller questions opened</th><th>Tutor asked mid-step</th></tr></thead><tbody>${p.chains.map(c => `<tr><td><a href="#/chain/${e(c.id)}">${chain(c)}</a></td><td>${c.wrong}</td><td>${c.nudges}</td><td>${c.tutor}</td></tr>`).join('')}</tbody></table></div>` : ''}
    <dl class="evidence patterns-grid">
      ${tried ? p.code.verdicts.map(v => stat('Code: ' + ({AC: 'accepted', WA: 'wrong answer', TLE: 'too slow', RE: 'crashed', MLE: 'too much memory', CE: 'did not compile'}[v.verdict] || v.verdict), v.count, 'of ' + tried + ' judged')).join('') + stat('Code: accepted on the first try', p.code.first_try, 'of ' + p.code.accepted + ' tasks') + stat('Code: accepted without a hint', p.code.no_hint, 'of ' + p.code.accepted + ' tasks') + (p.code.standard.accepted ? stat('Standard moves: right on the first submission', p.code.standard.first_try, 'of ' + p.code.standard.accepted + ' written, ' + p.code.standard.of + ' in all') : '') : ''}
      ${p.breaks.broken ? stat('Break it: broken', p.breaks.broken, 'of ' + p.breaks.of) + stat('Break it: on the first input', p.breaks.first_try, 'of ' + p.breaks.broken) + stat('Break it: after a smaller question', p.breaks.with_questions, 'of ' + p.breaks.broken) : ''}
      ${rated ? p.recognise.map(r => stat('Recognise: ' + r.label.toLowerCase(), r.count, 'of ' + rated)).join('') : ''}
      ${p.puzzles.map(s => stat('Puzzles, ' + s.set + ': right first time', s.clean, 'of ' + s.done + (s.shown ? ', ' + s.shown + ' shown' : ''))).join('')}
    </dl></section>`;
}

const MOD = /Mac|iPhone|iPad/.test(navigator.platform) ? '⌘' : 'Ctrl+';
export async function renderSettings(ctx) {
  const {post, escape: e, toast} = ctx;
  const root = ctx.root, s = ctx.boot.settings;
  root.innerHTML = `<div class="reading"><header class="page-head"><div><p class="eyebrow">This computer only</p><h1>Settings</h1></div></header>
    <form data-settings novalidate>
    <section class="surface"><h2>Your handles</h2><p class="muted small">Used only to read your public submission lists, so that a solve is the judge's word. No password is involved; nothing else is sent anywhere.</p>
      <div class="form-grid"><label class="field">Codeforces handle<input type="text" name="cf_handle" maxlength="40" autocomplete="off" spellcheck="false" value="${e(s.cf_handle)}"></label>
      <label class="field">AtCoder handle<input type="text" name="atcoder_handle" maxlength="40" autocomplete="off" spellcheck="false" value="${e(s.atcoder_handle)}"></label></div></section>
    <section class="surface"><h2>Proof grading</h2><p class="muted small">Written proofs cannot be checked by this app. When this is on, the app runs the Claude Code command installed on this Mac, once per proof, with all tools off, and asks only for pass or fail and one question back. It uses whichever Claude account Claude Code is signed into here.</p>
      <label class="choice"><input type="radio" name="grader" value="off" ${s.grader === 'off' ? 'checked' : ''}><span><strong>Off.</strong> Proofs are saved as "waiting for a grade"; you can grade each by hand by pasting a prompt into Claude.</span></label>
      <label class="choice"><input type="radio" name="grader" value="claude" ${s.grader === 'claude' ? 'checked' : ''} ${ctx.boot.grader_available ? '' : 'disabled'}><span><strong>On.</strong> Graded in about 10 to 30 seconds; the next step opens only on a pass.${ctx.boot.grader_available ? '' : ' (The claude command was not found on this computer.)'}</span></label></section>
    <section class="surface"><h2>Tutor</h2><p class="muted small">Every step and every problem has an "Ask a tutor" button. It builds a prompt for exactly where you are. While something is unfinished the tutor is told to lead with questions and never give the answer or the name of the result; once you have finished, it teaches the whole thing.</p>
      <label class="choice"><input type="radio" name="tutor" value="off" ${s.tutor === 'off' ? 'checked' : ''}><span><strong>Copy for ChatGPT.</strong> The prompt goes on your clipboard and you paste it into ChatGPT.</span></label>
      <label class="choice"><input type="radio" name="tutor" value="codex" ${s.tutor === 'codex' ? 'checked' : ''} ${ctx.boot.tutor_available ? '' : 'disabled'}><span><strong>Ask Codex here.</strong> The app runs the Codex command on this Mac (read-only, in an empty folder) and shows its reply. It uses whichever ChatGPT account Codex is signed into, and its usage limit.${ctx.boot.tutor_available ? '' : ' (The codex command was not found on this computer.)'}</span></label></section>
    <section class="surface"><h2>Editor</h2><div class="form-grid"><label class="field">Language<select name="language"><option value="cpp" ${s.language === 'cpp' ? 'selected' : ''}>C++20</option><option value="python" ${s.language === 'python' ? 'selected' : ''}>Python</option></select></label>
      <label class="field">Tasks open in<select name="task_language"><option value="fits" ${s.task_language !== 'setting' ? 'selected' : ''}>Python where it fits the time limit, else C++</option><option value="setting" ${s.task_language === 'setting' ? 'selected' : ''}>Always the language above</option></select></label>
      <label class="field">Font size<select name="font_size">${[12, 13, 14, 15, 16, 18, 20].map(n => `<option ${s.font_size === n ? 'selected' : ''}>${n}</option>`).join('')}</select></label>
      <label class="field">Theme<select name="theme">${['light', 'dark', 'system'].map(t => `<option value="${t}" ${s.theme === t ? 'selected' : ''}>${t[0].toUpperCase() + t.slice(1)}</option>`).join('')}</select></label></div></section>
    <div class="step-actions"><button class="btn btn-primary" type="submit">Save</button></div></form>
    <section class="surface"><h2>Layout</h2><p class="muted small">These are changed where they are used, not here, and are remembered in this browser.</p>
      <dl class="shortcuts"><dt>« at the top of the sidebar</dt><dd>Folds the sidebar away to a thin strip; » brings it back.</dd>
      <dt>Left · Right · Below</dt><dd>Where the editor sits next to the text (above the editor).</dd>
      <dt>The bar between text and code</dt><dd>Drag it to give the code more or less width. Double-click to reset.</dd>
      <dt>The grip under the editor</dt><dd>Pull it down to make the editor taller (the page then scrolls). Double-click to reset.</dd></dl></section>
    <section class="surface"><h2>Shortcuts</h2><dl class="shortcuts">${[['Z', 'Undo, in the editor'], ['Shift+Z', 'Redo'], ['Enter', 'Run on your own input'], ['Shift+Enter', 'Judge (Code tasks) or stress test (Solve)'], ['S', 'Save the code now (it also saves by itself)'], ['/', 'Comment or uncomment the selected lines'], ['F', 'Find in the code'], ['D', 'Select the next occurrence of the selected word'], ['\\', 'Hide or show the sidebar']].map(([k, what]) => `<dt>${MOD}${k}</dt><dd>${what}</dd>`).join('')}<dt>Tab / Shift+Tab</dt><dd>Indent or unindent the selected lines</dd></dl></section></div>`;
  root.querySelector('[data-settings]').addEventListener('submit', async event => {
    event.preventDefault();
    const f = new FormData(event.target);
    try {
      const saved = await post('/settings', {cf_handle: f.get('cf_handle').trim(), atcoder_handle: f.get('atcoder_handle').trim(), grader: f.get('grader') || 'off', tutor: f.get('tutor') || 'off', task_language: f.get('task_language') || 'fits', language: f.get('language'), font_size: Number(f.get('font_size')), theme: f.get('theme')});
      applyTheme(saved.settings.theme);
      await ctx.sync();
      toast('Saved.', 'success');
    } catch (error) { toast(error.message, 'error'); }
  });
}

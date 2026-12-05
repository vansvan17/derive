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
    const pstate = t => t.state === 'solved' ? ' <span class="badge badge-success">solved</span>' : t.state === 'open' ? ' <span class="badge badge-primary">open</span>' : t.state === 'gave up' ? ' <span class="badge">given up</span>' : '';
    // One idea of the day: its card, then the Codeforces problems that rest on it, easiest first.
    const idea = t => `<section class="today-idea is-${e(t.level || 'medium')}${t.done ? ' is-done' : ''}">
      <p class="atlas-label"><span class="atlas-num">${t.done ? '✓' : ({easy: 1, medium: 2, subtle: 3})[t.level] || ''}</span>${e(t.label)} · ${t.mode === 'derive' ? 'derive it' : 'read and type it'}${t.owed && !t.done ? ` <span class="badge badge-warning">owed since ${e(t.owed)}</span>` : ''}</p>
      <h2>${t.mode === 'derive' && !t.derived && !t.read ? `<a href="#/chain/${e(t.idea)}">An idea in ${e(t.area || 'this area')}, to derive</a>` : `<a href="${e(t.href)}">${e(t.title)}</a>`}</h2>
      <p class="muted small">${e(t.progress)}${t.done ? ' · done' : ''}</p>
      <ol class="today-steps">
        ${t.mode === 'derive' && t.climb
          ? `<li><strong>Derive it.</strong> ${t.derived ? 'Derived.' : `<a class="btn btn-primary btn-sm" href="#/chain/${e(t.climb.id)}">${t.climb.done ? 'Go on deriving' : 'Start deriving'}</a>`} <span class="muted small">Do the first ${t.climb.warm} questions: they are the warm-up and they are the work for today (${Math.min(t.climb.warm_done, t.climb.warm)} of ${t.climb.warm} done, about 30 to 40 minutes). The last ${t.climb.hard} are hard extras: leave them unless you have time to spare.</span></li>
             <li><strong>Read its card</strong> as the summary${t.read ? ': read.' : `, afterwards: <a href="${e(t.href)}">the card</a>.`} <span class="muted small">${t.derived || t.read ? '' : 'Short on time? Reading the card first also counts, but deriving sticks better for this one.'}</span></li>`
          : `<li><strong>Read.</strong> ${t.read ? 'Card read.' : `<a class="btn btn-primary btn-sm" href="${e(t.href)}">Read the card</a>`} <span class="muted small">This one is a technique: see it, then type it.</span></li>
             ${t.climb ? `<li><strong>Warm up, from easy to hard.</strong> <a href="#/chain/${e(t.climb.id)}">Its first ${t.climb.warm} questions</a> are the warm-up. <span class="muted small">${Math.min(t.climb.warm_done, t.climb.warm)} of ${t.climb.warm} done. The last ${t.climb.hard} are hard extras: optional.</span></li>` : ''}`}
        ${t.tasks.length ? `<li><strong>Write it.</strong> A task judged here: ${t.tasks.map(q => `<a href="${e(q.href)}">${e(q.title)}</a>${q.solved ? ' <span class="badge badge-success">accepted</span>' : ''}`).join(', ')}</li>` : ''}
        ${t.warmups.length ? `<li><strong>Easier Codeforces problems.</strong> ${t.warmups.map(w => `<a href="${e(w.url)}" target="_blank" rel="noopener noreferrer">${e(w.title)}</a> (${e(w.rating)})`).join(', ')}</li>` : ''}
        ${t.problems.length ? `<li><strong>Codeforces problems, easiest first.</strong> One accepted finishes the idea; do more if you have time.
          <ul class="plain-list">${t.problems.map(q => `<li>${t.read || t.derived ? (q.state === 'new' ? `<button class="link-btn" type="button" data-open-problem="${e(q.id)}" data-idea="${e(t.idea)}">${e(q.title)}</button>` : `<a href="#/problem/${e(q.id)}">${e(q.title)}</a>`) : e(q.title)} <span class="muted small">· rated ${e(q.rating)}</span>${pstate(q)}</li>`).join('')}</ul>${t.read || t.derived ? '' : `<p class="muted small">They open once you have ${t.mode === 'derive' ? 'derived the idea or read its card' : 'read the card'}.</p>`}</li>`
          : `<li class="muted">No Codeforces problem is tied to this idea yet${t.tasks.length ? ': an accepted task finishes it' : ': reading the card finishes it'}.</li>`}</ol>
      </section>`;
    const row = t => t.kind === 'idea' ? '' : `<li class="row"><span class="row-mark${t.done ? ' is-done' : ''}">${t.done ? tick : ''}</span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a>
      ${t.owed && !t.done ? `<span class="badge badge-warning">owed since ${e(t.owed)}</span>` : ''}<span class="row-when">${e(t.label)}${t.progress ? ' · ' + e(t.progress) : ''}</span></span></li>`;
    const up = u => `<li class="row"><span class="row-mark${u.done ? ' is-done' : ''}">${u.done ? tick : ''}</span><span class="row-main">${u.url ? `<a class="row-title" href="${e(u.url)}" target="_blank" rel="noopener noreferrer">${e(u.title)}</a>` : `<span class="row-title">${e(u.title)}</span>`}
      <span class="row-when">from ${e(u.added)}${u.done ? ' · solved ' + e(u.done) : ''} · <button class="btn btn-ghost btn-sm" type="button" data-up-done="${u.id}" data-on="${u.done ? '' : '1'}">${u.done ? 'Not solved after all' : 'I solved it'}</button> <button class="btn btn-ghost btn-sm" type="button" data-up-remove="${u.id}">Remove</button></span></span></li>`;
    const open = page.upsolve.filter(u => !u.done), closed = page.upsolve.filter(u => u.done);
    const day = d => `<li><span class="muted small">${e(d.date)}</span> ${d.contest ? '<span class="badge badge-success">contest</span>' : d.done >= d.total ? '<span class="badge badge-success">all done</span>' : `<span class="badge">${d.done} of ${d.total}</span>`}</li>`;
    // One clear next action: the first thing on the day that is not done, said in a sentence with one button.
    const next = (() => {
      if (page.mode === 'implement' && page.grunt.length) return {text: `${page.grunt[0].title}: ${page.grunt[0].why}.`, href: page.grunt[0].href, label: 'Open it'};
      if (page.mode === 'learn' && page.learn.length) return {text: `${page.learn[0].title}: ${page.learn[0].why.join(', ')}.`, href: page.learn[0].href, label: 'Open it'};
      const ideaLeft = page.items.find(t => t.kind === 'idea' && !t.done);
      if (ideaLeft) {
        const name = ideaLeft.mode === 'derive' && !ideaLeft.derived && !ideaLeft.read ? 'today\'s ' + ideaLeft.label.toLowerCase() : ideaLeft.title;
        const c = ideaLeft.climb;
        if (ideaLeft.mode === 'derive' && c && !ideaLeft.derived && !ideaLeft.read && c.warm_done < c.warm)
          return {text: c.warm_done ? `Carry on with ${name}: question ${c.warm_done + 1} of its ${c.warm} warm-up questions.` : `Start ${name}: the first of its ${c.warm} warm-up questions.`, href: '#/chain/' + c.id, label: c.warm_done ? 'Carry on' : 'Start'};
        if (!ideaLeft.read && !ideaLeft.derived) return {text: `Read the card for ${name}.`, href: ideaLeft.href, label: 'Read it'};
        const open = ideaLeft.problems.find(q => q.state === 'open');
        if (open) return {text: `Carry on with ${open.title} (rated ${open.rating}), the Codeforces problem for ${ideaLeft.title}.`, href: '#/problem/' + open.id, label: 'Carry on'};
        if (ideaLeft.problems.length) return {text: `Pick one Codeforces problem for ${ideaLeft.title}: the easiest is ${ideaLeft.problems[0].title} (rated ${ideaLeft.problems[0].rating}).`, scroll: true, label: 'Show me'};
        const task = ideaLeft.tasks.find(q => !q.solved);
        if (task) return {text: `Write the task ${task.title} for ${ideaLeft.title}.`, href: task.href, label: 'Open it'};
      }
      const code = page.daily_code.tasks.find(t => !t.done);
      if (code) return {text: `Write ${code.title} again from memory.`, href: code.href, label: 'Open it'};
      return null;
    })();
    root.innerHTML = `<header class="page-head"><div><p class="eyebrow">${e(page.date)}${countdown ? ' · ' + e(countdown) : ''}</p><h1>Today</h1>
      <p class="muted">Three ideas a day: an easy one, one from the band behind the fifth and sixth problem of a regional, and one that is hard to spot. In the last week one cold problem joins them. Sunday is a full mock.</p></div>
      <div>${page.plan.length ? '<button class="btn btn-primary" type="button" data-sit-today>Start a sitting on this</button>' : ''}</div></header>
      <section class="surface today-mode"><p><strong>What kind of day is it?</strong></p><p class="step-actions">
        <button class="btn ${page.mode === 'learn' ? 'btn-primary' : 'btn-secondary'} btn-sm" type="button" data-mode="learn">A learning day</button>
        <button class="btn ${page.mode === 'implement' ? 'btn-primary' : 'btn-secondary'} btn-sm" type="button" data-mode="implement">An implementing day</button>
        ${page.mode ? '<button class="btn btn-ghost btn-sm" type="button" data-mode="">Neither</button>' : ''}</p>
        ${page.mode === 'learn' ? `<p class="muted small">The topics with the most to learn from, most first. The list below still counts as today's work.</p><ol class="rows tool-rows">${page.learn.map(t => `<li class="row"><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">${e(t.why.join(' · '))}${t.progress ? ' · ' + e(t.progress) : ''}</span></span></li>`).join('')}</ol>` : ''}
        ${page.mode === 'implement' ? `<p class="muted small">Grunt work: writing code you already understand. The list below still counts as today's work.</p><ol class="rows tool-rows">${page.grunt.map(t => `<li class="row"><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">${e(t.why)}</span></span></li>`).join('')}</ol>` : ''}</section>
      ${next && !page.contest ? `<section class="surface today-next"><p class="eyebrow">Next</p><p>${e(next.text)}</p><p>${next.href ? `<a class="btn btn-primary" href="${e(next.href)}">${e(next.label)}</a>` : `<button class="btn btn-primary" type="button" data-next-scroll>${e(next.label)}</button>`}</p></section>` : ''}
      <section class="surface ${left ? 'notice' : ''}"><p><strong>${page.done} of ${page.total} done.</strong> ${e(page.say)}</p>
        <p class="muted small">${page.streak ? `${page.streak} full day${page.streak === 1 ? '' : 's'} in a row.` : 'No full day yet. Today can be the first.'}</p></section>
      ${page.mock_day && !page.contest ? `<section class="surface notice"><p><strong>Sunday is mock day.</strong> Sit a full five-hour set with your team, no help: a set under Predictions here, or a past regional (last year's is CodeChef contest ICPCAMRRP25, the year before is ICPCAMROS24). Then press "Today is a contest day" below and put what you missed on the upsolve list. The mock replaces the ideas for today.</p></section>` : ''}
      ${page.contest ? '<p class="muted small">Optional today:</p>' : ''}${page.items.filter(t => t.kind === 'idea').map(idea).join('')}
      <section class="surface">${page.items.some(t => t.kind !== 'idea') ? `<ul class="rows tool-rows">${page.items.map(row).join('')}</ul>` : ''}
        <p class="step-actions"><button class="btn btn-secondary btn-sm" type="button" data-contest="${page.contest ? '' : '1'}">${page.contest ? 'Not a contest day after all' : 'Today is a contest day'}</button>
        ${page.contest_yesterday ? '' : '<button class="btn btn-ghost btn-sm" type="button" data-contest-yesterday>Yesterday was a contest day</button>'}
        <span class="muted small">On a contest day the contest is the work. The day counts as full and nothing from it is owed.</span></p></section>
      ${(page.struggles || []).length ? `<section class="surface"><h2>Where you struggled this week</h2><p class="muted small">Each one turned into a next step with more support. Not counted in the day.</p>
        <ul class="rows tool-rows">${page.struggles.map(t => `<li class="row"><span class="row-mark"></span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">${e(t.text)}</span></span></li>`).join('')}</ul></section>` : ''}
      ${page.daily_code.tasks.length ? `<section class="surface"><h2>Daily code</h2>
        <p class="muted small">Things you had accepted before, due to be written again. The editor starts empty and the reference stays away until yours is accepted; your old accepted version is kept. Each one you write comes back after a longer gap (1, 3, 7, 14, then 30 days). Not counted in the day.</p>
        <ul class="rows tool-rows">${page.daily_code.tasks.map(t => `<li class="row"><span class="row-mark${t.done ? ' is-done' : ''}">${t.done ? tick : ''}</span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">${t.done ? `Written again. Back in ${t.next} day${t.next === 1 ? '' : 's'}.` : 'Write it from memory, then Judge'}${(t.cf || []).filter(q => !q.done).length ? ` · then on Codeforces: ${t.cf.filter(q => !q.done).map(q => `<a href="${e(q.url)}" target="_blank" rel="noopener noreferrer">${e(q.title)}</a> (${e(q.rating)})`).join(', ')}` : ''}</span></span></li>`).join('')}</ul>
        ${page.daily_code.waiting ? `<p class="muted small">${page.daily_code.waiting} more ${page.daily_code.waiting === 1 ? 'is' : 'are'} waiting for the next days: three a day is the limit.</p>` : ''}</section>` : ''}
      ${page.convert ? `<section class="surface"><h2>Extra: the same in C++</h2>
        <p class="muted small">Everything today is done, so here is one extra. You got this accepted in Python on an earlier day. Write it again in C++ and get it judged. The editor opens in C++; your Python stays under the Python choice of the language menu, to read from. Not counted anywhere.</p>
        <ul class="rows tool-rows"><li class="row"><span class="row-mark${page.convert.done ? ' is-done' : ''}">${page.convert.done ? tick : ''}</span><span class="row-main"><a class="row-title" href="${e(page.convert.href)}">${e(page.convert.title)}</a><span class="row-when">${page.convert.done ? 'Accepted in C++.' : 'Convert it line by line, then Judge'}</span></span></li></ul></section>` : ''}
      ${page.comeback.cards || page.comeback.code.filter(t => !page.daily_code.tasks.some(d => d.id === t.id)).length ? `<section class="surface"><h2>Come back to</h2>
        <p class="muted small">Things you read in study mode, due to be done from memory. Not counted in the day.</p>
        <ul class="rows tool-rows">${page.comeback.cards ? `<li class="row"><span class="row-mark"></span><span class="row-main"><a class="row-title" href="#/atlas/review">Recall ${page.comeback.cards} idea card${page.comeback.cards === 1 ? '' : 's'}</a><span class="row-when">Idea atlas</span></span></li>` : ''}
        ${page.comeback.code.filter(t => !page.daily_code.tasks.some(d => d.id === t.id)).map(t => `<li class="row"><span class="row-mark"></span><span class="row-main"><a class="row-title" href="${e(t.href)}">${e(t.title)}</a><span class="row-when">Press Reset code, then write it again without looking</span></span></li>`).join('')}</ul></section>` : ''}
      <section class="surface"><h2>Upsolve</h2>
        <p class="muted small">Problems from a contest that you did not solve in time. Add them here straight after the contest and solve them within a few days, without the editorial if you can. This list is yours: it is not counted in the day, the streak or your level.</p>
        ${open.length ? `<ul class="rows tool-rows">${open.map(up).join('')}</ul>` : '<p class="muted">Nothing waiting.</p>'}
        <form data-up-add class="step-actions"><label class="muted small">Problem <input type="text" name="title" maxlength="120" placeholder="Contest and letter, or its name" required></label>
          <label class="muted small">Link (optional) <input type="url" name="url" maxlength="300" placeholder="https://"></label><button class="btn btn-secondary btn-sm">Add</button></form>
        ${closed.length ? `<details><summary class="muted small">${closed.length} solved</summary><ul class="rows tool-rows">${closed.slice().reverse().map(up).join('')}</ul></details>` : ''}</section>
      <section class="surface"><h2>The regional</h2><form data-date class="step-actions"><label class="muted small">Date of the regional <input type="date" name="date" value="${e(page.regional_date)}"></label><button class="btn btn-secondary btn-sm">Save</button></form>
        ${page.past.length ? `<h2 style="margin-top:1rem">Earlier days</h2><ul class="plain-list">${page.past.map(day).join('')}</ul>` : ''}</section>`;
    root.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', async () => {
      try { draw(await post('/training/mode', {mode: b.dataset.mode || null})); } catch (error) { toast(error.message, 'error'); }
    }));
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
    root.querySelector('[data-next-scroll]')?.addEventListener('click', () => root.querySelector('.today-idea:not(.is-done)')?.scrollIntoView({behavior: 'smooth', block: 'start'}));
    root.querySelectorAll('[data-open-problem]').forEach(b => b.addEventListener('click', async () => {
      try { const opened = await post('/problem/open', {id: b.dataset.openProblem, idea: b.dataset.idea}); ctx.navigate('#/problem/' + opened.id); } catch (error) { toast(error.message, 'error'); }
    }));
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

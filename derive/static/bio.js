/* Derive Bio: physiological telemetry aligned with the local learning record.
   Nothing here is ever sent to Claude or Codex tutor calls. */

function fmtDate(iso) {
  if (!iso) return '–';
  const d = new Date(iso);
  return d.toLocaleDateString([], {day: 'numeric', month: 'short'}) + ' · ' +
    d.toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
}

function fmtOffset(hours) {
  if (hours == null) return '';
  const h = Math.floor(hours), m = Math.round((hours - h) * 60);
  if (h === 0) return `${m}m after dose`;
  return m ? `${h}h ${m}m after dose` : `${h}h after dose`;
}

function fmtRate(num, den) {
  if (!den) return '<span class="zero">–</span>';
  return `${num}/${den} <span class="muted small">(${Math.round(100 * num / den)}%)</span>`;
}

function renderReplaySvg(detail, e) {
  const W = 680, H = 200, PL = 42, PR = 16, PT = 16, PB = 30;
  const plotW = W - PL - PR, plotH = H - PT - PB;
  const maxT = Math.max(detail.duration_min || 1, ...detail.hr.map(p => p.t_min), ...detail.markers.map(m => m.t_min), 5);
  const minT = Math.min(0, ...detail.hr.map(p => p.t_min), ...detail.markers.map(m => m.t_min));
  const spanT = Math.max(1, maxT - minT);
  const x = t => PL + ((t - minT) / spanT) * plotW;

  const bpms = detail.hr.map(p => p.bpm);
  const minHr = bpms.length ? Math.floor((Math.min(...bpms) - 6) / 5) * 5 : 50;
  const maxHr = bpms.length ? Math.ceil((Math.max(...bpms) + 6) / 5) * 5 : 120;
  const spanHr = Math.max(10, maxHr - minHr);
  const y = bpm => PT + plotH - ((bpm - minHr) / spanHr) * plotH;

  const yTicks = [minHr, Math.round((minHr + maxHr) / 2), maxHr];
  const grid = yTicks.map(v =>
    `<line x1="${PL}" y1="${y(v).toFixed(1)}" x2="${W - PR}" y2="${y(v).toFixed(1)}" class="bio-grid"/>` +
    `<text x="${PL - 6}" y="${(y(v) + 4).toFixed(1)}" text-anchor="end" class="bio-axis">${v}</text>`
  ).join('');

  const line = detail.hr.length >= 2
    ? `<polyline fill="none" class="bio-hr-line" points="${detail.hr.map(p => `${x(p.t_min).toFixed(1)},${y(p.bpm).toFixed(1)}`).join(' ')}"/>`
    : '';
  const dots = detail.hr.map(p =>
    `<circle cx="${x(p.t_min).toFixed(1)}" cy="${y(p.bpm).toFixed(1)}" r="2.6" class="bio-hr-dot"><title>${p.bpm} bpm at ${Math.round(p.t_min)}m</title></circle>`
  ).join('');

  const markers = detail.markers.map(m => {
    const cx = x(m.t_min).toFixed(1);
    const cls = m.category === 'help' ? 'bio-m-help' : m.ok === true ? (m.assisted ? 'bio-m-assist' : 'bio-m-ok') : m.ok === false ? 'bio-m-bad' : 'bio-m-info';
    return `<g class="bio-marker ${cls}"><line x1="${cx}" y1="${PT}" x2="${cx}" y2="${PT + plotH}"/><circle cx="${cx}" cy="${PT + plotH - 6}" r="4"><title>${e(m.label)} (${Math.round(m.t_min)}m)</title></circle></g>`;
  }).join('');

  const xLabels = [0, Math.round(detail.duration_min / 2), detail.duration_min].map(t =>
    `<text x="${x(t).toFixed(1)}" y="${H - 8}" text-anchor="middle" class="bio-axis">${t}m</text>`
  ).join('');

  return `<svg class="bio-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Heart rate and cognitive events over session">
    ${grid}${markers}${line}${dots}${xLabels}
  </svg>
  <div class="bio-legend">
    <span><i class="bio-swatch bio-m-ok"></i>Independent derivation / solve</span>
    <span><i class="bio-swatch bio-m-assist"></i>Solved with hint</span>
    <span><i class="bio-swatch bio-m-help"></i>Nudge / tutor</span>
    <span><i class="bio-swatch bio-m-bad"></i>Wrong attempt</span>
    <span><i class="bio-swatch bio-hr-swatch"></i>Heart rate (bpm)</span>
  </div>`;
}

export async function renderBio(ctx) {
  const {api, post, escape: e, toast} = ctx;
  const root = ctx.root;
  const data = await api('/bio');
  if (ctx.root !== root) return;

  const c = data.counts, sync = data.sync, comp = data.comparisons, st = data.screentime || {enabled: false, apps: [], today_min: 0, week_min: 0};
  const doseBadge = s => s.dose
    ? `<span class="badge">${e(s.dose.name)}${s.dose.dose ? ' ' + e(s.dose.dose) : ''} · ${fmtOffset(s.dose.hours_before)}</span>`
    : '<span class="zero">–</span>';

  root.innerHTML = `<header class="page-head">
      <div>
        <p class="eyebrow">Derive Bio · local telemetry</p>
        <h1>Physiological record</h1>
        <p class="muted">Apple Watch heart rate, HRV, sleep, and medication timing aligned with your local SQLite learning record. Never sent to Claude or Codex.</p>
      </div>
    </header>

    <section class="surface">
      <dl class="evidence big">
        <div><dt>Sessions detected</dt><dd>${c.sessions}</dd></div>
        <div><dt>Latest HR</dt><dd>${data.latest.hr ? `${data.latest.hr.value}<small> bpm</small>` : '<span class="zero">–</span>'}</dd></div>
        <div><dt>Latest HRV</dt><dd>${data.latest.hrv ? `${data.latest.hrv.value}<small> ms</small>` : '<span class="zero">–</span>'}</dd></div>
        <div><dt>Watch samples</dt><dd>${c.samples}<small> · ${c.sleep_segments} sleep</small></dd></div>
      </dl>
    </section>

    <div class="start-grid">
      <section class="surface">
        <h2>Log medication / caffeine</h2>
        <p class="muted small">Timestamped locally so Derive can compare independent derivation and hint dependency at different offsets after a dose.</p>
        <div class="bio-presets">
          <button type="button" class="btn btn-secondary btn-sm" data-preset="Inspiral|20 mg">+ Inspiral 20 mg now</button>
          <button type="button" class="btn btn-secondary btn-sm" data-preset="Caffeine|100 mg">+ Caffeine 100 mg now</button>
        </div>
        <form data-dose-form class="bio-dose-form" novalidate>
          <div class="form-grid">
            <label class="field">Name<input type="text" name="name" placeholder="e.g. Inspiral" maxlength="80" required></label>
            <label class="field">Dose<input type="text" name="dose" placeholder="e.g. 20 mg" maxlength="40"></label>
          </div>
          <div class="form-grid">
            <label class="field">Time (leave blank for now)<input type="datetime-local" name="at"></label>
            <label class="field">Note (optional)<input type="text" name="note" placeholder="e.g. before DP block" maxlength="240"></label>
          </div>
          <button type="submit" class="btn btn-primary btn-sm">Log dose</button>
        </form>
        ${data.doses.length ? `<ul class="plain-list bio-dose-list">${data.doses.slice(0, 8).map(d =>
          `<li><span><strong>${e(d.name)}</strong>${d.dose ? ' ' + e(d.dose) : ''} <span class="muted small">· ${fmtDate(d.at)}${d.note ? ' · ' + e(d.note) : ''}</span></span><button type="button" class="btn btn-ghost btn-sm" data-del-dose="${d.id}" aria-label="Delete dose">×</button></li>`
        ).join('')}</ul>` : '<p class="muted small" style="margin-top:1rem">No doses logged yet.</p>'}
      </section>

      <section class="surface">
        <h2>Apple Watch &amp; iPhone sync</h2>
        <p class="muted small">Open the Xcode companion in <code>companion/DeriveBio/</code> and point it at this Mac on your local Wi-Fi.</p>
        <dl class="bio-sync-meta">
          <div><dt>Start with LAN sync</dt><dd><code>./launch.sh --lan</code> ${sync.lan_enabled ? '<span class="badge badge-success">LAN on</span>' : '<span class="badge">localhost only</span>'}</dd></div>
          <div><dt>Companion URL</dt><dd><code>${e(sync.lan_url)}</code></dd></div>
          <div><dt>Sync token</dt><dd class="bio-token-row"><code data-bio-token>${e(sync.token)}</code> <button type="button" class="btn btn-secondary btn-sm" data-copy-token>Copy</button> <button type="button" class="btn btn-ghost btn-sm" data-rotate-token>Rotate</button></dd></div>
          <div><dt>Last watch sync</dt><dd>${sync.last_sync ? fmtDate(sync.last_sync) : '<span class="muted">Never synced yet</span>'}</dd></div>
        </dl>
      </section>

      <section class="surface">
        <h2>Phone access</h2>
        ${data.phone && data.phone.enabled
          ? `<p class="muted small">On a phone joined to the same Wi-Fi or hotspot as this Mac, open the address and type the passcode once.</p>
        <dl class="bio-sync-meta">
          <div><dt>Address</dt><dd><code>${e(data.phone.url)}</code></dd></div>
          <div><dt>Passcode</dt><dd><code>${e(data.phone.code)}</code></dd></div>
        </dl>`
          : '<p class="muted small">Off. Start the app with <code>./launch.sh --phone</code> to use it from a phone on the same Wi-Fi.</p>'}
      </section>
    </div>

    <section class="surface" id="bio-replay" hidden></section>

    <section class="surface">
      <div class="bio-replay-head">
        <div>
          <h2>Mac Screen Time</h2>
          <p class="muted small">Tracks which apps you study in on this Mac (even outside Derive) and aligns them with your Apple Watch HR &amp; HRV. Today: <strong>${st.today_min}m</strong> · Last 7 days: <strong>${st.week_min}m</strong>.</p>
        </div>
        <div class="bio-presets" style="margin-bottom:0">
          <button type="button" class="btn btn-secondary btn-sm" data-st-toggle="${st.enabled ? '0' : '1'}">${st.enabled ? 'Live tracking: ON' : 'Live tracking: OFF'}</button>
          <button type="button" class="btn btn-secondary btn-sm" data-st-import>Import Apple Screen Time</button>
        </div>
      </div>
      ${st.apps.length ? `<div class="table-scroll"><table class="table">
        <thead><tr><th>App</th><th>Time (7d)</th><th>Avg HR</th><th>Avg HRV</th></tr></thead>
        <tbody>${st.apps.map(a => `<tr>
          <td><strong>${e(a.app)}</strong>${a.bundle_id ? ` <span class="muted small">· ${e(a.bundle_id)}</span>` : ''}</td>
          <td>${a.minutes}m</td>
          <td>${a.hr_avg != null ? `${a.hr_avg} bpm` : '<span class="zero">–</span>'}</td>
          <td>${a.hrv_avg != null ? `${a.hrv_avg} ms` : '<span class="zero">–</span>'}</td>
        </tr>`).join('')}</tbody>
      </table></div>` : '<p class="muted small">No Mac app activity recorded yet. Leave Derive running in the background while you study (live tracking checks every 30s and ignores idle time) or click Import Apple Screen Time.</p>'}
    </section>

    <section class="surface">
      <h2>Sessions</h2>
      <p class="muted small">Contiguous study blocks from your Derive record (gaps over 30m split sessions), aligned with HealthKit heart rate, HRV, prior sleep, and medication timing. Click any row to replay the timeline.</p>
      ${data.sessions.length ? `<div class="table-scroll"><table class="table bio-sessions-table">
        <thead><tr><th>When</th><th>Focus</th><th>Duration</th><th>Derived indep.</th><th>Hints / wrong</th><th>Avg HR / HRV</th><th>Prior sleep</th><th>Medication</th></tr></thead>
        <tbody>${data.sessions.map((s, idx) => `<tr class="bio-session-row" data-session-idx="${idx}" tabindex="0">
          <td>${fmtDate(s.start_at)}</td>
          <td>${e(s.focus)}</td>
          <td>${s.duration_min}m</td>
          <td>${fmtRate(s.derived_independent, s.derived_ok)}</td>
          <td>${s.helps} <span class="muted small">hints</span> · ${s.wrong} <span class="muted small">wrong</span></td>
          <td>${s.hr_avg != null ? `<strong>${s.hr_avg}</strong> bpm` : '<span class="zero">–</span>'}${s.hrv_avg != null ? ` <span class="muted small">· ${s.hrv_avg} ms</span>` : ''}</td>
          <td>${s.prior_sleep_h != null ? `${s.prior_sleep_h}h` : '<span class="zero">–</span>'}</td>
          <td>${doseBadge(s)}</td>
        </tr>`).join('')}</tbody>
      </table></div>` : '<p class="muted">No study sessions recorded yet. Work through a chain, task, or problem—or sync a Watch session—and it will appear here.</p>'}
    </section>

    <div class="start-grid">
      <section class="surface">
        <h2>By time after dose</h2>
        <p class="muted small">Counts only. Compare independent derivations, hint dependency, and heart rate across medication windows.</p>
        ${comp.by_dose_window.length ? `<div class="table-scroll"><table class="table">
          <thead><tr><th>Window</th><th>Sessions</th><th>Independent</th><th>Hints</th><th>Avg HR</th></tr></thead>
          <tbody>${comp.by_dose_window.map(r => `<tr>
            <td>${e(r.bucket)}</td>
            <td>${r.sessions}</td>
            <td>${fmtRate(r.derived_independent, r.derived_ok)}</td>
            <td>${r.helps}</td>
            <td>${r.hr_avg != null ? `${r.hr_avg} bpm` : '<span class="zero">–</span>'}</td>
          </tr>`).join('')}</tbody>
        </table></div>` : '<p class="muted">Not enough sessions yet.</p>'}
      </section>

      <section class="surface">
        <h2>Derivation vs. implementation</h2>
        <p class="muted small">Nearest heart rate within 10 minutes of each event, separated by mathematical derivation versus writing judged code.</p>
        <div class="table-scroll"><table class="table">
          <thead><tr><th>Work type</th><th>Events</th><th>Clean / AC</th><th>Avg HR</th></tr></thead>
          <tbody>${comp.by_mode.map(r => `<tr>
            <td>${e(r.label)}</td>
            <td>${r.events}</td>
            <td>${fmtRate(r.mode === 'derivation' ? r.independent : r.ok, r.events)}</td>
            <td>${r.hr_avg != null ? `${r.hr_avg} bpm` : '<span class="zero">–</span>'}</td>
          </tr>`).join('')}</tbody>
        </table></div>
      </section>
    </div>

    <section class="surface">
      <h2>Prior sleep vs. session performance</h2>
      <p class="muted small">Total asleep duration in the 24 hours before each session starts.</p>
      ${comp.by_sleep.length ? `<div class="table-scroll"><table class="table">
        <thead><tr><th>Prior sleep</th><th>Sessions</th><th>Independent derivations</th><th>Cold solves</th><th>Hints</th></tr></thead>
        <tbody>${comp.by_sleep.map(r => `<tr>
          <td>${e(r.bucket)}</td>
          <td>${r.sessions}</td>
          <td>${fmtRate(r.derived_independent, r.derived_ok)}</td>
          <td>${r.cold_solves}</td>
          <td>${r.helps}</td>
        </tr>`).join('')}</tbody>
      </table></div>` : '<p class="muted">Sync sleep data from your Apple Watch to see sleep comparisons here.</p>'}
    </section>`;

  // Wire presets
  root.querySelectorAll('[data-preset]').forEach(btn => {
    btn.addEventListener('click', async () => {
      const [name, dose] = btn.dataset.preset.split('|');
      try {
        await post('/bio/dose', {name, dose});
        toast(`Logged ${name} ${dose}.`, 'success');
        await renderBio(ctx);
      } catch (err) { toast(err.message, 'error'); }
    });
  });

  // Wire custom dose form
  root.querySelector('[data-dose-form]').addEventListener('submit', async event => {
    event.preventDefault();
    const f = new FormData(event.target);
    const name = String(f.get('name') || '').trim();
    const dose = String(f.get('dose') || '').trim();
    const note = String(f.get('note') || '').trim();
    const atRaw = String(f.get('at') || '').trim();
    const body = {name, dose, note};
    if (atRaw) body.at = new Date(atRaw).toISOString();
    try {
      await post('/bio/dose', body);
      toast('Dose logged.', 'success');
      await renderBio(ctx);
    } catch (err) { toast(err.message, 'error'); }
  });

  // Wire dose delete
  root.querySelectorAll('[data-del-dose]').forEach(btn => {
    btn.addEventListener('click', async () => {
      try {
        await post('/bio/dose/delete', {id: Number(btn.dataset.delDose)});
        toast('Dose removed.');
        await renderBio(ctx);
      } catch (err) { toast(err.message, 'error'); }
    });
  });

  // Copy / rotate token
  root.querySelector('[data-copy-token]').addEventListener('click', async () => {
    const token = root.querySelector('[data-bio-token]').textContent;
    try { await navigator.clipboard.writeText(token); toast('Sync token copied.', 'success'); }
    catch { toast('Could not copy automatically — select the token text.', 'error'); }
  });
  root.querySelector('[data-rotate-token]').addEventListener('click', async () => {
    try {
      const r = await post('/bio/token/rotate', {});
      root.querySelector('[data-bio-token]').textContent = r.token;
      toast('Sync token rotated. Update it in the iPhone/Watch app.', 'info');
    } catch (err) { toast(err.message, 'error'); }
  });

  // Mac Screen Time toggle & import
  root.querySelector('[data-st-toggle]')?.addEventListener('click', async event => {
    const enabled = event.currentTarget.dataset.stToggle === '1';
    try {
      await post('/bio/screentime/toggle', {enabled});
      toast(enabled ? 'Live Mac activity tracking enabled.' : 'Live Mac activity tracking paused.');
      await renderBio(ctx);
    } catch (err) { toast(err.message, 'error'); }
  });
  root.querySelector('[data-st-import]')?.addEventListener('click', async event => {
    const btn = event.currentTarget;
    btn.disabled = true;
    try {
      const res = await post('/bio/screentime/import', {days: 14});
      toast(res.message || (res.ok ? 'Imported.' : 'Could not import.'), res.ok ? 'success' : 'info');
      if (res.ok) await renderBio(ctx);
    } catch (err) { toast(err.message, 'error'); }
    finally { btn.disabled = false; }
  });

  // Session replay click handler
  const replayBox = root.querySelector('#bio-replay');
  async function openSession(idx) {
    const s = data.sessions[idx];
    if (!s) return;
    root.querySelectorAll('.bio-session-row').forEach(r => r.classList.toggle('is-selected', Number(r.dataset.sessionIdx) === idx));
    replayBox.hidden = false;
    replayBox.innerHTML = '<div class="loading-block"><span class="spinner"></span>Loading session timeline…</div>';
    try {
      const detail = await api(`/bio/session?start=${encodeURIComponent(s.start_at)}&end=${encodeURIComponent(s.end_at)}`);
      if (ctx.root !== root) return;
      replayBox.innerHTML = `<div class="bio-replay-head">
          <div><p class="eyebrow">Session replay · ${fmtDate(s.start_at)}</p><h2>${e(s.focus)}</h2></div>
          <button type="button" class="btn btn-ghost btn-sm" data-close-replay>Close</button>
        </div>
        <dl class="evidence">
          <div><dt>Duration</dt><dd>${s.duration_min}m</dd></div>
          <div><dt>Derived independently</dt><dd>${s.derived_independent}<small> of ${s.derived_ok}</small></dd></div>
          <div><dt>Avg. HR</dt><dd>${s.hr_avg != null ? `${s.hr_avg}<small> bpm</small>` : '<span class="zero">–</span>'}</dd></div>
          <div><dt>Medication</dt><dd>${s.dose ? `${e(s.dose.name)}${s.dose.dose ? ' ' + e(s.dose.dose) : ''}<small> · ${fmtOffset(s.dose.hours_before)}</small>` : '<span class="zero">none</span>'}</dd></div>
        </dl>
        ${renderReplaySvg(detail, e)}
        ${detail.markers.length ? `<details style="margin-top:1rem"><summary>Events in this session (${detail.markers.length})</summary><ul class="plain-list">${detail.markers.map(m =>
          `<li><span class="muted small">${Math.round(m.t_min)}m</span> · ${e(m.label)}</li>`
        ).join('')}</ul></details>` : ''}`;
      replayBox.querySelector('[data-close-replay]').addEventListener('click', () => { replayBox.hidden = true; });
      replayBox.scrollIntoView({behavior: 'smooth', block: 'nearest'});
    } catch (err) {
      replayBox.innerHTML = `<p class="inline-error">${e(err.message)}</p>`;
    }
  }

  root.querySelectorAll('.bio-session-row').forEach(row => {
    row.addEventListener('click', () => openSession(Number(row.dataset.sessionIdx)));
    row.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); openSession(Number(row.dataset.sessionIdx)); } });
  });
}

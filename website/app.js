const $ = (selector) => document.querySelector(selector);
const escapeText = (value) =>
  String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
const date = (value) =>
  new Date(value + 'T00:00:00Z').toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    timeZone: 'UTC',
  });
const repo = 'https://github.com/' + encodeURI(data.repo);
const source = (path) =>
  repo + '/blob/' + data.sha + '/' + path.split('/').map(encodeURIComponent).join('/');
const link = (path, label) =>
  '<a target="_blank" rel="noopener" href="' + source(path) + '">' + escapeText(label) + ' ↗</a>';
const icons = {
  expand: 'M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5',
  shrink: 'M4 9h5V4m6 0v5h5M4 15h5v5m6 0v-5h5',
  questions: 'M8 4H4v4h4zM20 4h-4v4h4zM8 16H4v4h4zM20 16h-4v4h4zM8 6h8M6 8v8m12-8v8M8 18h8',
  layers: 'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  checked: 'M12 2l8 3v7q0 6-8 10-8-4-8-10V5zM8 12l3 3 5-6',
  book: 'M12 6q-4-3-10-2v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',
  clock: 'M3 12a9 9 0 1 0 9-9 9 9 0 0 0-8 5M3 3v5h5m4-1v6l3 2',
};
const icon = (name) =>
  '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="' +
  icons[name] +
  '"/></svg>';
$('#repo').href = repo;
$('#expert').href = source('FOCUS.md') + '#what-only-people-can-do';
$('#guide').href = source('docs/validation.md');
$('#revision').href = repo + '/commit/' + data.sha;
$('#revision').innerHTML = 'Updated ' + date(data.date) + ' <code>' + data.sha.slice(0, 7) + '</code>';
const questions = data.questions;
const ids = Object.keys(questions);
const children = (id) => ids.filter((key) => questions[key].parent === id);
const roots = children(null);
const branches = {};
function collect(id, root) {
  const branch = (branches[id] = { root, ids: [id] });
  for (const child of children(id)) branch.ids.push(...collect(child, root));
  branch.items = data.items.filter((item) => branch.ids.includes(item.question));
  branch.checked = branch.items.filter((i) => i.level >= 2).length;
  branch.tasks = data.tasks.filter((task) => task.questions.some((q) => branch.ids.includes(q)));
  return branch.ids;
}
roots.forEach((id) => collect(id, id));
const labels = {
  'q-access': 'Knowledge',
  'q-ground': 'Existence',
  'q-anomalies-mediums': 'Mediumship',
  'q-anomalies-revelation': 'Revelation',
  'q-anomalies-nde': 'Near-death experiences',
  'q-mind-physicalism': 'Mind and brain',
  'q-purpose-optimal-blackholes': 'Black holes',
};
function nameOf(id) {
  if (!id) return 'Project updates';
  const words = id
    .split('-')
    .slice(roots.includes(id) ? 1 : 2)
    .join(' ');
  return labels[id] || words.charAt(0).toUpperCase() + words.slice(1);
}
const palette = [
  '#82b9ff',
  '#c09aff',
  '#6cdcca',
  '#ff987c',
  '#f8c06e',
  '#8dd5ff',
  '#f3a2c4',
  '#a9c1ff',
  '#90dbac',
];
const layout = [
  'cosmos',
  'mind',
  'agency',
  'anomalies',
  'purpose',
  'practice',
  'death',
  'ground',
  'access',
]
  .map((slug) => 'q-' + slug)
  .filter((id) => roots.includes(id));
layout.push(...roots.filter((id) => !layout.includes(id)));
const color = (id) => palette[layout.indexOf(branches[id]?.root) % palette.length] || '#e7c491';
const stats = [
  ['questions', 'Questions', ids.length],
  ['layers', 'Claims & arguments', data.items.length],
  ['checked', '<button class="explain" aria-controls="method" aria-expanded="false">Checked (L2+) ⓘ</button>', data.items.filter((i) => i.level >= 2).length],
  ['book', 'Sources', data.sources],
  ['clock', 'Sessions', data.sessions.length],
];
$('#stats').innerHTML = stats
  .map(
    ([glyph, label, n], i) =>
      '<div><i style="color:' +
      palette[[4, 0, 2, 1, 3][i]] +
      '">' +
      icon(glyph) +
      '</i><div><b>' +
      n +
      '</b>' +
      label +
      '</div></div>',
  )
  .join('');

const method = $('#method');
function showMethod(open) {
  method.hidden = !open;
  document.querySelectorAll('.explain').forEach((button) => button.setAttribute('aria-expanded', open));
}
document.querySelectorAll('.explain').forEach((button) => {
  button.onclick = () => {
    showMethod(method.hidden);
    if (!method.hidden) method.scrollIntoView({ block: 'start' });
  };
});
const levelNames = [...$('.levels').querySelectorAll('dt')].map((dt) => dt.textContent);

// Contributors start from a fork, so their agent can push without access to this repository.
const agents = Object.keys(data.start);
let agent = agents[0];
const startCommand = (prompt) => data.start[agent] + ' "' + prompt + '"';
const commandBox = (text) =>
  '<code>' + escapeText(text) + '</code><button class="copy" data-copy="' + escapeText(text).replaceAll('"', '&quot;') + '">Copy</button>';
function showAgent(name) {
  agent = name;
  $('.tools').innerHTML = agents
    .map((a) => '<button data-agent="' + a + '" aria-pressed="' + (a === agent) + '">' + escapeText(a) + '</button>')
    .join('');
  $('#command').innerHTML = commandBox(
    'gh repo fork ' + data.repo + ' --clone && cd ' + data.repo.split('/')[1] + ' && ' + startCommand('Continue'),
  );
  $('#models').innerHTML =
    'a session on Claude Fable or GPT Astra, at the highest effort your plan offers. No other models for now. You need the ' +
    '<a href="https://cli.github.com" target="_blank" rel="noopener">GitHub CLI</a> and Python. ' +
    link('CONTRIBUTING.md', 'Setup guide');
}
showAgent(agent);
document.addEventListener('click', async (e) => {
  const pick = e.target.closest('[data-agent]');
  if (pick) {
    showAgent(pick.dataset.agent);
    $('.tools [aria-pressed="true"]').focus();
  }
  const copy = e.target.closest('[data-copy]');
  if (!copy) return;
  try {
    await navigator.clipboard.writeText(copy.dataset.copy);
    copy.textContent = 'Copied';
  } catch {
    getSelection().selectAllChildren(copy.previousElementSibling);
    copy.textContent = 'Selected';
  }
  setTimeout(() => (copy.textContent = 'Copy'), 1800);
});

function questionButton(id, focus = false) {
  const q = questions[id],
    b = branches[id],
    n = b.items.length;
  return (
    '<button class="question panel" data-q="' +
    id +
    '" style="--tone:' +
    color(id) +
    '">' +
    '<small>' +
    escapeText(nameOf(focus ? id : b.root)) +
    ' · ' +
    escapeText(q.status) +
    '</small>' +
    '<strong>' +
    escapeText(q.title) +
    '</strong>' +
    (focus ? standing(id) : '') +
    '<span>' +
    b.checked +
    ' of ' +
    n +
    ' claims checked · ' +
    b.tasks.length +
    ' open task' + (b.tasks.length === 1 ? '' : 's') + '</span>' +
    '</button>'
  );
}
function standing(id) {
  const { soFar, goal } = data.standing[id];
  const row = (label, text) => (text ? '<em><b>' + label + '</b>' + escapeText(text) + '</em>' : '');
  return row('So far', soFar) + row('Goal for now', goal && goal + '.');
}
$('#focus').innerHTML = data.focus
  .filter((id) => questions[id])
  .map((id) => questionButton(id, true))
  .join('');
function search() {
  const term = $('input').value.trim().toLowerCase();
  $('#results').innerHTML =
    layout
      .flatMap((id) => branches[id].ids)
      .filter((id) =>
        [id, nameOf(id), questions[id].title, nameOf(branches[id].root)]
          .join(' ')
          .toLowerCase()
          .includes(term),
      )
      .map((id) => questionButton(id))
      .join('') || '<p>No matching questions.</p>';
}
$('input').oninput = search;
search();

function sessionCard(session, short) {
  const id = session.question,
    label = nameOf(id);
  const summary =
    '<small>' +
    escapeText(label) +
    ' <time>' +
    date(session.date) +
    '</time></small><p>' +
    escapeText(session.found || 'No findings recorded in this session.') +
    '</p>';
  if (short)
    return (
      '<a class="entry" style="--tone:' +
      color(id) +
      '" href="#sessions/' +
      session.id +
      '">' +
      summary +
      '</a>'
    );
  return (
    '<article class="panel entry" id="s-' +
    session.id +
    '" style="--tone:' +
    color(id) +
    '">' +
    summary +
    (session.next ? '<p><b>Next step</b> ' + escapeText(session.next) + '</p>' : '') +
    (questions[id] ? '<button data-q="' + id + '">Explore question →</button>' : '') +
    link('log/' + session.id + '.md', 'Session log · ' + session.by) +
    '</article>'
  );
}
const findings = data.sessions.filter((s) => s.found && s.question);
$('#feed').innerHTML = (findings.length ? findings : data.sessions)
  .slice(0, 3)
  .map((s) => sessionCard(s, true))
  .join('');
$('#sessions').innerHTML = data.sessions.map((s) => sessionCard(s, false)).join('');
function route() {
  const [page, key] = location.hash.slice(1).split('/');
  const title = { overview: 'What can we know about the universe, mind and death?', questions: 'Questions', sessions: 'Sessions' };
  const view = Object.hasOwn(title, page) ? page : 'overview';
  $('h1').textContent = title[view];
  document.querySelectorAll('section').forEach((s) => (s.hidden = s.id !== view));
  document
    .querySelectorAll('nav a')
    .forEach((a) => a.setAttribute('aria-current', a.hash === '#' + view ? 'page' : 'false'));
  document.querySelectorAll('.selected').forEach((el) => el.classList.remove('selected'));
  if (page === 'join') return $('#join').scrollIntoView({ block: 'start' });
  const target = view === 'sessions' && document.getElementById('s-' + key);
  if (target) {
    target.classList.add('selected');
    target.scrollIntoView({ block: 'start' });
  } else window.scrollTo(0, 0);
}

const dialog = $('dialog');
let trail = [];
function inspect(id) {
  const q = questions[id],
    b = branches[id];
  $('#back').hidden = !trail.length;
  const group = (label, rows) =>
    rows.length ? '<h3>' + label + ' (' + rows.length + ')</h3>' + rows.join('') : '';
  $('#detail').innerHTML =
    '<small>' +
    escapeText(nameOf(b.root)) +
    ' · ' +
    escapeText(q.status) +
    '</small>' +
    '<h2 id="subject">' +
    escapeText(q.title) +
    '</h2>' +
    link(q.path, 'Question file') +
    '<h3>Work on this with ' + escapeText(agent) + '</h3><p>Run this in your copy of the project. ' +
    '<a href="#join">First time? Get a copy</a></p>' +
    '<div class="command">' + commandBox(startCommand('Continue on ' + id)) + '</div>' +
    '<p>' +
    b.checked +
    ' of ' +
    b.items.length +
    ' claims and arguments checked at L2 or higher, including subquestions.</p>' +
    '<details><summary>What do L0–L4 mean?</summary>' + $('.levels').outerHTML + '</details>' +
    (q.resolution
      ? '<details><summary>What would resolve this?</summary><p>' +
        escapeText(q.resolution) +
        '</p></details>'
      : '') +
    group(
      'Subquestions',
      children(id).map((child) => questionButton(child)),
    ) +
    group(
      'Pending tasks',
      b.tasks.map((t) => '<p>' + link(t.path, t.title) + ' · ' + escapeText(t.status) + '</p>'),
    ) +
    group(
      'Claims and arguments',
      b.items.map(
        (i) =>
          '<p><small>' + levelNames[i.level] + ' · ' + i.kind + '</small><br>' + link(i.path, i.title) + '</p>',
      ),
    );
  trail.push(id);
  if (!dialog.open) dialog.showModal();
  dialog.scrollTop = 0;
  $('#close').focus();
}
document.addEventListener('click', (e) => {
  const button = e.target.closest('[data-q]');
  if (button) inspect(button.dataset.q);
});
$('#back').onclick = () => {
  trail.pop();
  inspect(trail.pop());
};
$('#close').onclick = () => dialog.close();
dialog.onclose = () => {
  trail = [];
};
dialog.onclick = (e) => {
  if (e.target === dialog) dialog.close();
};

const map = $('#map');
function expand(active) {
  map.classList.toggle('large', active);
  $('#expand').innerHTML = icon(active ? 'shrink' : 'expand');
  $('#expand').setAttribute('aria-label', active ? 'Collapse map' : 'Expand map');
  document
    .querySelectorAll('header,.heading,.intro,#join,#method,#stats,#latest,.section,#focus,footer')
    .forEach((el) => (el.inert = active));
}
expand(false);
$('#expand').onclick = () => expand(!map.classList.contains('large'));
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !dialog.open) expand(false);
});
window.onhashchange = () => {
  expand(false);
  dialog.close();
  route();
};
route();

// Seeded star field and small, shaded worlds. Only redraw when the map resizes.
function randomStream(seed) {
  return () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
}
function planet(id, i) {
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = 240;
  const ctx = canvas.getContext('2d'),
    tone = color(id),
    random = randomStream(i + 50);
  ctx.translate(120, 120);
  ctx.rotate(((i % 3) - 1) * 0.36);
  const ring = id === 'q-cosmos' || id === 'q-purpose';
  function rings(start) {
    for (let r = 64; r < 107; r += 1.2) {
      ctx.beginPath();
      ctx.ellipse(0, 0, r, r * 0.23, 0, start, start + Math.PI);
      ctx.strokeStyle = tone;
      ctx.globalAlpha = 0.25 + 0.65 * random();
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }
  if (ring) rings(Math.PI);
  ctx.save();
  ctx.beginPath();
  ctx.arc(0, 0, 50, 0, 2 * Math.PI);
  ctx.clip();
  ctx.fillStyle = tone;
  ctx.fill();
  for (let j = 0; j < 2000; j++) {
    ctx.fillStyle = random() > 0.5 ? '#fff' : '#0a0d34';
    ctx.globalAlpha = random() * 0.14;
    const x = random() * 100 - 50,
      y = random() * 100 - 50;
    ctx.beginPath();
    ctx.ellipse(x, y, random() * (ring ? 55 : 12), random() * 2.5, 0, 0, 2 * Math.PI);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
  const light = ctx.createRadialGradient(-26, -32, 0, -20, -24, 79);
  for (const [offset, shade] of [
    [0, '#ffffffba'],
    [0.28, '#ffffff14'],
    [0.51, '#0b10301a'],
    [0.82, '#040619e0'],
    [0.94, '#020419ef'],
    [1, tone + '66'],
  ])
    light.addColorStop(offset, shade);
  ctx.fillStyle = light;
  ctx.fillRect(-50, -50, 100, 100);
  ctx.restore();
  if (ring) rings(0);
  return canvas;
}
if (layout.length > 12) $('#space').style.setProperty('--grid', '1');
const buttons = layout.map((id, i) => {
  const button = document.createElement('button');
  button.dataset.q = id;
  button.style.setProperty('--tone', color(id));
  button.append(planet(id, i));
  const label = document.createElement('strong');
  const count = branches[id].items.length;
  label.textContent = nameOf(id);
  button.append(label);
  const sub = document.createElement('span');
  sub.textContent = count + ' item' + (count === 1 ? '' : 's');
  button.append(sub);
  $('#nodes').append(button);
  return button;
});
function draw() {
  const w = $('#space').clientWidth,
    h = $('#space').clientHeight;
  if (!w || !h) return;
  const canvas = $('#space > canvas'),
    ctx = canvas.getContext('2d'),
    rand = randomStream(195);
  const ratio = Math.min(window.devicePixelRatio, 2);
  canvas.width = w * ratio;
  canvas.height = h * ratio;
  ctx.scale(ratio, ratio);
  function glow(x, y, r, shade) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, shade);
    g.addColorStop(1, 'transparent');
    ctx.fillStyle = g;
    ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 450; i++) {
    const x = rand() * w,
      y = h * (0.87 - (0.74 * x) / w) + h * (rand() + rand() - 1) * 0.32;
    glow(x, y, rand() * 85 + 8, rand() > 0.48 ? '#3722600c' : '#12447a0d');
  }
  for (let i = 0; i < (w * h) / 170; i++) {
    const x = rand() * w,
      y = rand() * h,
      r = rand() ** 5;
    ctx.globalAlpha = 0.2 + rand() * 0.65;
    ctx.fillStyle = i % 4 ? '#b7ceff' : '#fff2dc';
    ctx.beginPath();
    ctx.arc(x, y, 0.3 + r * 0.85, 0, Math.PI * 2);
    ctx.fill();
    if (r > 0.94) {
      glow(x, y, 6, '#88aaff66');
      ctx.fillRect(x - 0.35, y - 3, 0.7, 6);
      ctx.fillRect(x - 3, y - 0.35, 6, 0.7);
    }
  }
  ctx.globalAlpha = 1;
  const cx = w * 0.5,
    cy = h * 0.47,
    compact = w < 510 || buttons.length > 12;
  if (compact) {
    const step = (h - 85) / 3;
    if (buttons.length === 9 && step >= 118) {
      ctx.strokeStyle = '#aacaff4a';
      for (let row = 0; row < 3; row++) {
        const y = 55 + step * (row + 0.5) - 25;
        ctx.beginPath();
        ctx.moveTo(w / 6, y);
        ctx.lineTo((w * 5) / 6, y);
        ctx.stroke();
      }
    }
    return;
  }
  for (let j = 1; j <= 5; j++) {
    ctx.beginPath();
    ctx.ellipse(cx, cy, w * 0.092 * j, h * 0.082 * j, -0.09, 0, 2 * Math.PI);
    ctx.setLineDash(j % 2 ? [2, 6] : []);
    ctx.strokeStyle = '#a7c0ff2b';
    ctx.stroke();
  }
  ctx.setLineDash([]);
  buttons.forEach((button, i) => {
    const angle = (2 * Math.PI * (i - 2.25)) / buttons.length;
    const x = cx + w * 0.39 * Math.cos(angle),
      y = cy + h * 0.34 * Math.sin(angle);
    const radius =
      Math.min(w / 36, h / 24, 28) * [1.26, 1, 0.9, 1.04, 1.15, 0.75, 0.91, 0.86, 0.94][i % 9];
    button.style.left = x + 'px';
    button.style.top = y + 'px';
    button.style.setProperty('--radius', radius + 'px');
    const shade = color(layout[i]);
    const line = ctx.createLinearGradient(cx, cy, x, y);
    line.addColorStop(0, '#ffeaba99');
    line.addColorStop(1, shade + 'aa');
    ctx.strokeStyle = line;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.quadraticCurveTo((x + cx) / 2 - (y - cy) * 0.12, (y + cy) / 2 + (x - cx) * 0.12, x, y);
    ctx.stroke();
    glow(x, y, radius * 2.8, shade + '51');
  });
  const r = Math.min(w, h) * 0.056;
  glow(cx, cy, r * 3.8, '#ff822366');
  glow(cx, cy, r * 1.9, '#ff9c39ff');
  for (let i = 0; i < 380; i++) {
    const a = rand() * Math.PI * 2,
      d = r * (1 + rand() ** 4 * 1.18);
    ctx.strokeStyle = '#ffd58135';
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx + Math.sin(a) * d, cy + Math.cos(a) * d);
    ctx.stroke();
  }
  ctx.fillStyle = '#fff5cd';
  ctx.beginPath();
  ctx.arc(cx, cy, r * 0.87, 0, Math.PI * 2);
  ctx.fill();
}
const resize = new ResizeObserver(draw);
resize.observe($('#space'));

// Refresh an idle, hosted overview only. Local downloads stay on their original revision.
if (location.protocol === 'https:' || location.protocol === 'http:') {
  const idle = () =>
    !document.hidden && !$('#overview').hidden && method.hidden && !dialog.open && !map.classList.contains('large');
  async function checkRevision() {
    if (!idle()) return;
    try {
      const response = await fetch('revision.txt', { cache: 'no-store' });
      if (!response.ok) return;
      const sha = (await response.text()).trim();
      if (!/^[a-f0-9]{40}$/.test(sha) || sha === data.sha || !idle()) return;
      const url = new URL(location.href);
      if (url.searchParams.get('rev') === sha) return;
      url.searchParams.set('rev', sha);
      location.replace(url);
    } catch {
      // Keep the last good snapshot during network interruptions.
    }
  }
  setInterval(checkRevision, 120000);
  document.addEventListener('visibilitychange', checkRevision);
}

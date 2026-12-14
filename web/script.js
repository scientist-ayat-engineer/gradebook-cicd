/* GradeBook website: talks to the FastAPI backend (/api/grade, /api/class). */
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const R = document.documentElement;
const CIRC = 2 * Math.PI * 68;

/* ---------- theme ---------- */
function themeIcon() { $('#theme').textContent = R.dataset.theme === 'dark' ? '☾' : '☀'; }
$('#theme').onclick = () => { R.dataset.theme = R.dataset.theme === 'dark' ? 'light' : 'dark'; themeIcon(); };
themeIcon();

/* ---------- tabs ---------- */
function show(tab) {
  $$('.tab').forEach((b) => b.classList.toggle('on', b.dataset.tab === tab));
  $('#tab-calc').hidden = tab !== 'calc';
  $('#tab-class').hidden = tab !== 'class';
}
$$('.tab').forEach((b) => { b.onclick = () => show(b.dataset.tab); });

/* ---------- API helper ---------- */
async function api(url, body) {
  let res;
  try {
    res = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  } catch (e) {
    throw new Error("Can't reach the server. Is it running?");
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(typeof data.detail === 'string' ? data.detail : 'Please check your input: marks must be between 0 and 100.');
  }
  return data;
}

function countUp(el, to, decimals = 2) {
  const start = performance.now(), dur = 900;
  const tick = (t) => {
    const p = Math.min(1, (t - start) / dur);
    el.textContent = (to * (1 - Math.pow(1 - p, 3))).toFixed(decimals).replace(/\.?0+$/, '') || '0';
    if (p < 1) requestAnimationFrame(tick); else el.textContent = String(to);
  };
  requestAnimationFrame(tick);
}

function barRow(label, value) {
  const d = document.createElement('div');
  d.className = 'bar';
  const s = document.createElement('span'); s.textContent = label; s.title = label;
  const i = document.createElement('i'); const e = document.createElement('em'); i.appendChild(e);
  const b = document.createElement('b'); b.textContent = value;
  d.append(s, i, b);
  requestAnimationFrame(() => requestAnimationFrame(() => { e.style.width = Math.min(100, value) + '%'; }));
  return d;
}

/* ========== Calculator ========== */
function addSubject(name = '', mark = '') {
  const row = document.createElement('div');
  row.className = 'srow';
  row.innerHTML = '<input class="sub" placeholder="Subject (optional)" maxlength="30" aria-label="Subject name">' +
    '<input class="mark" type="number" min="0" max="100" step="0.01" inputmode="decimal" placeholder="Marks" aria-label="Marks">' +
    '<button class="x" type="button" aria-label="Remove subject">✕</button>';
  row.querySelector('.sub').value = name;
  row.querySelector('.mark').value = mark;
  row.querySelector('.x').onclick = () => { if ($$('#subjects .srow').length > 1) row.remove(); };
  row.querySelector('.mark').addEventListener('keydown', (e) => { if (e.key === 'Enter') calculate(); });
  $('#subjects').appendChild(row);
  return row;
}

async function calculate() {
  const err = $('#err1'); err.textContent = '';
  const rows = $$('#subjects .srow').map((r, i) => ({
    name: r.querySelector('.sub').value.trim() || 'Subject ' + (i + 1),
    mark: r.querySelector('.mark').value.trim(),
  })).filter((r) => r.mark !== '');
  if (!rows.length) { err.textContent = 'Enter at least one mark.'; return; }
  if (rows.some((r) => !isFinite(+r.mark) || +r.mark < 0 || +r.mark > 100)) {
    err.textContent = 'Marks must be numbers between 0 and 100.'; return;
  }
  const btn = $('#calc'); btn.disabled = true;
  try {
    const data = await api('/api/grade', { name: $('#sname').value.trim() || 'Student', scores: rows.map((r) => +r.mark) });
    renderResult(data, rows);
    saveHistory(data);
  } catch (e) {
    err.textContent = e.message;
  } finally {
    btn.disabled = false;
  }
}

function renderResult(d, rows) {
  $('#empty').hidden = true;
  const res = $('#result'); res.hidden = false;
  res.dataset.grade = d.grade;
  $('#grade').textContent = d.grade;
  $('#rname').textContent = d.name;
  const st = $('#status'); st.textContent = d.passed ? 'PASS' : 'FAIL'; st.className = 'chip ' + (d.passed ? 'pass' : 'fail');
  const marks = rows.map((r) => +r.mark);
  $('#mCount').textContent = d.subjects;
  $('#mHigh').textContent = Math.max(...marks);
  $('#mLow').textContent = Math.min(...marks);
  const arc = $('#arc');
  arc.style.strokeDashoffset = CIRC;
  requestAnimationFrame(() => requestAnimationFrame(() => { arc.style.strokeDashoffset = CIRC * (1 - d.average / 100); }));
  countUp($('#avg'), d.average);
  const bars = $('#bars'); bars.innerHTML = '';
  rows.forEach((r) => bars.appendChild(barRow(r.name, +r.mark)));
}

$('#addSubject').onclick = () => addSubject();
$('#calc').onclick = calculate;
$('#sample').onclick = () => {
  $('#sname').value = 'Ayesha';
  $('#subjects').innerHTML = '';
  [['Math', 88], ['English', 92], ['Physics', 79], ['Chemistry', 85], ['Urdu', 94]].forEach(([n, m]) => addSubject(n, m));
  calculate();
};

/* ---------- history (browser only) ---------- */
function loadHistory() { try { return JSON.parse(localStorage.getItem('gradebook_history') || '[]'); } catch (e) { return []; } }
function saveHistory(d) {
  const h = loadHistory();
  h.unshift({ name: d.name, average: d.average, grade: d.grade, passed: d.passed, at: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) });
  try { localStorage.setItem('gradebook_history', JSON.stringify(h.slice(0, 6))); } catch (e) { /* storage unavailable */ }
  renderHistory();
}
function renderHistory() {
  const box = $('#history'); box.innerHTML = '';
  const h = loadHistory();
  if (!h.length) { const p = document.createElement('p'); p.className = 'none'; p.textContent = 'No results yet. Calculate a grade and it will show up here.'; box.appendChild(p); return; }
  h.forEach((x) => {
    const r = document.createElement('div'); r.className = 'hrow'; r.dataset.grade = x.grade;
    const n = document.createElement('span'); n.className = 'hn'; n.textContent = x.name;
    const a = document.createElement('span'); a.textContent = x.average + '%';
    const g = document.createElement('span'); g.className = 'gchip'; g.textContent = x.grade;
    const t = document.createElement('small'); t.textContent = x.at;
    r.append(n, a, g, t); box.appendChild(r);
  });
}
$('#clearHist').onclick = () => { try { localStorage.removeItem('gradebook_history'); } catch (e) { /* ignore */ } renderHistory(); };

/* ========== Class report ========== */
function addStudent(name = '', marks = '') {
  const row = document.createElement('div');
  row.className = 'crow';
  row.innerHTML = '<input class="cname" placeholder="Student name" maxlength="60" aria-label="Student name">' +
    '<input class="cmarks" placeholder="Marks, e.g. 85, 92, 78" aria-label="Marks separated by commas">' +
    '<button class="x" type="button" aria-label="Remove student">✕</button>';
  row.querySelector('.cname').value = name;
  row.querySelector('.cmarks').value = marks;
  row.querySelector('.x').onclick = () => { if ($$('#students .crow').length > 1) row.remove(); };
  row.querySelector('.cmarks').addEventListener('keydown', (e) => { if (e.key === 'Enter') generateReport(); });
  $('#students').appendChild(row);
}

async function generateReport() {
  const err = $('#err2'); err.textContent = '';
  const students = [];
  for (const r of $$('#students .crow')) {
    const name = r.querySelector('.cname').value.trim();
    const raw = r.querySelector('.cmarks').value.trim();
    if (!name && !raw) continue;
    if (!name) { err.textContent = 'Every row needs a student name.'; return; }
    const scores = raw.split(/[,;\s]+/).filter(Boolean).map(Number);
    if (!scores.length || scores.some((n) => !isFinite(n) || n < 0 || n > 100)) {
      err.textContent = 'Marks for "' + name + '" must be numbers between 0 and 100, separated by commas.'; return;
    }
    students.push({ name, scores });
  }
  if (!students.length) { err.textContent = 'Add at least one student.'; return; }
  const btn = $('#report'); btn.disabled = true;
  try {
    renderClass(await api('/api/class', { students }));
  } catch (e) {
    err.textContent = e.message;
  } finally {
    btn.disabled = false;
  }
}

function renderClass(d) {
  $('#cempty').hidden = true; $('#cresult').hidden = false; $('#tableCard').hidden = false;
  $('#cAvg').textContent = d.class_average + '%';
  $('#cTop').textContent = d.top_student;
  $('#cPass').textContent = d.passed_count + ' / ' + d.total;
  const bars = $('#cbars'); bars.innerHTML = '';
  d.students.forEach((s) => bars.appendChild(barRow(s.name, s.average)));
  const body = $('#ctable'); body.innerHTML = '';
  d.students.forEach((s) => {
    const tr = document.createElement('tr'); tr.dataset.grade = s.grade;
    const c1 = document.createElement('td'); c1.textContent = s.name;
    const c2 = document.createElement('td'); c2.textContent = s.average + '%';
    const c3 = document.createElement('td'); const g = document.createElement('span'); g.className = 'gchip'; g.textContent = s.grade; c3.appendChild(g);
    const c4 = document.createElement('td'); const ch = document.createElement('span'); ch.className = 'chip ' + (s.passed ? 'pass' : 'fail'); ch.textContent = s.passed ? 'PASS' : 'FAIL'; c4.appendChild(ch);
    tr.append(c1, c2, c3, c4); body.appendChild(tr);
  });
}

$('#addStudent').onclick = () => addStudent();
$('#report').onclick = generateReport;
$('#classSample').onclick = () => {
  $('#students').innerHTML = '';
  [['Ayesha', '90, 95, 100'], ['Bilal', '40, 45, 50'], ['Hira', '78, 82, 69'], ['Omar', '55, 62, 58'], ['Sara', '88, 91, 86']].forEach(([n, m]) => addStudent(n, m));
  generateReport();
};

/* ---------- start ---------- */
addSubject(); addSubject(); addSubject();
addStudent(); addStudent(); addStudent();
renderHistory();

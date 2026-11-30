// The browser gallery `/uit-preview web` serves: every scene at a 16:10 window size, with an
// optional mock of the chat column's glass so you can judge what stays visible. The stage
// fills the window and stays put; the theme list scrolls on its own.

export interface PreviewTheme {
  id: string
  title: string
  blurb: string
  group: string
  anchors: Record<string, string>
  roles: Record<string, string>
  tint: string
  opacity: number
}

export function previewPage(input: { current: string; themes: PreviewTheme[] }): string {
  const data = JSON.stringify(input).replace(/</g, '\\u003c')

  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UIT Themes</title>
<style>
:root { --bg:#05070d; --panel:#0c111c; --panel-2:#111827; --line:#1d2536; --line-2:#2b3650; --text:#e8ecf4; --muted:#8a94a8; --accent:#4c86f0; }
* { box-sizing:border-box; }
html, body { height:100%; }
body { margin:0; background:var(--bg); color:var(--text); font:14px/1.45 ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
  display:grid; grid-template-rows:auto minmax(0,1fr); overflow:hidden; }
header { display:flex; align-items:baseline; gap:12px; padding:14px 20px 10px; border-bottom:1px solid var(--line); }
h1 { font-size:16px; margin:0; letter-spacing:.02em; }
header p { margin:0; color:var(--muted); font-size:13px; flex:1; }
kbd { font:11px ui-monospace, Menlo, monospace; border:1px solid var(--line-2); border-bottom-width:2px; border-radius:4px; padding:0 4px; color:var(--muted); }
main { display:grid; grid-template-columns:minmax(0,1fr) 320px; min-height:0; }

/* The stage column: never scrolls; the stage is the largest 16:10 box that fits. */
.view { display:flex; flex-direction:column; min-height:0; min-width:0; padding:16px 20px; gap:12px; }
.fit { flex:1; min-height:0; container-type:size; display:grid; place-items:center; }
.stage { position:relative; width:min(100cqw, 160cqh); aspect-ratio:16/10; border-radius:10px; overflow:hidden; border:1px solid var(--line); background:#000; }
.stage img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; image-rendering:pixelated; }
.glass { position:absolute; top:0; bottom:0; left:20.5%; width:59.5%; backdrop-filter:blur(14px); -webkit-backdrop-filter:blur(14px);
  display:flex; flex-direction:column; justify-content:flex-end; gap:10px; padding:18px; transition:opacity .2s; }
.glass.hidden { opacity:0; pointer-events:none; }
.msg { max-width:80%; padding:9px 12px; border-radius:10px; font-size:13px; }
.msg.user { align-self:flex-end; }
.msg code { font:12px ui-monospace, SFMono-Regular, Menlo, monospace; }
.prompt { border-radius:10px; padding:10px 12px; font-size:13px; display:flex; justify-content:space-between; }
.bar { display:flex; align-items:center; gap:10px; flex-wrap:wrap; }
.bar .text { flex:1 1 280px; min-width:0; }
.bar h2 { font-size:16px; margin:0; display:flex; align-items:center; gap:8px; }
.bar .blurb { color:var(--muted); margin:2px 0 0; }
.sw { display:flex; gap:4px; }
.sw i { width:12px; height:12px; border-radius:3px; display:block; border:1px solid #ffffff22; }
button { font:inherit; color:var(--text); background:var(--panel); border:1px solid var(--line); border-radius:7px; padding:6px 10px; cursor:pointer; }
button:hover { border-color:var(--line-2); }
button:focus-visible, input:focus-visible { outline:2px solid var(--accent); outline-offset:1px; }
.cmd { font:13px ui-monospace, Menlo, monospace; }
.cmd.copied { border-color:var(--accent); color:var(--accent); }
.nav { display:flex; gap:6px; }

/* The list column: its own scroller, with the search and group names pinned. */
aside { display:flex; flex-direction:column; min-height:0; border-left:1px solid var(--line); background:#070a12; }
.search { padding:12px; border-bottom:1px solid var(--line); }
.search input { width:100%; font:inherit; color:var(--text); background:var(--panel); border:1px solid var(--line); border-radius:7px; padding:7px 10px; }
.search input::placeholder { color:var(--muted); }
.list { position:relative; flex:1; min-height:0; overflow-y:auto; overscroll-behavior:contain; padding:0 10px 12px; scrollbar-width:thin; scrollbar-color:var(--line-2) transparent; }
.group { position:sticky; top:0; z-index:1; background:#070a12; color:var(--muted); font-size:11px; letter-spacing:.08em; text-transform:uppercase;
  padding:12px 4px 6px; display:flex; justify-content:space-between; }
.item { width:100%; display:grid; grid-template-columns:80px 1fr; gap:10px; align-items:center; text-align:left; padding:6px; margin-bottom:6px; background:transparent; border-color:transparent; }
.item:hover { background:var(--panel); border-color:var(--line); }
.item.on { background:var(--panel-2); border-color:var(--accent); }
.item img { width:80px; height:50px; object-fit:cover; border-radius:4px; image-rendering:pixelated; background:#000; }
.item b { display:block; font-size:13px; font-weight:600; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.item small { color:var(--muted); font:12px ui-monospace, Menlo, monospace; }
.item .sw { margin-top:4px; gap:3px; }
.item .sw i { width:10px; height:10px; }
.now { font-size:11px; font-weight:500; color:var(--accent); border:1px solid currentColor; border-radius:999px; padding:0 6px; }
.empty { color:var(--muted); padding:16px 4px; display:none; }
.caption { display:none; }

/* Narrow windows: one column, and the page scrolls as a whole. */
@media (max-width:900px) {
  body { display:block; overflow:auto; height:auto; }
  main { grid-template-columns:1fr; }
  .fit { container-type:normal; display:block; }
  .stage { width:100%; }
  aside { border-left:0; border-top:1px solid var(--line); }
  .list { overflow:visible; }
  .group { position:static; }
}

/* ?kiosk: the stage alone, full window, with a caption. ?play=N advances every N seconds; ?glass=0 starts without the chat glass. */
body.kiosk header, body.kiosk aside, body.kiosk .bar { display:none; }
body.kiosk main { display:block; height:100vh; }
body.kiosk .view { padding:0; height:100%; }
body.kiosk .fit { container-type:normal; display:block; height:100%; }
body.kiosk .stage { width:100%; height:100%; aspect-ratio:auto; border:0; border-radius:0; }
body.kiosk .caption { display:flex; position:absolute; left:20px; bottom:18px; gap:10px; align-items:baseline;
  background:#0009; padding:8px 12px; border-radius:8px; backdrop-filter:blur(6px); }
.caption b { font-size:16px; }
.caption code { font:13px ui-monospace, Menlo, monospace; opacity:.8; }
</style>
</head>
<body>
<header>
  <h1>UIT Themes</h1>
  <p>Every scene at a 16:10 window. <kbd>&larr;</kbd> <kbd>&rarr;</kbd> switch, <kbd>/</kbd> search, <kbd>G</kbd> chat glass. Click the command to copy it.</p>
</header>
<main>
  <section class="view">
    <div class="fit"><div class="stage" id="stage"></div></div>
    <div class="bar">
      <div class="text">
        <h2><span id="title"></span><span class="sw" id="swatches"></span></h2>
        <p class="blurb" id="blurb"></p>
      </div>
      <div class="nav">
        <button id="prev" type="button" aria-label="Previous theme">&larr;</button>
        <button id="next" type="button" aria-label="Next theme">&rarr;</button>
      </div>
      <button class="cmd" id="cmd" type="button" title="Copy the command"></button>
      <button id="glassBtn" type="button"></button>
    </div>
  </section>
  <aside>
    <div class="search"><input id="q" type="search" placeholder="Search themes" autocomplete="off" spellcheck="false"></div>
    <div class="list" id="list"></div>
  </aside>
</main>
<script>
const DATA = ${data};
const themes = DATA.themes;
let at = Math.max(0, themes.findIndex(t => t.id === DATA.current));
let glassOn = true;
let shown = themes.map((_, i) => i);
const $ = id => document.getElementById(id);
const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const hexA = (hex, a) => hex + Math.round(a * 255).toString(16).padStart(2, '0');
const swatches = t => ['surface-0', 'surface-3', 'text-primary'].map(k => '<i style="background:' + t.anchors[k] + '"></i>').join('') +
  ['accent', 'success', 'warning', 'danger', 'pro'].map(k => '<i style="background:' + t.roles[k] + '"></i>').join('');

function show(scroll) {
  const t = themes[at], a = t.anchors, r = t.roles;
  $('stage').innerHTML = '<img src="' + t.id + '.svg" alt="">' +
    '<div class="glass' + (glassOn ? '' : ' hidden') + '" style="background:' + hexA(t.tint, t.opacity) + ';color:' + a['text-primary'] + '">' +
      '<div class="msg user" style="background:' + a['surface-3'] + '">Switch to the ' + esc(t.title) + ' theme</div>' +
      '<div class="msg" style="color:' + a['text-secondary'] + '">Done. Run <code style="color:' + r.accent + '">/uit ' + t.id + '</code> any time. ' +
        '<span style="color:' + r.success + '">+12</span> <span style="color:' + r.danger + '">-3</span> <span style="color:' + r.warning + '">warn</span></div>' +
      '<div class="prompt" style="background:' + a['surface-1'] + ';color:' + a['text-muted'] + ';border:1px solid ' + a['surface-3'] + '"><span>Reply...</span><span style="color:' + r.accent + '">Send</span></div>' +
    '</div>' +
    '<div class="caption"><b>' + esc(t.title) + '</b><code>/uit ' + t.id + '</code></div>';
  $('title').textContent = t.title;
  $('swatches').innerHTML = swatches(t);
  $('blurb').textContent = t.blurb;
  $('cmd').textContent = '/uit ' + t.id;
  $('cmd').classList.remove('copied');
  $('glassBtn').textContent = (glassOn ? 'Hide' : 'Show') + ' chat glass';
  document.querySelectorAll('.item').forEach(el => el.classList.toggle('on', +el.dataset.i === at));
  if (scroll) reveal();
  history.replaceState(null, '', location.search + '#' + t.id);
}

// Scrolls the list itself (never the page) so the selected item shows below the pinned group name.
function reveal() {
  const el = document.querySelector('.item.on'), list = $('list');
  if (!el || list.scrollHeight <= list.clientHeight) return;
  const top = el.offsetTop - 36, bottom = el.offsetTop + el.offsetHeight + 8;
  if (top < list.scrollTop) list.scrollTop = top;
  else if (bottom > list.scrollTop + list.clientHeight) list.scrollTop = bottom - list.clientHeight;
}

function renderList() {
  const words = $('q').value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
  shown = themes.map((t, i) => i).filter(i => {
    const hay = (themes[i].title + ' ' + themes[i].id + ' ' + themes[i].blurb + ' ' + themes[i].group).toLowerCase();
    return words.every(w => hay.includes(w));
  });
  let html = '', group = '';
  for (const i of shown) {
    const t = themes[i];
    if (t.group !== group) {
      group = t.group;
      const count = shown.filter(j => themes[j].group === group).length;
      html += '<div class="group"><span>' + esc(group) + '</span><span>' + count + '</span></div>';
    }
    html += '<button class="item' + (i === at ? ' on' : '') + '" type="button" data-i="' + i + '">' +
      '<img src="' + t.id + '.svg" alt="" loading="lazy" decoding="async">' +
      '<span><b>' + esc(t.title) + (t.id === DATA.current ? ' <span class="now">current</span>' : '') + '</b>' +
      '<small>/uit ' + t.id + '</small><span class="sw">' + swatches(t) + '</span></span></button>';
  }
  $('list').innerHTML = html + '<div class="empty" style="display:' + (shown.length ? 'none' : 'block') + '">No theme matches.</div>';
}

function step(by) {
  const pool = shown.length ? shown : themes.map((_, i) => i);
  const pos = pool.indexOf(at);
  at = pool[pos < 0 ? 0 : (pos + by + pool.length) % pool.length];
  show(true);
}

$('list').addEventListener('click', e => { const b = e.target.closest('.item'); if (b) { at = +b.dataset.i; show(false); } });
$('prev').addEventListener('click', () => step(-1));
$('next').addEventListener('click', () => step(1));
$('glassBtn').addEventListener('click', () => { glassOn = !glassOn; show(false); });
$('cmd').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText($('cmd').textContent); $('cmd').textContent = 'Copied'; $('cmd').classList.add('copied'); setTimeout(() => show(false), 1200); } catch {}
});
$('q').addEventListener('input', () => { renderList(); if (shown.length && !shown.includes(at)) { at = shown[0]; show(true); } });
$('q').addEventListener('keydown', e => {
  if (e.key === 'Escape') { $('q').value = ''; renderList(); show(true); $('q').blur(); }
  else if (e.key === 'ArrowDown' || e.key === 'Enter') { e.preventDefault(); step(e.key === 'Enter' ? 0 : 1); }
  else if (e.key === 'ArrowUp') { e.preventDefault(); step(-1); }
});
addEventListener('keydown', e => {
  if (e.target === $('q') || e.metaKey || e.ctrlKey || e.altKey) return;
  if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); step(1); }
  else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); step(-1); }
  else if (e.key === '/') { e.preventDefault(); $('q').focus(); }
  else if (e.key.toLowerCase() === 'g') { glassOn = !glassOn; show(false); }
});

const fromHash = themes.findIndex(t => '#' + t.id === location.hash);
if (fromHash >= 0) at = fromHash;
const query = new URLSearchParams(location.search);
if (query.has('kiosk')) document.body.classList.add('kiosk');
if (query.get('glass') === '0') glassOn = false;
const play = Number(query.get('play')) || 0;
if (play > 0) setInterval(() => step(1), play * 1000);
renderList();
show(true);
</script>
</body>
</html>
`
}

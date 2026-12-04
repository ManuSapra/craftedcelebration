// Carousels: arrows + dots synced with swipe
document.querySelectorAll('.car').forEach(function (car) {
  var track = car.querySelector('.track'), dots = car.querySelectorAll('.cdots i'), cards = track.children;
  function idx() { var best = 0, d = 1e9, c = track.scrollLeft + track.clientWidth / 2;
    for (var i = 0; i < cards.length; i++) { var m = cards[i].offsetLeft + cards[i].offsetWidth / 2, x = Math.abs(m - c); if (x < d) { d = x; best = i; } } return best; }
  function go(i) { i = Math.max(0, Math.min(cards.length - 1, i));
    track.scrollTo({ left: cards[i].offsetLeft - (track.clientWidth - cards[i].offsetWidth) / 2, behavior: 'smooth' }); }
  car.querySelector('.arr.l').onclick = function () { go(idx() - 1); };
  car.querySelector('.arr.r').onclick = function () { go(idx() + 1); };
  dots.forEach(function (d, i) { d.onclick = function () { go(i); }; });
  var t; track.addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(function () {
    var k = idx(); dots.forEach(function (d, i) { d.classList.toggle('on', i === k); }); }, 60); }, { passive: true });
});

// Videos: play when in view (muted), pause when out; only one plays at a time
var vids = [].slice.call(document.querySelectorAll('video'));
vids.forEach(function (v) { v.addEventListener('play', function () { vids.forEach(function (o) { if (o !== v) o.pause(); }); }); });
if ('IntersectionObserver' in window) {
  var io = new IntersectionObserver(function (es) { es.forEach(function (en) {
    if (en.isIntersecting && en.intersectionRatio > .6) { var p = en.target.play(); if (p && p.catch) p.catch(function () {}); } else en.target.pause(); }); }, { threshold: [0, .6] });
  vids.forEach(function (v) { io.observe(v); });
}

// Tabs: one page per campaign
var links = document.querySelectorAll('nav.tabs a'), pages = document.querySelectorAll('main>section');
function route() {
  var h = location.hash.slice(1) || 'home', el = document.getElementById(h), pg = el ? (el.tagName === 'SECTION' && el.parentNode.tagName === 'MAIN' ? el : el.closest('main>section')) : null;
  if (!pg) pg = pages[0];
  pages.forEach(function (p) { p.classList.toggle('show', p === pg); });
  links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + pg.id); });
  vids.forEach(function (v) { if (!pg.contains(v)) v.pause(); });
  if (el === pg) window.scrollTo(0, 0); else if (el) el.scrollIntoView();
  var on = document.querySelector('nav.tabs a.on'); if (on && on.scrollIntoView) on.scrollIntoView({ inline: 'center', block: 'nearest' });
}
window.addEventListener('hashchange', route); route();

// Owner comments: saved on this phone, then sent (endpoint if configured, else WhatsApp)
var CFG = window.PLANNER_CFG || { endpoint: '', key: '' };
function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
document.querySelectorAll('form.fbk').forEach(function (f) {
  var k = 'simcha-planner-' + f.dataset.camp, saved = load(k);
  if (saved) { try { var s = JSON.parse(saved); f.c.value = s.c || ''; f.n.value = s.n || ''; } catch (e) {} }
  f.c.addEventListener('input', function () { store(k, JSON.stringify({ c: f.c.value, n: f.n.value })); });
});
function sendFb(ev, f) {
  ev.preventDefault();
  var d = (f.querySelector('input[name=d]:checked') || {}).value || 'No decision';
  var ans = [].map.call(f.querySelectorAll('.q input'), function (i) { return i.value.trim() ? '• ' + i.dataset.q + ': ' + i.value.trim() : ''; }).filter(Boolean).join('\n');
  if (!ans && !f.c.value.trim() && d === 'No decision') { f.c.focus(); f.c.placeholder = 'Please answer a question or type a comment first'; return false; }
  var msg = 'Simcha Island ads – owner comments\nCampaign: ' + f.dataset.title + '\nDecision: ' + d +
            '\nFrom: ' + (f.n.value || '—') + '\n\n' + (ans ? 'Answers:\n' + ans + '\n\n' : '') + f.c.value + '\n\n' + location.href.split('#')[0] + '#' + f.closest('section').id;
  var ok = f.querySelector('.ok'), btn = f.querySelector('button');
  function done(t) { ok.hidden = false; ok.textContent = t; btn.textContent = 'Submit again'; }
  function wa() { var u = 'https://wa.me/?text=' + encodeURIComponent(msg);
    ok.hidden = false; ok.innerHTML = '✔ Saved on this phone. <a class="wa" href="' + u + '" target="_blank" rel="noopener">Send to Alcor on WhatsApp →</a><small>Choose the “Simcha Island + Alcor Getaways” group and tap Send.</small>';
    btn.textContent = 'Update comments'; try { window.open(u, '_blank'); } catch (e) {} }
  if (CFG.endpoint) {
    fetch(CFG.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: CFG.key, Authorization: 'Bearer ' + CFG.key, Prefer: 'return=minimal' },
      body: JSON.stringify({ campaign: f.dataset.title, ad_id: f.dataset.camp, name: f.n.value || null,
        decision: d === 'Approved' ? 'approve' : d === 'Changes needed' ? 'change' : d === 'Not approved' ? 'reject' : null, comment: (ans ? ans + '\n\n' : '') + f.c.value }) })
      .then(function (r) { if (!r.ok) throw 0; done('✔ Thank you! Your comments reached the Alcor team.'); })
      .catch(wa);
  } else wa();
  return false;
}

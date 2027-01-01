// Clutek site: a light 3D network background, and real Clutek CRM screen
// recordings played on a floating CSS 3D screen as you scroll.
// Bundled with esbuild into /assets/3d/app.js (sh src3d/build.sh).
import {
  WebGLRenderer, Scene, PerspectiveCamera, Fog, Color, Group,
  BufferGeometry, Float32BufferAttribute, PointsMaterial, LineBasicMaterial,
  Points, LineSegments, CanvasTexture, SRGBColorSpace, MathUtils,
} from 'three';

const BG = 0xf5f8fb;
const root = document.documentElement;
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const finePointer = matchMedia('(hover: hover)').matches;

/* ───────── Page chrome ───────── */
const nav = document.getElementById('nav');
const onScrollNav = () => nav.classList.toggle('scrolled', scrollY > 40);
addEventListener('scroll', onScrollNav, { passive: true }); onScrollNav();

const burger = document.querySelector('.nav-burger');
const menu = document.getElementById('mobileMenu');
burger.addEventListener('click', () => {
  const open = burger.getAttribute('aria-expanded') !== 'true';
  burger.setAttribute('aria-expanded', String(open));
  menu.hidden = !open;
});
menu.addEventListener('click', e => { if (e.target.closest('a')) { burger.setAttribute('aria-expanded', 'false'); menu.hidden = true; } });
const year = document.getElementById('year'); if (year) year.textContent = new Date().getFullYear();

if (!reduceMotion && finePointer) {
  document.querySelectorAll('.tilt').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      el.style.transform = `perspective(800px) rotateX(${-y * 8}deg) rotateY(${x * 10}deg) translateZ(6px)`;
    });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
}

/* ───────── CRM story: seven screens that scroll with the page. The one in the middle of the window plays ───────── */
const track = document.getElementById('scTrack');
const list = document.getElementById('scList');
const items = [...list.children];
const steps = items.map(li => track.querySelector(`.sc-step[data-clip="${li.dataset.clip}"]`));
const screens = steps.map(s => s.querySelector('.display-wrap')), clips = steps.map(s => s.querySelector('video'));
const pauses = steps.map(s => s.querySelector('.sc-pause')), onPhone = matchMedia('(max-width:900px)');
let current = -1, inView = false, stopped = reduceMotion, moved = 0, tiltX = 0, tiltY = 0;
// What happens in a step, line by line: <span class="beat" data-from="approve">. Each line is ticked off as the video gets past it.
const beats = items.map((li, k) => {
  const marks = JSON.parse(clips[k].dataset.marks || '{}'), lines = [...li.querySelectorAll('.beat')];
  if (reduceMotion) lines.forEach(el => el.classList.add('done')); // the videos don't play: nothing to follow
  return lines.map((el, n) => ({ el, from: marks[el.dataset.from] ?? 0, to: marks[lines[n + 1]?.dataset.from] ?? marks.end ?? Infinity }));
});

// How far a step is from the middle of the window. On a phone, a step is its text and its screen; on a computer, its screen.
const offset = i => {
  const screen = screens[i].getBoundingClientRect();
  let top = onPhone.matches ? items[i].getBoundingClientRect().top : screen.top;
  if (screen.bottom - top > innerHeight - 60) top = screen.top; // a phone held sideways: the text doesn't fit too
  return (top + screen.bottom) / 2 - innerHeight / 2 - (onPhone.matches ? 26 : 16); // a little lower: the menu covers the top
};
// The visitor has scrolled more than half of the way to the story, so they are not reading the top of the page any more.
const arrived = () => scrollY > track.getBoundingClientRect().top;
const goTo = i => scrollTo({ top: scrollY + offset(i), behavior: reduceMotion ? 'auto' : 'smooth' });
const play = i => { if (inView && !stopped) clips[i].play().catch(() => {}); };
const pause = on => {
  stopped = on;
  pauses.forEach(b => b.setAttribute('aria-pressed', String(on)));
  if (on) clips[current].pause(); else { if (clips[current].ended) clips[current].currentTime = 0; play(current); }
};

function show(i) {
  if (i === current) return;
  current = i;
  items.forEach((li, k) => li.classList.toggle('on', k === i));
  steps.forEach((s, k) => s.classList.toggle('on', k === i));
  items[i].style.setProperty('--p', 0);
  clips.forEach((v, k) => { if (k !== i) v.pause(); });
  clips[i].preload = 'auto';
  clips[i].currentTime = 0;
  pause(reduceMotion); // someone who asked for less motion starts each video themselves
  if (clips[i + 1]) clips[i + 1].preload = 'auto'; // the next video is ready before the visitor gets there
}

clips.forEach((v, k) => {
  // A small wheel turns on the screen while its video is still loading.
  const wait = on => () => screens[k].classList.toggle('wait', on && k === current && !stopped);
  v.addEventListener('waiting', wait(true)); v.addEventListener('playing', wait(false)); v.addEventListener('pause', wait(false));
  // When a video ends, the page moves on to the next step, unless the visitor is scrolling or still reading the top of the page.
  // Then the video plays again, like the last one.
  v.addEventListener('ended', () => {
    if (k !== current || !inView || document.hidden) return;
    if (k < clips.length - 1 && !reduceMotion && arrived() && performance.now() - moved > 900) goTo(k + 1);
    else { v.currentTime = 0; play(k); }
  });
  pauses[k].addEventListener('click', () => pause(!stopped));
  screens[k].addEventListener('click', () => k === current ? pause(!stopped) : goTo(k));
});

// The line under the current step follows the video frame by frame.
(function progress() {
  const v = clips[current];
  if (v && v.duration) {
    const t = v.currentTime;
    items[current].style.setProperty('--p', (t / v.duration).toFixed(4));
    if (!reduceMotion) for (const { el, from, to } of beats[current]) { el.classList.toggle('now', t >= from && t < to); el.classList.toggle('done', t >= to); }
  }
  requestAnimationFrame(progress);
})();

function onScroll() {
  const away = steps.map((_, i) => offset(i));
  let best = current, least = current < 0 ? Infinity : Math.abs(away[current]) - 40; // the current step keeps its place until the next one is clearly closer
  away.forEach((d, i) => { if (Math.abs(d) < least) { best = i; least = Math.abs(d); } });
  show(best);
  // Each screen comes in tilted and straightens up in the middle of the window.
  if (!reduceMotion) steps.forEach((s, i) => s.style.setProperty('--d', MathUtils.clamp(away[i] / innerHeight, -1, 1).toFixed(3)));
}
addEventListener('scroll', () => { moved = performance.now(); onScroll(); }, { passive: true });
addEventListener('resize', onScroll);
// The screens, and the phone of the next section, lean a little toward the pointer.
if (finePointer && !reduceMotion) addEventListener('pointermove', e => {
  tiltX = e.clientX / innerWidth - 0.5; tiltY = e.clientY / innerHeight - 0.5;
  if (inView) { track.style.setProperty('--tx', tiltX.toFixed(3)); track.style.setProperty('--ty', tiltY.toFixed(3)); }
}, { passive: true });

list.addEventListener('click', e => { const li = e.target.closest('li'); if (li) goTo(items.indexOf(li)); });
// A link to one step of the story, such as the "New" line at the top of the page: <a href="#crm" data-step="quote">.
document.querySelectorAll('a[data-step]').forEach(a => a.addEventListener('click', e => {
  e.preventDefault();
  goTo(items.findIndex(li => li.dataset.clip === a.dataset.step));
}));

new IntersectionObserver(([e]) => {
  inView = e.isIntersecting;
  if (current >= 0) inView ? play(current) : clips[current].pause();
}).observe(track);
onScroll();

/* ───────── Deal Room: a real signing on a phone. The steps and the cards around it follow the video ───────── */
const room = document.getElementById('roomStage');
if (room) {
  const section = room.closest('.room'), scene = room.querySelector('.room-scene'), video = document.getElementById('roomVideo');
  const steps = [...document.getElementById('roomSteps').children], cards = [...room.querySelectorAll('[data-show]')], pause = document.getElementById('roomPause');
  const marks = JSON.parse(video.dataset.marks);
  const starts = [marks.open, marks.sign, marks.code, marks.signed], ends = [...starts.slice(1), marks.end];
  const LATER = 0.7;    // a notification shows up a moment after what it is about
  const HOLD = 3200;    // time to look at the end before it starts again (ms)
  let seen = false, stopped = reduceMotion, again = 0;

  const play = () => { if (seen && !stopped) video.play().catch(() => {}); };
  function paint() {
    const t = video.currentTime;
    let on = starts.length - 1;
    while (on > 0 && t < starts[on]) on--;
    steps.forEach((li, k) => li.classList.toggle('on', k === on));
    steps[on].firstElementChild.style.setProperty('--p', MathUtils.clamp((t - starts[on]) / (ends[on] - starts[on]), 0, 1).toFixed(4));
    cards.forEach(c => c.classList.toggle('show', reduceMotion || t >= marks[c.dataset.show] + LATER));
  }
  (function follow() { if (seen) paint(); requestAnimationFrame(follow); })();
  paint();

  video.addEventListener('ended', () => { again = setTimeout(() => { video.currentTime = 0; play(); }, HOLD); });
  steps.forEach((li, k) => li.addEventListener('click', () => {
    clearTimeout(again);
    video.preload = 'auto';
    video.currentTime = starts[k] + 0.01;
    paint(); play();
  }));
  pause.addEventListener('click', () => {
    stopped = !stopped;
    pause.setAttribute('aria-pressed', String(stopped));
    clearTimeout(again);
    if (stopped) video.pause(); else { if (video.ended) video.currentTime = 0; play(); }
  });
  pause.setAttribute('aria-pressed', String(stopped));

  // Load the video when it gets close, and play it only while it is on screen.
  new IntersectionObserver(([e], self) => { if (e.isIntersecting) { video.preload = 'auto'; self.disconnect(); } }, { rootMargin: '900px 0px' }).observe(section);
  new IntersectionObserver(([e]) => { if (e.isIntersecting) section.classList.add('in'); }, { threshold: 0.2 }).observe(section);
  new IntersectionObserver(([e]) => {
    seen = e.isIntersecting;
    clearTimeout(again);
    if (!seen) video.pause();
    else { if (video.ended) video.currentTime = 0; play(); }
  }, { threshold: 0.35 }).observe(scene);

  // The phone turns towards you as it comes in, then leans with the pointer.
  const wide = matchMedia('(min-width: 1081px)');
  const turn = () => {
    const r = room.getBoundingClientRect(), k = reduceMotion ? 1 : MathUtils.clamp((innerHeight - r.top) / innerHeight, 0, 1);
    scene.style.setProperty('--ry', `${(wide.matches ? -40 + k * 23 : -26 + k * 15) + tiltX * 12}deg`);
    scene.style.setProperty('--rx', `${14 - k * 9 - tiltY * 8}deg`);
  };
  addEventListener('scroll', turn, { passive: true });
  addEventListener('resize', turn);
  if (finePointer && !reduceMotion) addEventListener('pointermove', turn, { passive: true });
  turn();
}

/* ───────── Customization: the same CRM set up for three businesses ───────── */
const biz = document.getElementById('biz');
if (biz) {
  const tabs = [...biz.querySelectorAll('[role=tab]')], cards = [...biz.querySelectorAll('.biz-card')];
  cards.forEach(c => {
    const path = c.querySelector('.biz-path'), cur = +getComputedStyle(path).getPropertyValue('--cur');
    [...path.children].forEach((li, k) => li.classList.add(k < cur ? 'done' : k === cur ? 'cur' : 'next'));
  });
  // The examples rotate on their own, forever: the active tab's line fills up, then the next one starts.
  // Clicking a tab jumps to it and the rotation carries on from there. It pauses while off screen.
  let at = 0;
  const pick = i => {
    at = i;
    tabs.forEach((t, k) => t.setAttribute('aria-selected', String(k === i)));
    cards.forEach((c, k) => c.classList.toggle('on', k === i));
  };
  tabs.forEach((t, k) => {
    t.addEventListener('click', () => pick(k));
    t.addEventListener('animationend', e => { if (e.animationName === 'tabfill' && k === at) pick((at + 1) % cards.length); });
  });
  new IntersectionObserver(([e]) => biz.classList.toggle('paused', !e.isIntersecting), { threshold: 0.3 }).observe(biz);
}

/* ───────── 3D background: a soft network of nodes that drifts as you scroll ───────── */
function webglAvailable() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; }
}
if (reduceMotion || !webglAvailable()) {
  root.classList.add('no-3d');
  document.getElementById('scene').remove();
} else {
  start3D();
}

function dotTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  grd.addColorStop(0, 'rgba(255,255,255,1)'); grd.addColorStop(0.45, 'rgba(255,255,255,.9)'); grd.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grd; g.fillRect(0, 0, 64, 64);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

function start3D() {
  const canvas = document.getElementById('scene');
  const renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = SRGBColorSpace;
  const scene = new Scene();
  scene.fog = new Fog(BG, 8, 46);
  const camera = new PerspectiveCamera(45, 1, 0.1, 200);
  camera.position.set(0, 0, 10);

  const N = innerWidth < 700 ? 500 : 900;
  const pos = new Float32Array(N * 3), col = new Float32Array(N * 3);
  const cA = new Color(0x22b8d4), cB = new Color(0x22c38e);
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < N; i++) {
    pos.set([(rnd() - 0.5) * 60, (rnd() - 0.5) * 90, -40 + rnd() * 42], i * 3);
    const c = cA.clone().lerp(cB, rnd()); col.set([c.r, c.g, c.b], i * 3);
  }
  const pGeo = new BufferGeometry();
  pGeo.setAttribute('position', new Float32BufferAttribute(pos, 3));
  pGeo.setAttribute('color', new Float32BufferAttribute(col, 3));
  const field = new Group();
  field.add(new Points(pGeo, new PointsMaterial({ size: 0.16, map: dotTexture(), vertexColors: true, transparent: true, opacity: 0.55, depthWrite: false })));
  const linePos = [], M = Math.min(N, 520);
  for (let i = 0; i < M; i++) for (let j = i + 1; j < M; j++) {
    const dx = pos[i * 3] - pos[j * 3], dy = pos[i * 3 + 1] - pos[j * 3 + 1], dz = pos[i * 3 + 2] - pos[j * 3 + 2];
    if (dx * dx + dy * dy + dz * dz < 22) linePos.push(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2], pos[j * 3], pos[j * 3 + 1], pos[j * 3 + 2]);
  }
  const lGeo = new BufferGeometry(); lGeo.setAttribute('position', new Float32BufferAttribute(linePos, 3));
  field.add(new LineSegments(lGeo, new LineBasicMaterial({ color: 0x3fb8cc, transparent: true, opacity: 0.16, depthWrite: false })));
  scene.add(field);

  function resize() {
    renderer.setSize(innerWidth, innerHeight, false);
    camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize); resize();

  let mx = 0, my = 0, sy = scrollY;
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; }, { passive: true });
  const t0 = performance.now();
  function frame(now) {
    const t = (now - t0) / 1000;
    sy += (scrollY - sy) * 0.1;
    const k = sy / innerHeight;
    field.position.y = (k * 1.4) % 45;
    field.rotation.y = t * 0.012 + mx * 0.05;
    camera.position.x += (mx * 0.6 - camera.position.x) * 0.05;
    camera.position.y += (-my * 0.4 - camera.position.y) * 0.05;
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

// Licence calculator in the pricing section: what per-user licences would cost over 3 years.
const calc = document.getElementById('calc');
if (calc) {
  const users = document.getElementById('calcUsers'), price = document.getElementById('calcPrice'), total = document.getElementById('calcTotal');
  const money = new Intl.NumberFormat(document.documentElement.lang === 'fr' ? 'fr-CA' : 'en-CA',
    { style: 'currency', currency: 'CAD', maximumFractionDigits: 0 });
  const clamp = (v, max) => Math.min(max, Math.max(0, Number(v) || 0));
  const update = () => { total.textContent = money.format(Math.round(clamp(users.value, 1000)) * clamp(price.value, 1000) * 36); };
  users.addEventListener('input', update);
  price.addEventListener('input', update);
  update();
}

// "Try it with your business": an industry pipeline the visitor can drag deals in (made-up data).
const tryApp = document.getElementById('tryApp');
if (tryApp) {
  const FR = document.documentElement.lang === 'fr', L = FR ? 1 : 0;
  const T = FR
    ? { won: 'Gagné!', cheer: 'Bien joué! Imaginez maintenant vos vraies ventes ici.', drag: 'Glissez-moi', rename: 'Nom de l’étape', deals: n => n + (n > 1 ? ' affaires' : ' affaire') }
    : { won: 'Won!', cheer: 'Nice one. Now picture your real deals here.', drag: 'Drag me', rename: 'Stage name', deals: n => n + (n === 1 ? ' deal' : ' deals') };
  // [English, French] pairs. Deals: [name EN, name FR, detail EN, detail FR, amount, starting stage, owner initials]
  const INDUSTRIES = [
    { name: ['Logistics', 'Logistique'],
      stages: [['New request', 'Rate quoted', 'Trial load', 'Negotiation', 'Contract signed'],
               ['Nouvelle demande', 'Prix soumis', 'Livraison d’essai', 'Négociation', 'Contrat signé']],
      deals: [['Harbourline Freight', 'Harbourline Freight', 'Montréal → Toronto, weekly', 'Montréal → Toronto, chaque semaine', 48000, 3, 'MC'],
              ['Nordic Foods', 'Aliments Nordik', 'Reefer, 3 trucks', '3 camions réfrigérés', 36500, 2, 'JL'],
              ['Vertex Retail', 'Vertex Détail', 'Cross-dock, Laval', 'Transbordement, Laval', 22000, 1, 'SB'],
              ['Maple Paper Co.', 'Papiers Érable', 'Flatbed, monthly', 'Remorque plateau, chaque mois', 15800, 0, 'AT'],
              ['Atlas Pharma', 'Atlas Pharma', 'Temperature-controlled', 'Température contrôlée', 64000, 0, 'MC'],
              ['Boréal Lumber', 'Bois Boréal', 'Ottawa → Québec', 'Ottawa → Québec', 27500, 4, 'JL']] },
    { name: ['Construction', 'Construction'],
      stages: [['Lead', 'Site visit', 'Estimate sent', 'Bid review', 'Contract signed'],
               ['Prospect', 'Visite de chantier', 'Estimation envoyée', 'Offre à l’étude', 'Contrat signé']],
      deals: [['Rivière Condos', 'Condos Rivière', 'Phase 2, 48 units', 'Phase 2, 48 logements', 1200000, 2, 'AT'],
              ['Laval clinic', 'Clinique de Laval', 'Interior renovation', 'Rénovation intérieure', 340000, 1, 'MC'],
              ['Warehouse roof', 'Toiture d’entrepôt', 'Saint-Laurent', 'Saint-Laurent', 96000, 3, 'SB'],
              ['Office fit-out', 'Aménagement de bureaux', '3rd floor, 9,000 sq ft', '3e étage, 9 000 pi²', 210000, 0, 'JL'],
              ['School gym', 'Gymnase d’école', 'Public tender', 'Appel d’offres public', 480000, 0, 'AT']] },
    { name: ['Professional services', 'Services professionnels'],
      stages: [['Inquiry', 'Discovery call', 'Proposal', 'Engagement letter', 'Engaged'],
               ['Demande', 'Premier appel', 'Proposition', 'Lettre de mission', 'Mandat signé']],
      deals: [['Groupe Lavoie', 'Groupe Lavoie', 'Year-end audit', 'Audit de fin d’année', 28000, 3, 'AM'],
              ['Bélanger Inc.', 'Bélanger inc.', 'Tax planning', 'Planification fiscale', 9500, 2, 'JL'],
              ['Northstar Labs', 'Laboratoires Northstar', 'Payroll outsourcing', 'Impartition de la paie', 14000, 1, 'SB'],
              ['Kestrel Media', 'Médias Kestrel', 'Due diligence', 'Vérification avant achat', 42000, 0, 'AM'],
              ['Côté & Sons', 'Côté & Fils', 'Monthly bookkeeping', 'Tenue de livres mensuelle', 7200, 0, 'MC']] },
    { name: ['Real estate', 'Immobilier'],
      stages: [['New buyer', 'Showing', 'Offer made', 'Inspection', 'Sold'],
               ['Nouvel acheteur', 'Visite', 'Offre déposée', 'Inspection', 'Vendu']],
      deals: [['Plateau duplex', 'Duplex au Plateau', 'Young family', 'Jeune famille', 865000, 3, 'SB'],
              ['Griffintown condo', 'Condo à Griffintown', '2 bedrooms, river view', '2 chambres, vue sur le fleuve', 529000, 2, 'MC'],
              ['Brossard bungalow', 'Bungalow à Brossard', 'First-time buyers', 'Premier achat', 612000, 1, 'JL'],
              ['Rosemont triplex', 'Triplex à Rosemont', 'Investor', 'Investisseur', 1050000, 0, 'AT'],
              ['Laurentians chalet', 'Chalet dans les Laurentides', 'Weekend home', 'Résidence secondaire', 740000, 0, 'SB']] },
  ];
  const fresh = ind => ({ stages: ind.stages[L].slice(), deals: ind.deals.map((d, id) => ({ id, name: d[L], detail: d[2 + L], amount: d[4], stage: d[5], owner: d[6] })) });
  const state = INDUSTRIES.map(fresh);
  const money = new Intl.NumberFormat(FR ? 'fr-CA' : 'en-CA', { style: 'currency', currency: 'CAD', notation: 'compact', maximumFractionDigits: 1 });
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const inds = tryApp.querySelector('.try-inds'), board = document.getElementById('tryBoard');
  const wonEl = document.getElementById('tryWon'), toast = document.getElementById('tryToast');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let cur = 0, hint = true, shownWon = 0, drag = null, ignoreClickUntil = 0;

  const last = () => state[cur].stages.length - 1;
  const wonSum = () => state[cur].deals.filter(d => d.stage === last()).reduce((a, d) => a + d.amount, 0);
  function hintId() {
    const open = state[cur].deals.filter(d => d.stage < last());
    return open.length ? open.reduce((a, d) => (d.stage > a.stage ? d : a)).id : -1;
  }
  function render(focusId) {
    const s = state[cur], h = hint ? hintId() : -1;
    board.innerHTML = s.stages.map((name, i) => {
      const deals = s.deals.filter(d => d.stage === i), total = deals.reduce((a, d) => a + d.amount, 0);
      return `<div class="try-col${i === last() ? ' win' : ''}" data-stage="${i}">
        <div class="try-head"><input class="try-name" data-stage="${i}" value="${esc(name)}" maxlength="28" spellcheck="false" aria-label="${esc(T.rename)} ${i + 1}">
        <span class="try-sum">${T.deals(deals.length)} · ${money.format(total)}</span></div>
        <div class="try-cards">${deals.map(d => `<button type="button" class="try-card${i === last() ? ' won' : ''}" data-id="${d.id}">
          <span class="try-card-name">${esc(d.name)}</span><span class="try-card-detail">${esc(d.detail)}</span>
          <span class="try-card-foot"><b>${money.format(d.amount)}</b><i aria-hidden="true">${d.owner}</i></span>
          ${d.id === h ? `<span class="try-hint" aria-hidden="true">${T.drag} →</span>` : ''}</button>`).join('')}</div></div>`;
    }).join('');
    if (focusId != null) board.querySelector(`[data-id="${focusId}"]`)?.focus({ preventScroll: true });
    countTo(wonSum());
  }
  function countTo(target) {
    const from = shownWon, t0 = performance.now();
    shownWon = target;
    if (reduced || from === target) { wonEl.textContent = money.format(target); return; }
    (function step(t) {
      const k = Math.min(1, (t - t0) / 700), v = from + (target - from) * (1 - (1 - k) ** 3);
      wonEl.textContent = money.format(Math.round(v));
      if (k < 1 && shownWon === target) requestAnimationFrame(step);
    })(t0);
  }
  function move(id, to, keyboard) {
    const d = state[cur].deals.find(x => x.id === id);
    to = Math.max(0, Math.min(last(), to));
    if (!d || d.stage === to) return;
    const entering = to === last();
    d.stage = to;
    hint = false;
    render(keyboard ? id : null);
    const el = board.querySelector(`[data-id="${id}"]`);
    el?.classList.add('pop');
    el?.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: reduced ? 'auto' : 'smooth' });
    if (entering) celebrate(d, el);
  }
  function celebrate(d, el) {
    toast.innerHTML = `<b>${T.won} ${esc(d.name)}, ${money.format(d.amount)}.</b> ${T.cheer}`;
    toast.classList.add('show');
    clearTimeout(celebrate.timer);
    celebrate.timer = setTimeout(() => toast.classList.remove('show'), 4200);
    if (!reduced) confetti(el);
  }
  function confetti(from) {
    const box = tryApp.getBoundingClientRect(), r = (from || tryApp).getBoundingClientRect();
    const c = document.createElement('canvas'), dpr = Math.min(2, devicePixelRatio || 1);
    c.className = 'try-confetti'; c.width = box.width * dpr; c.height = box.height * dpr;
    tryApp.appendChild(c);
    const g = c.getContext('2d'); g.scale(dpr, dpr);
    const x0 = r.left - box.left + r.width / 2, y0 = r.top - box.top + r.height / 3;
    const colors = ['#00C4E0', '#00D48A', '#0E7490', '#0F9F86', '#FFB547', '#FF6B6B'];
    const P = Array.from({ length: 110 }, () => {
      const a = -Math.PI / 2 + (Math.random() - 0.5) * 2.4, v = 4 + Math.random() * 8;
      return { x: x0, y: y0, vx: Math.cos(a) * v, vy: Math.sin(a) * v, w: 5 + Math.random() * 6, h: 3 + Math.random() * 4, r: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4, c: colors[(Math.random() * colors.length) | 0] };
    });
    const t0 = performance.now();
    (function frame(t) {
      const k = (t - t0) / 1600;
      g.clearRect(0, 0, box.width, box.height);
      g.globalAlpha = Math.max(0, 1 - k * k);
      for (const p of P) {
        p.vy += 0.24; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.r += p.vr;
        g.save(); g.translate(p.x, p.y); g.rotate(p.r); g.fillStyle = p.c; g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); g.restore();
      }
      if (k < 1) requestAnimationFrame(frame); else c.remove();
    })(t0);
  }

  inds.innerHTML = INDUSTRIES.map((ind, i) => `<button type="button" role="radio" aria-checked="${i === cur}" data-i="${i}">${ind.name[L]}</button>`).join('');
  inds.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b || +b.dataset.i === cur) return;
    cur = +b.dataset.i;
    [...inds.children].forEach(x => x.setAttribute('aria-checked', String(x === b)));
    shownWon = wonSum();
    render();
  });
  inds.addEventListener('keydown', e => {
    if (!['ArrowRight', 'ArrowLeft'].includes(e.key)) return;
    const n = INDUSTRIES.length, i = (cur + (e.key === 'ArrowRight' ? 1 : n - 1)) % n;
    inds.children[i].click(); inds.children[i].focus(); e.preventDefault();
  });
  document.getElementById('tryReset').addEventListener('click', () => { state[cur] = fresh(INDUSTRIES[cur]); render(); });

  // Click (or tap) moves a deal one stage forward; arrow keys move it either way.
  board.addEventListener('click', e => {
    const el = e.target.closest('.try-card');
    if (!el || performance.now() < ignoreClickUntil) return;
    const d = state[cur].deals.find(x => x.id === +el.dataset.id);
    if (d.stage < last()) move(d.id, d.stage + 1, e.detail === 0);
  });
  board.addEventListener('keydown', e => {
    if (e.target.matches('.try-name')) { if (e.key === 'Enter') e.target.blur(); return; }
    const el = e.target.closest('.try-card');
    if (!el || !['ArrowRight', 'ArrowLeft'].includes(e.key)) return;
    const d = state[cur].deals.find(x => x.id === +el.dataset.id);
    move(d.id, d.stage + (e.key === 'ArrowRight' ? 1 : -1), true);
    e.preventDefault();
  });
  board.addEventListener('change', e => {
    if (!e.target.matches('.try-name')) return;
    const i = +e.target.dataset.stage, v = e.target.value.trim();
    if (v) state[cur].stages[i] = v; else e.target.value = state[cur].stages[i];
  });

  // Drag and drop with pointer events (mouse, pen and touch; touch keeps vertical scrolling).
  const colAt = (x, y) => document.elementFromPoint(x, y)?.closest('.try-col');
  const endDrag = () => {
    if (!drag) return;
    if (drag.on) { drag.ghost.remove(); drag.el.classList.remove('dragging'); drag.over?.classList.remove('over'); document.body.classList.remove('try-dragging'); }
    drag = null;
  };
  board.addEventListener('pointerdown', e => {
    const el = e.target.closest('.try-card');
    if (el && e.button === 0) drag = { el, id: +el.dataset.id, x: e.clientX, y: e.clientY, pid: e.pointerId, on: false };
  });
  window.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.pid) return;
    if (!drag.on) {
      if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 6) return;
      const r = drag.el.getBoundingClientRect();
      drag.on = true; drag.ox = e.clientX - r.left; drag.oy = e.clientY - r.top;
      drag.ghost = drag.el.cloneNode(true);
      drag.ghost.classList.remove('pop', 'dragging');
      drag.ghost.classList.add('try-ghost'); drag.ghost.removeAttribute('data-id'); drag.ghost.style.width = r.width + 'px';
      drag.ghost.querySelector('.try-hint')?.remove();
      // Place the copy under the pointer before it is shown, so it never appears at the corner of the page.
      drag.ghost.style.transform = `translate(${r.left}px,${r.top}px) rotate(2.5deg)`;
      document.body.appendChild(drag.ghost);
      drag.el.classList.add('dragging'); document.body.classList.add('try-dragging');
    }
    drag.ghost.style.transform = `translate(${e.clientX - drag.ox}px,${e.clientY - drag.oy}px) rotate(2.5deg)`;
    const col = colAt(e.clientX, e.clientY);
    if (col !== drag.over) { drag.over?.classList.remove('over'); col?.classList.add('over'); drag.over = col; }
    const b = board.getBoundingClientRect();
    if (e.clientX < b.left + 40) board.scrollLeft -= 12; else if (e.clientX > b.right - 40) board.scrollLeft += 12;
  });
  window.addEventListener('pointerup', e => {
    if (!drag || e.pointerId !== drag.pid) return;
    const { on, id } = drag, col = on && colAt(e.clientX, e.clientY);
    endDrag();
    if (on) { ignoreClickUntil = performance.now() + 350; if (col) move(id, +col.dataset.stage); }
  });
  window.addEventListener('pointercancel', e => { if (drag && e.pointerId === drag.pid) endDrag(); });

  render();
}

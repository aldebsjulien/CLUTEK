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

/* ───────── CRM story ───────── */
const track = document.getElementById('scTrack');
const list = document.getElementById('scList');
const laptop = document.getElementById('laptop');
const items = [...list.children];
const clips = items.map(li => document.querySelector(`video.clip[data-clip="${li.dataset.clip}"]`));
let current = -1, inView = false, tiltX = 0, tiltY = 0;

function show(i) {
  if (i === current) return;
  current = i;
  items.forEach((li, k) => li.classList.toggle('on', k === i));
  items[i].querySelector('button').style.setProperty('--p', 0);
  clips.forEach((v, k) => {
    v.classList.toggle('on', k === i);
    if (k === i) {
      v.preload = 'auto';
      v.currentTime = 0;
      if (inView && !reduceMotion) v.play().catch(() => {});
    } else {
      v.pause();
    }
  });
  const next = clips[i + 1]; if (next) next.preload = 'auto';
}

// When a clip ends, the page moves on to the next step by itself; the last clip replays.
const stepTop = i => track.getBoundingClientRect().top + scrollY + (i + 0.5) / items.length * (track.offsetHeight - innerHeight);
clips.forEach((v, k) => v.addEventListener('ended', () => {
  if (k !== current || !inView) return;
  if (k < items.length - 1) scrollTo({ top: stepTop(k + 1), behavior: 'smooth' });
  else { v.currentTime = 0; v.play().catch(() => {}); }
}));

// The progress line under the current step follows the video frame by frame.
(function progress() {
  const v = clips[current];
  if (v && v.duration) items[current].querySelector('button').style.setProperty('--p', (v.currentTime / v.duration).toFixed(4));
  requestAnimationFrame(progress);
})();

function onScroll() {
  const r = track.getBoundingClientRect();
  const p = MathUtils.clamp(-r.top / Math.max(1, r.height - innerHeight), 0, 0.9999);
  show(Math.floor(p * items.length));
  // The screen straightens up as the story starts, then turns slowly.
  const enter = MathUtils.clamp((innerHeight - r.top) / innerHeight, 0, 1);
  laptop.style.setProperty('--rx', `${16 - enter * 10 - tiltY * 4}deg`);
  laptop.style.setProperty('--ry', `${-8 + p * 12 + tiltX * 6}deg`);
}
addEventListener('scroll', onScroll, { passive: true });
addEventListener('resize', onScroll);
if (finePointer && !reduceMotion) addEventListener('pointermove', e => {
  tiltX = e.clientX / innerWidth - 0.5; tiltY = e.clientY / innerHeight - 0.5; onScroll();
}, { passive: true });

list.addEventListener('click', e => {
  const li = e.target.closest('li'); if (!li) return;
  const i = items.indexOf(li);
  scrollTo({ top: stepTop(i), behavior: reduceMotion ? 'auto' : 'smooth' });
});

new IntersectionObserver(([e]) => {
  inView = e.isIntersecting;
  const v = clips[current];
  if (v) inView && !reduceMotion ? v.play().catch(() => {}) : v.pause();
}).observe(track);
onScroll();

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

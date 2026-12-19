// Clutek 3D site: a scroll-driven fly-through of the Clutek CRM.
// Bundled with esbuild into /assets/3d/app.js (see src3d/build.sh).
import {
  WebGLRenderer, Scene, PerspectiveCamera, FogExp2, Color, Group, Vector3, Vector2,
  SphereGeometry, PlaneGeometry, CylinderGeometry, BufferGeometry, Float32BufferAttribute,
  MeshStandardMaterial, MeshBasicMaterial, PointsMaterial, LineBasicMaterial, SpriteMaterial,
  Mesh, Points, LineSegments, Sprite, AmbientLight, PointLight, CanvasTexture, TextureLoader,
  VideoTexture, SRGBColorSpace, AdditiveBlending, Raycaster, MathUtils, Quaternion, Euler,
} from 'three';

const CYAN = 0x00c4e0, GREEN = 0x00d48a, BG = 0x060a0f;
const root = document.documentElement;
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ───────── Page chrome that works with or without 3D ───────── */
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

// Media used by the 3D screens and the lightbox, in tour order.
const MEDIA = [
  { id: 'home', img: '/assets/crm/home.webp', alt: 'Clutek CRM home dashboard' },
  { id: 'pipeline', video: '/assets/crm/pipeline.mp4', poster: '/assets/crm/pipeline-poster.webp', alt: 'Pipeline board' },
  { id: 'lead-path', video: '/assets/crm/lead-path.mp4', poster: '/assets/crm/lead-path-poster.webp', alt: 'Lead path' },
  { id: 'account', img: '/assets/crm/account.webp', alt: 'Account page' },
  { id: 'opportunities', img: '/assets/crm/opportunities.webp', alt: 'Opportunities list view' },
  { id: 'calendar', img: '/assets/crm/calendar.webp', alt: 'Calendar' },
  { id: 'query', video: '/assets/crm/query.mp4', poster: '/assets/crm/query-poster.webp', alt: 'Query editor' },
  { id: 'trigger', img: '/assets/crm/trigger.webp', alt: 'Trigger code editor' },
  { id: 'setup', img: '/assets/crm/setup.webp', alt: 'Setup' },
];
const mediaById = Object.fromEntries(MEDIA.map(m => [m.id, m]));

// Lightbox
const lb = document.getElementById('lightbox');
const lbBody = lb.querySelector('.lb-body');
let lbReturn = null;
function openLightbox(id) {
  const m = mediaById[id]; if (!m) return;
  lbReturn = document.activeElement;
  lbBody.innerHTML = '';
  if (m.video) {
    const v = document.createElement('video');
    Object.assign(v, { src: m.video, poster: m.poster, controls: true, autoplay: true, muted: true, loop: true, playsInline: true });
    v.setAttribute('aria-label', m.alt);
    lbBody.appendChild(v);
  } else {
    const i = new Image(); i.src = m.img; i.alt = m.alt; lbBody.appendChild(i);
  }
  lb.hidden = false;
  lb.querySelector('.lb-close').focus();
}
function closeLightbox() { lb.hidden = true; lbBody.innerHTML = ''; if (lbReturn) lbReturn.focus(); }
lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('.lb-close')) closeLightbox(); });
addEventListener('keydown', e => { if (e.key === 'Escape' && !lb.hidden) closeLightbox(); });
document.querySelectorAll('.view[data-media]').forEach(b => b.addEventListener('click', () => openLightbox(b.dataset.media)));

// Card tilt (pointer devices only)
if (!reduceMotion && matchMedia('(hover: hover)').matches) {
  document.querySelectorAll('.tilt').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      el.style.transform = `perspective(800px) rotateX(${-y * 10}deg) rotateY(${x * 12}deg) translateZ(6px)`;
    });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
}

// Active tour stop (cards fade in)
const stops = [...document.querySelectorAll('.stop')];
function updateActive() {
  const mid = innerHeight / 2;
  let best = -1, bestD = Infinity;
  stops.forEach((s, i) => {
    const r = s.getBoundingClientRect();
    const d = mid < r.top ? r.top - mid : mid > r.bottom ? mid - r.bottom : 0;
    if (d < bestD) { bestD = d; best = i; }
  });
  stops.forEach((s, i) => s.classList.toggle('active', i === best && bestD < innerHeight * 0.4));
  return bestD < innerHeight * 0.4 ? best : -1;
}
addEventListener('scroll', updateActive, { passive: true }); updateActive();

/* ───────── 3D ───────── */
function webglAvailable() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; }
}
if (reduceMotion || !webglAvailable()) {
  root.classList.add('no-3d');
  document.getElementById('scene').remove();
} else {
  start3D();
}

function glowTexture(inner = 'rgba(0,196,224,1)', outer = 'rgba(0,196,224,0)') {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  grd.addColorStop(0, inner); grd.addColorStop(0.25, inner.replace(/[\d.]+\)$/, '0.45)')); grd.addColorStop(1, outer);
  g.fillStyle = grd; g.fillRect(0, 0, 128, 128);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

function frameTexture() {
  // Rounded glowing frame drawn behind each screen.
  const w = 1024, h = 660, c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d');
  const grd = g.createLinearGradient(0, 0, w, h); grd.addColorStop(0, '#00C4E0'); grd.addColorStop(1, '#00D48A');
  g.shadowColor = '#00C4E0'; g.shadowBlur = 40;
  g.strokeStyle = grd; g.lineWidth = 6;
  const r = 28, x = 40, y = 40, ww = w - 80, hh = h - 80;
  g.beginPath(); g.roundRect(x, y, ww, hh, r); g.stroke();
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

function makeEmblem() {
  // The Clutek mark in 3D: a hub with eight nodes, the four diagonals wired to it.
  const g = new Group();
  const hubMat = new MeshStandardMaterial({ color: CYAN, emissive: CYAN, emissiveIntensity: 0.9, roughness: 0.25, metalness: 0.3 });
  const cyanMat = new MeshStandardMaterial({ color: CYAN, emissive: CYAN, emissiveIntensity: 0.7, roughness: 0.3, metalness: 0.2 });
  const greenMat = new MeshStandardMaterial({ color: GREEN, emissive: GREEN, emissiveIntensity: 0.7, roughness: 0.3, metalness: 0.2 });
  const hub = new Mesh(new SphereGeometry(0.62, 48, 48), hubMat); g.add(hub);
  const glowC = new SpriteMaterial({ map: glowTexture(), blending: AdditiveBlending, depthWrite: false, transparent: true });
  const glowG = new SpriteMaterial({ map: glowTexture('rgba(0,212,138,1)', 'rgba(0,212,138,0)'), blending: AdditiveBlending, depthWrite: false, transparent: true });
  const big = new Sprite(glowC); big.scale.setScalar(7); big.material = glowC.clone(); big.material.opacity = 0.5; g.add(big);
  const nodes = [];
  const nodeGeo = new SphereGeometry(0.22, 32, 32);
  const linkMat = new MeshStandardMaterial({ color: GREEN, emissive: GREEN, emissiveIntensity: 0.5, transparent: true, opacity: 0.75 });
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2 + Math.PI / 2;
    const diag = i % 2 === 1;
    const R = 2.25;
    const n = new Mesh(nodeGeo, diag ? greenMat : cyanMat);
    n.position.set(Math.cos(a) * R, Math.sin(a) * R, 0);
    n.userData = { a, R, phase: i * 0.7 };
    const s = new Sprite(diag ? glowG : glowC); s.scale.setScalar(1.3); n.add(s);
    g.add(n); nodes.push(n);
    if (diag) {
      const len = R - 0.85;
      const link = new Mesh(new CylinderGeometry(0.035, 0.035, len, 8), linkMat);
      link.userData = { node: n };
      g.add(link); n.userData.link = link;
    }
  }
  g.userData.update = (t) => {
    nodes.forEach(n => {
      const { a, R, phase, link } = n.userData;
      n.position.z = Math.sin(t * 0.9 + phase) * 0.45;
      n.position.x = Math.cos(a) * R; n.position.y = Math.sin(a) * R;
      if (link) {
        const dir = n.position.clone();
        const mid = dir.clone().multiplyScalar(0.5 + 0.62 / (2 * dir.length()));
        link.position.copy(mid);
        link.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), dir.clone().normalize());
        link.scale.y = (dir.length() - 0.85) / (R - 0.85);
      }
    });
    hub.scale.setScalar(1 + Math.sin(t * 2) * 0.03);
  };
  return g;
}

function start3D() {
  const canvas = document.getElementById('scene');
  const renderer = new WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = SRGBColorSpace;
  const scene = new Scene();
  scene.background = new Color(BG);
  scene.fog = new FogExp2(BG, 0.028);
  const camera = new PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 400);

  scene.add(new AmbientLight(0xffffff, 0.35));
  const l1 = new PointLight(CYAN, 60, 40); l1.position.set(4, 3, 6); scene.add(l1);
  const l2 = new PointLight(GREEN, 40, 40); l2.position.set(-5, -3, 4); scene.add(l2);

  // Hero emblem and a second one waiting at the end of the journey.
  const emblem = makeEmblem(); scene.add(emblem);
  const endEmblem = makeEmblem(); scene.add(endEmblem);
  const l3 = new PointLight(CYAN, 60, 40); scene.add(l3);

  // Particle field along the whole flight path.
  const PATH_END = -250;
  const N = innerWidth < 700 ? 1400 : 2600;
  const pos = new Float32Array(N * 3), col = new Float32Array(N * 3);
  const cA = new Color(CYAN), cB = new Color(GREEN);
  for (let i = 0; i < N; i++) {
    const z = MathUtils.randFloat(PATH_END - 20, 14);
    const r = MathUtils.randFloat(5, 28), a = Math.random() * Math.PI * 2;
    pos.set([Math.cos(a) * r, Math.sin(a) * r * 0.7, z], i * 3);
    const c = cA.clone().lerp(cB, Math.random()); col.set([c.r, c.g, c.b], i * 3);
  }
  const pGeo = new BufferGeometry();
  pGeo.setAttribute('position', new Float32BufferAttribute(pos, 3));
  pGeo.setAttribute('color', new Float32BufferAttribute(col, 3));
  const dot = glowTexture('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
  const points = new Points(pGeo, new PointsMaterial({ size: 0.22, map: dot, vertexColors: true, transparent: true, opacity: 0.85, depthWrite: false, blending: AdditiveBlending }));
  scene.add(points);

  // Constellation lines between nearby particles (a CRM is a network).
  const linePos = [];
  const sample = Math.min(N, 700);
  for (let i = 0; i < sample; i++) {
    for (let j = i + 1; j < sample; j++) {
      const dx = pos[i * 3] - pos[j * 3], dy = pos[i * 3 + 1] - pos[j * 3 + 1], dz = pos[i * 3 + 2] - pos[j * 3 + 2];
      if (dx * dx + dy * dy + dz * dz < 16) linePos.push(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2], pos[j * 3], pos[j * 3 + 1], pos[j * 3 + 2]);
    }
  }
  const lGeo = new BufferGeometry(); lGeo.setAttribute('position', new Float32BufferAttribute(linePos, 3));
  scene.add(new LineSegments(lGeo, new LineBasicMaterial({ color: CYAN, transparent: true, opacity: 0.12, depthWrite: false })));

  // CRM screens floating along the path.
  const loader = new TextureLoader();
  const maxAniso = renderer.capabilities.getMaxAnisotropy();
  const frameTex = frameTexture();
  const SW = 6.4, SH = 4.0;
  const screens = [];
  stops.forEach((stopEl, i) => {
    const m = mediaById[stopEl.querySelector('.view').dataset.media];
    const side = stopEl.dataset.side === 'left' ? -1 : 1;
    const g = new Group();
    g.position.set(side * 2.4, Math.sin(i * 1.3) * 0.5, -16 - i * 13);
    g.rotation.y = -side * 0.22;
    let tex, video = null;
    if (m.video) {
      video = document.createElement('video');
      Object.assign(video, { src: m.video, muted: true, loop: true, playsInline: true, preload: 'auto', crossOrigin: 'anonymous' });
      video.setAttribute('playsinline', '');
      tex = new VideoTexture(video);
      // Show the poster until the video plays.
      loader.load(m.poster, t => { if (video.paused) { t.colorSpace = SRGBColorSpace; screen.material.map = t; screen.material.needsUpdate = true; } });
    } else {
      tex = loader.load(m.img);
    }
    tex.colorSpace = SRGBColorSpace; tex.anisotropy = maxAniso;
    const screen = new Mesh(new PlaneGeometry(SW, SH), new MeshBasicMaterial({ map: tex, toneMapped: false, fog: false }));
    screen.userData = { media: m.id };
    const frame = new Mesh(new PlaneGeometry(SW * 1.087, SH * 1.135), new MeshBasicMaterial({ map: frameTex, transparent: true, depthWrite: false, blending: AdditiveBlending }));
    frame.position.z = -0.02;
    const back = new Mesh(new PlaneGeometry(SW + 0.12, SH + 0.12), new MeshBasicMaterial({ color: 0x0a1018 }));
    back.position.z = -0.04;
    g.add(back, frame, screen);
    scene.add(g);
    screens.push({ g, screen, video, tex, side, stopEl, base: g.position.clone() });
  });
  let lastZ = -40;

  // Camera keyframes tied to page sections.
  const tmpQ = new Quaternion();
  function poseForScreen(s) {
    const mobile = innerWidth < 700;
    const normal = new Vector3(0, 0, 1).applyQuaternion(tmpQ.setFromEuler(new Euler(0, s.g.rotation.y, 0)));
    const right = new Vector3(1, 0, 0).applyQuaternion(tmpQ);
    const center = s.g.position.clone();
    const vfov = MathUtils.degToRad(camera.fov);
    const aspect = innerWidth / innerHeight;
    // Distance that fits the screen in the space left next to (or above) the caption card.
    const fitW = mobile ? 0.94 : 0.55, fitH = mobile ? 0.5 : 0.74;
    const dW = (SW / 2) / (Math.tan(vfov / 2) * aspect * fitW);
    const dH = (SH / 2) / (Math.tan(vfov / 2) * fitH);
    const d = Math.max(dW, dH);
    const look = center.clone();
    if (mobile) {
      look.y -= SH * 0.42;
    } else {
      // Shift the view so the screen sits on its own side of the viewport.
      const halfW = Math.tan(vfov / 2) * aspect * d;
      look.addScaledVector(right, -s.side * halfW * 0.32);
    }
    const p = look.clone().addScaledVector(normal, d);
    return { p, l: look };
  }
  let keys = [];
  function buildKeys() {
    const mobile = innerWidth < 700;
    const vh = innerHeight;
    const top = el => el.getBoundingClientRect().top + scrollY;
    emblem.position.set(mobile ? 0 : 3.4, mobile ? 2.6 : 0.1, 0);
    emblem.scale.setScalar(mobile ? 0.62 : 1);
    // Phones need the camera further back, so the screens are spaced further apart.
    const first = mobile ? 24 : 16, gap = mobile ? 22 : 13;
    screens.forEach((s, i) => {
      s.g.position.set(mobile ? 0 : s.side * 2.4, Math.sin(i * 1.3) * 0.5, -first - i * gap);
      s.g.rotation.y = mobile ? 0 : -s.side * 0.22;
      s.base.copy(s.g.position);
    });
    lastZ = screens.length ? screens[screens.length - 1].g.position.z : -40;
    endEmblem.position.set(0, 0, lastZ - 34);
    l3.position.set(3, 3, lastZ - 28);
    keys = [];
    keys.push({ y: 0, p: new Vector3(0, 0, mobile ? 13 : 10), l: new Vector3(0, 0, 0) });
    const intro = document.querySelector('[data-stop=intro]');
    if (intro) keys.push({ y: top(intro) + intro.offsetHeight / 2 - vh / 2, p: new Vector3(0, 0.3, -3), l: new Vector3(0, 0, -16) });
    screens.forEach(s => {
      const pose = poseForScreen(s);
      const t = top(s.stopEl), h = s.stopEl.offsetHeight;
      keys.push({ y: t + h * 0.18 - vh / 2, ...pose });
      keys.push({ y: t + h * 0.82 - vh / 2, p: pose.p.clone(), l: pose.l.clone() });
    });
    const outro = document.querySelector('[data-stop=outro]');
    if (outro) keys.push({ y: top(outro) + outro.offsetHeight / 2 - vh / 2, p: new Vector3(0, 0.5, lastZ - 8), l: new Vector3(0, 0, lastZ - 34) });
    const contact = document.getElementById('contact');
    const docEnd = document.documentElement.scrollHeight - vh;
    keys.push({ y: Math.min(top(contact), docEnd), p: new Vector3(mobile ? 0 : 3.2, 0, lastZ - 34 + (mobile ? 14 : 10)), l: new Vector3(mobile ? 0 : 3.2, 0, lastZ - 34) });
    keys.push({ y: docEnd + 1, p: new Vector3(mobile ? 0 : 3.2, 0, lastZ - 34 + (mobile ? 14 : 10)), l: new Vector3(mobile ? 0 : 3.2, 0, lastZ - 34) });
    keys.sort((a, b) => a.y - b.y);
  }
  const ease = t => t * t * (3 - 2 * t);
  function targetAt(y) {
    if (y <= keys[0].y) return keys[0];
    for (let i = 0; i < keys.length - 1; i++) {
      const a = keys[i], b = keys[i + 1];
      if (y <= b.y) {
        const t = ease((y - a.y) / Math.max(1, b.y - a.y));
        return { p: a.p.clone().lerp(b.p, t), l: a.l.clone().lerp(b.l, t) };
      }
    }
    return keys[keys.length - 1];
  }

  function resize() {
    renderer.setSize(innerWidth, innerHeight, false);
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
    buildKeys();
  }
  addEventListener('resize', resize);
  // Re-measure once fonts and lazy content settle.
  addEventListener('load', buildKeys);
  if (document.fonts) document.fonts.ready.then(buildKeys);
  new ResizeObserver(() => buildKeys()).observe(document.body);
  resize();

  const start = targetAt(scrollY);
  const camP = start.p.clone(), camL = start.l.clone();
  camera.position.copy(camP); camera.lookAt(camL);

  // Pointer: parallax and clickable screens.
  const mouse = new Vector2(), ndc = new Vector2(-9, -9);
  addEventListener('pointermove', e => {
    mouse.set(e.clientX / innerWidth - 0.5, e.clientY / innerHeight - 0.5);
    ndc.set((e.clientX / innerWidth) * 2 - 1, -(e.clientY / innerHeight) * 2 + 1);
  }, { passive: true });
  const ray = new Raycaster();
  const screenMeshes = screens.map(s => s.screen);
  function hitScreen(x, y) {
    ray.setFromCamera(new Vector2((x / innerWidth) * 2 - 1, -(y / innerHeight) * 2 + 1), camera);
    const h = ray.intersectObjects(screenMeshes)[0];
    return h && h.distance < 30 ? h.object.userData.media : null;
  }
  // The canvas sits under the page, so listen on the document and ignore clicks on real content.
  document.addEventListener('click', e => {
    if (e.target.closest('a,button,input,textarea,label,.card,.cap,.svc,.steps li,form,details,.lightbox,.thanks,header,.mobile-menu')) return;
    const id = hitScreen(e.clientX, e.clientY);
    if (id) openLightbox(id);
  });

  let activeIdx = -1;
  const clockStart = performance.now();
  function frame(now) {
    const t = (now - clockStart) / 1000;
    const tgt = targetAt(scrollY);
    camP.lerp(tgt.p, 0.08); camL.lerp(tgt.l, 0.08);
    camera.position.set(camP.x + mouse.x * 0.6, camP.y - mouse.y * 0.4, camP.z);
    camera.lookAt(camL);

    emblem.rotation.y = Math.sin(t * 0.35) * 0.5 + mouse.x * 0.4;
    emblem.rotation.x = Math.sin(t * 0.25) * 0.18 + mouse.y * 0.25;
    emblem.rotation.z = t * 0.08;
    emblem.userData.update(t);
    endEmblem.rotation.y = t * 0.25; endEmblem.rotation.z = Math.sin(t * 0.3) * 0.2;
    endEmblem.userData.update(t + 1.5);
    points.rotation.z = t * 0.01;

    screens.forEach((s, i) => {
      s.g.position.y = s.base.y + Math.sin(t * 0.6 + i) * 0.08;
      // Screens appear only as the camera approaches, so the hero stays clean.
      s.g.visible = camera.position.z - s.g.position.z < (innerWidth < 700 ? 30 : 24) && camera.position.z > s.g.position.z + 1;
    });

    // Play only the video on screen.
    const idx = updateActive();
    if (idx !== activeIdx) {
      activeIdx = idx;
      screens.forEach((s, i) => {
        if (!s.video) return;
        if (i === idx) {
          s.video.play().then(() => { s.screen.material.map = s.tex; s.screen.material.needsUpdate = true; }).catch(() => {});
        } else s.video.pause();
      });
    }

    // Pointer cursor over a clickable screen.
    if (ndc.x > -2) {
      ray.setFromCamera(ndc, camera);
      const over = ray.intersectObjects(screenMeshes)[0];
      document.body.style.cursor = over && over.distance < 30 ? 'pointer' : '';
    }
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

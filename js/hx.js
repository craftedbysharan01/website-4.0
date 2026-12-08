// Platform overview hero: five metal layers that start as one Revolte block and unveil on scroll.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const sec = document.querySelector('.hx');
if (sec) init();

function init() {
  const cv = sec.querySelector('.hx-cv');
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' });
  } catch (e) { sec.classList.add('hx-nogl'); return; }
  sec.classList.add('hx-gl');
  const BG = 0x0e0e0f;
  renderer.setClearColor(BG, 1);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(BG);
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture;
  scene.environmentIntensity = 0.38;

  const key = new THREE.DirectionalLight(0xffffff, 1.4); key.position.set(-4, 7, 3); scene.add(key);
  const rim = new THREE.DirectionalLight(0xdfe6f0, 1.2); rim.position.set(3, 2, -5); scene.add(rim);
  const fill = new THREE.DirectionalLight(0xffffff, 0.5); fill.position.set(5, 1, 5); scene.add(fill);

  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 100);

  // ---------- geometry helpers ----------
  const rr = (x, y, w, h, r) => { // centred rounded rect
    const s = new THREE.Shape(), a = x - w / 2, b = y - h / 2;
    s.moveTo(a + r, b); s.lineTo(a + w - r, b); s.quadraticCurveTo(a + w, b, a + w, b + r);
    s.lineTo(a + w, b + h - r); s.quadraticCurveTo(a + w, b + h, a + w - r, b + h);
    s.lineTo(a + r, b + h); s.quadraticCurveTo(a, b + h, a, b + h - r);
    s.lineTo(a, b + r); s.quadraticCurveTo(a, b, a + r, b); return s;
  };
  const bar = (x1, y1, x2, y2, w) => {
    const dx = x2 - x1, dy = y2 - y1, l = Math.hypot(dx, dy), nx = -dy / l * w / 2, ny = dx / l * w / 2;
    const s = new THREE.Shape(); s.moveTo(x1 + nx, y1 + ny); s.lineTo(x2 + nx, y2 + ny); s.lineTo(x2 - nx, y2 - ny); s.lineTo(x1 - nx, y1 - ny); s.closePath(); return s;
  };
  const circ = (x, y, r) => { const s = new THREE.Shape(); s.absarc(x, y, r, 0, Math.PI * 2, false); return s; };
  const ring = (x, y, r, w) => { const s = circ(x, y, r); const h = new THREE.Path(); h.absarc(x, y, r - w, 0, Math.PI * 2, true); s.holes.push(h); return s; };
  const shield = (k) => { const s = new THREE.Shape(); s.moveTo(0, .56 * k); s.lineTo(.46 * k, .4 * k); s.lineTo(.46 * k, 0); s.quadraticCurveTo(.46 * k, -.42 * k, 0, -.62 * k); s.quadraticCurveTo(-.46 * k, -.42 * k, -.46 * k, 0); s.lineTo(-.46 * k, .4 * k); s.closePath(); return s; };

  // one glyph per layer, bottom (Execute) to top (Measure)
  const glyphs = [
    () => [rr(-.27, .27, .4, .4, .07), rr(.27, .27, .4, .4, .07), rr(-.27, -.27, .4, .4, .07), rr(.27, -.27, .4, .4, .07)],
    () => { const o = shield(1); const h = new THREE.Path(shield(.76).getPoints(24).reverse()); o.holes.push(h); return [o, bar(-.17, -.02, -.03, -.16, .1), bar(-.06, -.16, .2, .14, .1)]; },
    () => [ring(-.42, .32, .17, .07), ring(.42, .32, .17, .07), ring(0, -.36, .17, .07), bar(-.25, .32, .25, .32, .07), bar(-.32, .18, -.1, -.22, .07), bar(.32, .18, .1, -.22, .07)],
    () => [bar(-.5, .34, -.12, 0, .13), bar(-.12, 0, -.5, -.34, .13), rr(.26, -.36, .5, .12, .04)],
    () => [rr(-.45, -.3, .2, .32, .04), rr(-.15, -.18, .2, .56, .04), rr(.15, -.25, .2, .42, .04), rr(.45, -.02, .2, .88, .04)],
  ];

  const W = 2.5, T = 0.15, BV = 0.035, H = T + 2 * BV;
  const plateShape = rr(0, 0, W, W, 0.3);
  const plateGeo = new THREE.ExtrudeGeometry(plateShape, { depth: T, bevelEnabled: true, bevelThickness: BV, bevelSize: BV, bevelSegments: 5, curveSegments: 16 });
  plateGeo.rotateX(-Math.PI / 2); plateGeo.translate(0, BV, 0);

  const topMat = new THREE.MeshPhysicalMaterial({ color: 0x0c0d10, metalness: 0.55, roughness: 0.34, clearcoat: 1, clearcoatRoughness: 0.05 });
  const sideMat = new THREE.MeshPhysicalMaterial({ color: 0xbfc4cc, metalness: 1, roughness: 0.3 });
  const markMat = new THREE.MeshPhysicalMaterial({ color: 0xe4e7ec, metalness: 1, roughness: 0.16, clearcoat: .6 });

  const stack = new THREE.Group(); scene.add(stack);
  const plates = [];
  glyphs.forEach((g, i) => {
    const grp = new THREE.Group();
    const tm = topMat.clone(); const m = new THREE.Mesh(plateGeo, [tm, sideMat]); grp.add(m);
    const gm = new THREE.MeshStandardMaterial({ color: 0x000000, emissive: 0xffffff, emissiveIntensity: 0, roughness: 1, metalness: 0 });
    const gg = new THREE.ExtrudeGeometry(g(), { depth: 0.01, bevelEnabled: false, curveSegments: 20 });
    gg.rotateX(-Math.PI / 2); gg.scale(1.15, 1, 1.15);
    const gl = new THREE.Mesh(gg, gm); gl.position.y = H + 0.002; gl.rotation.y = Math.PI / 4; grp.add(gl);
    stack.add(grp); plates.push({ grp, gm, tm, glow: 0, lit: 0 });
  });

  // Revolte mark, polished metal, sitting on the top plate
  const d = 'M21.69 14.86H16.61C16.44 14.86 16.35 15.07 16.48 15.19L20.16 18.43C20.21 18.49 20.29 18.52 20.38 18.53H26.28L22.38 15.12C22.18 14.95 21.95 14.87 21.68 14.86H21.69ZM22.55 7.64C22.52 7.45 22.42 7.27 22.28 7.14L17.16 2.69C16.89 2.45 16.54 2.31 16.18 2.31H2.24C2.18 2.31 2.16 2.40 2.20 2.44L7.43 7.08C7.84 7.44 8.37 7.64 8.92 7.64H16.18L4.96 18.13C4.92 18.16 4.90 18.20 4.89 18.25C4.88 18.29 4.89 18.34 4.91 18.38C4.92 18.42 4.95 18.46 4.99 18.49C5.03 18.51 5.08 18.53 5.12 18.53H12.08L22.33 8.28C22.50 8.11 22.57 7.87 22.55 7.64Z';
  const svg = new SVGLoader().parse(`<svg xmlns="http://www.w3.org/2000/svg"><path d="${d}"/></svg>`);
  const mshapes = svg.paths.flatMap(p => SVGLoader.createShapes(p));
  const mg = new THREE.ExtrudeGeometry(mshapes, { depth: 1.6, bevelEnabled: true, bevelThickness: .35, bevelSize: .3, bevelSegments: 4, curveSegments: 12 });
  mg.translate(-14.2, -10.4, 0); mg.scale(0.07, -0.07, -0.07); // centre, flip svg y (z flip keeps winding)
  mg.rotateX(-Math.PI / 2); mg.translate(0, 1.95 * 0.07, 0);
  const mark = new THREE.Mesh(mg, markMat); mark.rotation.y = Math.PI / 4; stack.add(mark);

  // ---------- post ----------
  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(512, 512), 0.42, 0.1, 1.8);
  composer.addPass(bloom);
  composer.addPass(new OutputPass());

  // ---------- layout ----------
  let vw = 1, vh = 1, mobile = false;
  function resize() {
    vw = cv.clientWidth; vh = cv.clientHeight; mobile = vw < 760;
    const dpr = Math.min(window.devicePixelRatio || 1, 1.75);
    renderer.setPixelRatio(dpr); renderer.setSize(vw, vh, false);
    composer.setPixelRatio(dpr); composer.setSize(vw, vh);
    camera.aspect = vw / vh; camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize); resize();

  // ---------- scroll state ----------
  const items = [...sec.querySelectorAll('.hx-i')], dots = [...sec.querySelectorAll('.hx-prog i')];
  const hero = sec.querySelector('.hx-hero'), head = sec.querySelector('.hx-head');
  const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ss = (a, b, v) => { const t = cl((v - a) / (b - a)); return t * t * (3 - 2 * t); };
  const lerp = (a, b, t) => a + (b - a) * t;
  const forced = () => (typeof window.__hxP === 'number' ? window.__hxP : null);
  const target = () => { const f = forced(); if (f !== null) return f; const r = sec.getBoundingClientRect(); return cl(-r.top / Math.max(1, r.height - innerHeight)); };
  let p = target();
  const mouse = { x: 0, y: 0, tx: 0, ty: 0 };
  addEventListener('pointermove', e => { mouse.tx = e.clientX / innerWidth - .5; mouse.ty = e.clientY / innerHeight - .5; }, { passive: true });

  // phase map: 0-.07 hero, .07-.16 settle, .16-.92 five layers (stack opens at the active one), .93-1 all lit
  const L0 = 0.16, L1 = 0.92, SEG = (L1 - L0) / 5;
  function layerFocus(p) {
    const f = (p - L0) / SEG; // continuous 0..5
    const i = cl(Math.floor(f), 0, 4), fr = f - Math.floor(f);
    const c = f < 0 ? 0 : f >= 5 ? 4 : i + (i < 4 ? ss(.7, 1, fr) : 0);
    return { f, i, c };
  }

  let visible = true;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }, { rootMargin: '100px' }).observe(sec);

  const lead = sec.querySelector('.hx-lead'), leadPath = lead.querySelector('path'), leadDot = lead.querySelector('circle');
  const DARK = new THREE.Color(0x0c0d10), LIT = new THREE.Color(0x3b4048);
  const dir = new THREE.Vector3(), tgt = new THREE.Vector3(), v = new THREE.Vector3(), clock = new THREE.Clock();
  function frame() {
    requestAnimationFrame(frame);
    const tp = target();
    p = forced() !== null ? tp : lerp(p, tp, 0.09);
    mouse.x = lerp(mouse.x, mouse.tx, .05); mouse.y = lerp(mouse.y, mouse.ty, .05);
    if (!visible) return;
    const t = clock.getElapsedTime();

    const settle = ss(0.05, L0, p), end = ss(0.93, 0.99, p);
    const { f, i: fi, c } = layerFocus(p);
    const inLayers = p >= L0 - .015 && p < L1 + .01;
    const open = settle * (1 - end); // how far the stack opens at the active layer

    // base spacing: a tight block in the hero, small even gaps after; the active layer pulls the stack apart
    const g0 = lerp(0.012, 0.07, settle) + end * 0.3;
    const OPEN_B = (mobile ? .6 : .8) * open, OPEN_A = (mobile ? .9 : 1.25) * open;
    const yOf = j => j * (H + g0) + OPEN_B * cl(j - c + 1) + OPEN_A * cl(j - c);
    plates.forEach((pl, j) => {
      pl.grp.position.y = yOf(j);
      const on = cl(1 - Math.abs(j - c)) * settle * (1 - end); // 1 at the active layer
      pl.glow = lerp(pl.glow, settle < .05 ? 0 : lerp(lerp(.16, 3.2, on), 2.2, end), .12);
      pl.gm.emissiveIntensity = pl.glow;
      pl.lit = lerp(pl.lit, Math.max(on, end * .5), .12);
      pl.tm.color.copy(DARK).lerp(LIT, pl.lit);
      pl.grp.position.x = pl.grp.position.z = on * 0.06; // active plate slides a touch toward you
    });
    mark.position.y = yOf(5) - g0 + .02;

    // camera: the whole tower stays in view; it only drifts a little toward the active layer
    const towerH = yOf(5) + .25;
    const k = mobile ? Math.max(1, .69 / camera.aspect) : Math.max(1, 1.8 / camera.aspect);
    const heroTy = towerH * .5 + (mobile ? 4.6 : 2.7), heroD = 15 * k;
    const layTy = lerp(towerH * .5, yOf(c) + H * .5, .22) - (mobile ? 1.1 : 0), layD = (mobile ? 14.5 : 11.2) * k;
    const ty = lerp(heroTy, layTy, settle), dist = lerp(heroD, layD, settle) * lerp(1, 1.08, end);
    const az = Math.PI / 4 + mouse.x * .1 + Math.sin(t * .25) * .025, el = lerp(.5, .4, settle) - mouse.y * .04;
    dir.set(Math.cos(el) * Math.sin(az), Math.sin(el), Math.cos(el) * Math.cos(az));
    tgt.set(0, ty, 0);
    camera.position.copy(tgt).addScaledVector(dir, dist); camera.lookAt(tgt);

    composer.render();

    // ---------- overlay ----------
    const hv = 1 - ss(0.02, 0.08, p);
    hero.style.opacity = hv; hero.style.transform = `translate3d(-50%,${(1 - hv) * -40}px,0)`; hero.style.visibility = hv < .01 ? 'hidden' : '';
    const hd = ss(0.09, 0.15, p);
    head.style.opacity = hd; head.style.visibility = hd < .01 ? 'hidden' : '';

    // leader line from the active plate's right corner to its label
    const ai = Math.round(c);
    v.set(W / 2 - .3, yOf(ai) + H * .5, -W / 2 + .3).applyMatrix4(stack.matrixWorld).project(camera);
    const sx = (v.x * .5 + .5) * vw, sy = (-v.y * .5 + .5) * vh;
    sec.style.setProperty('--ly', `${sy}px`);
    const lx2 = mobile ? sx : Math.max(sx + 120, vw - Math.min(380, vw * .26) - Math.max(24, vw * .06) - 24);
    const lo = inLayers ? ss(-.02, .14, f - Math.floor(f) + (f >= 5 ? 1 : 0)) * (1 - ss(.82, .98, f - Math.floor(f))) : 0;
    const len = Math.max(0, lx2 - sx - 28);
    leadPath.setAttribute('d', `M${sx + 6} ${sy} l22 22 h${len * lo}`);
    leadDot.setAttribute('cx', sx + 6); leadDot.setAttribute('cy', sy);
    lead.style.opacity = mobile ? 0 : lo;
    items.forEach((el, i) => {
      const local = f - i;
      const o = inLayers ? ss(-.02, .14, local) * (1 - ss(.82, .98, local)) : 0;
      el.style.opacity = o; el.style.visibility = o < .01 ? 'hidden' : '';
      el.style.setProperty('--y', `${(1 - o) * (local < .5 ? 16 : -16)}px`);
      el.style.setProperty('--lx', `${lx2}px`);
      el.classList.toggle('on', o > .5);
    });
    dots.forEach((dd, i) => dd.classList.toggle('on', inLayers ? i <= fi : end > .5));
    sec.style.setProperty('--prog', inLayers || end > 0 ? 1 : 0);
  }
  frame();
}

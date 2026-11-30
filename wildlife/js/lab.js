import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const SPEC = await fetch('wildlife/species-spec.json').then(r => r.json());
const META = await fetch('wildlife/glb/metadata.json').then(r => r.json());
const ORDER = ['bald_eagle', 'common_loon', 'black_capped_chickadee', 'sockeye_salmon', 'moose'];

const stage = document.getElementById('stage');
const hud = document.getElementById('hud');
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setClearColor(0xc8d0c2, 1);
renderer.outputColorSpace = THREE.SRGBColorSpace;
stage.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xc8d0c2);
const camera = new THREE.PerspectiveCamera(40, 1, 0.01, 80);
scene.add(new THREE.HemisphereLight(0xeaf2ff, 0x6b5c40, 2.0));
const sun = new THREE.DirectionalLight(0xfff3dc, 2.2);
sun.position.set(2.2, 4.0, 1.6);
scene.add(sun);
const fill = new THREE.DirectionalLight(0xdde8ff, 0.6);
fill.position.set(-2, 1.5, -1);
scene.add(fill);

const ground = new THREE.Mesh(
  new THREE.CircleGeometry(8, 48),
  new THREE.MeshLambertMaterial({ color: 0xb8c2a8 })
);
ground.rotation.x = -Math.PI / 2;
ground.position.y = 0;
scene.add(ground);
const grid = new THREE.GridHelper(4, 8, 0x8a9178, 0x9aa286);
grid.position.y = 0.002;
scene.add(grid);

const root = new THREE.Group();
scene.add(root);

const loader = new GLTFLoader();
const animals = {};
let current = ORDER[0];
let mode = 'framed'; // or 'real'
let spin = true;
let showLod = false;
let cycle = 'rest';
let t0 = performance.now();

function flatify(rootObj) {
  rootObj.traverse(o => {
    if (!o.isMesh) return;
    const mats = Array.isArray(o.material) ? o.material : [o.material];
    const next = mats.map(m => {
      const nm = new THREE.MeshLambertMaterial({
        vertexColors: true,
        flatShading: true,
        color: 0xffffff,
        side: THREE.DoubleSide,
      });
      if (m && m.map) nm.map = m.map;
      return nm;
    });
    o.material = Array.isArray(o.material) ? next : next[0];
    o.castShadow = false;
    o.receiveShadow = false;
  });
}

function collect(obj) {
  const bones = {};
  const rest = {};
  const restScale = {};
  let model = null, lod = null;
  obj.traverse(o => {
    if (o.isBone) {
      bones[o.name] = o;
      rest[o.name] = o.quaternion.clone();
      restScale[o.name] = o.scale.clone();
    }
    if (o.isMesh) {
      if (/_LOD$/i.test(o.name)) lod = o;
      else if (/_MID$/i.test(o.name)) { o.visible = false; }
      else if (o.isSkinnedMesh || !model) model = o;
    }
  });
  return { bones, rest, restScale, model, lod };
}

function frameOffset(id, group) {
  // GLTF is Y-up. Blender Z-up became Y-up, Blender +Y forward became -Z.
  // Feet of perched animals should sit near y=0.
  const box = new THREE.Box3().setFromObject(group);
  return box;
}

async function loadAll() {
  for (const id of ORDER) {
    const gltf = await loader.loadAsync(`wildlife/glb/${id}.glb`);
    const g = gltf.scene;
    flatify(g);
    const bits = collect(g);
    if (bits.lod) bits.lod.visible = false;
    // normalize: sit on y=0, face the camera (-Z in Three, which is already Blender +Y after export? )
    g.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(g);
    const min = box.min.clone();
    // lift so the lowest point is at 0 (or leave swimmers slightly up)
    if (id === 'sockeye_salmon' || id === 'common_loon') {
      const mid = box.getCenter(new THREE.Vector3());
      g.position.y -= mid.y;
    } else {
      g.position.y -= min.y;
    }
    g.updateMatrixWorld(true);
    g.visible = false;
    root.add(g);
    const box2 = new THREE.Box3().setFromObject(g);
    animals[id] = { group: g, ...bits, box: box2, spec: SPEC.species[id], meta: META.species[id] };
  }
}

function setAnimal(id) {
  current = id;
  for (const k of ORDER) animals[k].group.visible = (k === id);
  const a = animals[id];
  applyLod();
  const sp = a.spec;
  cycle = (sp.animations && sp.animations[0]) || 'rest';
  renderPanel(sp, a.meta);
  renderSil(sp);
  document.querySelectorAll('nav .card').forEach(c => c.classList.toggle('on', c.dataset.id === id));
  layoutAnimButtons(sp);
  fitCamera();
}

function applyLod() {
  const a = animals[current];
  if (a.model) a.model.visible = !showLod;
  if (a.lod) a.lod.visible = showLod;
}

function extentOf(a) {
  const box = new THREE.Box3().setFromObject(a.group);
  const size = box.getSize(new THREE.Vector3());
  const center = box.getCenter(new THREE.Vector3());
  return { box, size, center };
}

function fitCamera() {
  const a = animals[current];
  const { size, center } = extentOf(a);
  if (mode === 'framed') {
    const span = Math.max(size.x, size.y, size.z, 0.05);
    const dist = span * 2.15;
    camera.position.set(center.x + dist * 0.55, center.y + dist * 0.28, center.z + dist * 0.85);
    camera.near = Math.max(0.01, span / 80);
    camera.far = Math.max(40, span * 20);
    camera.lookAt(center);
    camera.userData.look = center.clone();
    camera.userData.radius = dist;
    camera.userData.elev = 0.28;
  } else {
    // real scale: a comfortable viewing distance based on the animal
    const span = Math.max(size.x, size.y, size.z, 0.05);
    const dist = Math.max(1.2, span * 2.0);
    const eyeY = Math.max(1.6, center.y + span * 0.15);
    camera.position.set(center.x + dist * 0.4, eyeY, center.z + dist * 0.9);
    camera.near = 0.05;
    camera.far = 80;
    camera.lookAt(center);
    camera.userData.look = center.clone();
    camera.userData.radius = dist;
    camera.userData.elev = (eyeY - center.y) / dist;
  }
  camera.updateProjectionMatrix();
}

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / Math.max(1, h);
  camera.updateProjectionMatrix();
}
window.addEventListener('resize', resize);

// ---------- procedural animation ----------
function resetPose(a) {
  for (const name of Object.keys(a.bones)) {
    a.bones[name].quaternion.copy(a.rest[name]);
    if (a.restScale && a.restScale[name]) a.bones[name].scale.copy(a.restScale[name]);
  }
}

function addLocalX(bone, rest, ang) {
  if (!bone || !rest) return;
  const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), ang);
  bone.quaternion.copy(rest).multiply(q);
}
function addLocalZ(bone, rest, ang) {
  if (!bone || !rest) return;
  const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), ang);
  bone.quaternion.copy(rest).multiply(q);
}
function addLocalEuler(bone, rest, x, y, z) {
  if (!bone || !rest) return;
  const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'XYZ'));
  bone.quaternion.copy(rest).multiply(q);
}

function animate(a, name, t) {
  resetPose(a);
  if (name === 'rest' || name === 'stand') return;
  const B = a.bones, R = a.rest;
  const hz = a.spec.wingbeatHz || a.spec.tailBeatHz || a.spec.walkCycleHz || 1;
  const type = a.spec.bodyType;

  if (type === 'raptor' || type === 'waterfowl' || type === 'songbird') {
    const flap = (amp, freq) => {
      const s = Math.sin(t * freq * Math.PI * 2);
      // flap around the bone's local Z or X; raptor wings extend along ±X in model space, which after glTF is ±X still (X is preserved)
      for (const side of ['L', 'R']) {
        const sign = side === 'L' ? 1 : -1;
        addLocalZ(B[`Wing.${side}.Upper`], R[`Wing.${side}.Upper`], s * amp * sign);
        addLocalZ(B[`Wing.${side}.Fore`], R[`Wing.${side}.Fore`], s * amp * 0.6 * sign);
        addLocalZ(B[`Wing.${side}.Hand`], R[`Wing.${side}.Hand`], s * amp * 0.35 * sign);
      }
    };
    if (name === 'flap' || name === 'bound') flap(0.55, hz);
    else if (name === 'glide') {
      for (const side of ['L', 'R']) {
        const sign = side === 'L' ? 1 : -1;
        addLocalZ(B[`Wing.${side}.Upper`], R[`Wing.${side}.Upper`], 0.08 * sign);
      }
    } else if (name === 'takeoff') {
      const k = Math.min(1, t % 2);
      flap(0.7 * k, hz);
      if (B.Body && R.Body) addLocalX(B.Body, R.Body, -0.15 * Math.sin(k * Math.PI));
    } else if (name === 'perch') {
      // Z-fold: humerus back, forearm reversed, primaries over the tail
      if (B.Body && R.Body) addLocalX(B.Body, R.Body, type === 'raptor' ? 1.152 : 0.22);  // 66° from horizontal
      if (B.Neck && R.Neck) addLocalX(B.Neck, R.Neck, type === 'raptor' ? -0.55 : -0.08);
      if (B.Head && R.Head) addLocalX(B.Head, R.Head, type === 'raptor' ? -0.38 : -0.06);
      if (B.Tail && R.Tail) addLocalX(B.Tail, R.Tail, type === 'raptor' ? 0.08 : 0.10);
      const song = type === 'songbird';
      for (const side of ['L', 'R']) {
        const sign = side === 'L' ? 1 : -1;
        const u = song ? 1.55 : 1.40, f = song ? 2.85 : 2.50, h = song ? 2.70 : 2.40;
        const d = song ? 0.55 : 0.20;
        // local X drop is unsigned so both wings tuck the same way
        addLocalEuler(B[`Wing.${side}.Upper`], R[`Wing.${side}.Upper`], d, 0, u * sign);
        addLocalEuler(B[`Wing.${side}.Fore`], R[`Wing.${side}.Fore`], 0.10, 0, f * sign);
        addLocalEuler(B[`Wing.${side}.Hand`], R[`Wing.${side}.Hand`], 0.08, 0, h * sign);
        if (song) {
          const boneU = B[`Wing.${side}.Upper`], boneF = B[`Wing.${side}.Fore`], boneH = B[`Wing.${side}.Hand`];
          if (boneU) boneU.scale.set(0.90, 0.70, 0.58);
          if (boneF) boneF.scale.set(0.90, 0.70, 0.58);
          if (boneH) boneH.scale.set(0.90, 0.70, 0.58);
        }
      }
      if (type === 'raptor') {
        const pitch = 1.152;
        for (const side of ['L', 'R']) {
          addLocalEuler(B[`Leg.${side}.Thigh`], R[`Leg.${side}.Thigh`], -pitch + 0.20, 0, 0);
          addLocalEuler(B[`Leg.${side}.Shin`], R[`Leg.${side}.Shin`], 0.40, 0, 0);
          addLocalEuler(B[`Leg.${side}.Foot`], R[`Leg.${side}.Foot`], 0.55, 0, 0);
        }
      }
    } else if (name === 'swim' || name === 'dive') {
      const s = Math.sin(t * 1.6 * Math.PI * 2);
      if (B.Body && R.Body) addLocalX(B.Body, R.Body, s * 0.04);
      for (const side of ['L', 'R']) {
        const sign = side === 'L' ? 1 : -1;
        // wings stay folded and scaled down along the flanks while swimming
        addLocalEuler(B[`Wing.${side}.Upper`], R[`Wing.${side}.Upper`], 0.85, 0, 1.45 * sign);
        addLocalEuler(B[`Wing.${side}.Fore`], R[`Wing.${side}.Fore`], 0.10, 0, 2.95 * sign);
        addLocalEuler(B[`Wing.${side}.Hand`], R[`Wing.${side}.Hand`], 0.08, 0, 2.75 * sign);
        for (const bn of [`Wing.${side}.Upper`, `Wing.${side}.Fore`, `Wing.${side}.Hand`]) {
          if (B[bn]) B[bn].scale.set(0.20, 0.14, 0.12);
        }
        addLocalX(B[`Leg.${side}.Foot`], R[`Leg.${side}.Foot`], s * 0.5 * sign);
      }
      if (name === 'dive') flap(0.15, 2);
    }
  } else if (type === 'fish') {
    const freq = a.spec.tailBeatHz || 3.2;
    const wave = (bone, rest, phase, amp) => {
      if (!bone || !rest) return;
      addLocalZ(bone, rest, Math.sin(t * freq * Math.PI * 2 + phase) * amp);
    };
    if (name === 'jump') {
      const k = 0.5 + 0.5 * Math.sin(t * 2);
      if (a.group) a.group.userData.hop = Math.sin(Math.min(1, (t % 1.6) / 0.8) * Math.PI) * 0.25;
      wave(B.Spine1, R.Spine1, 0, 0.12);
      wave(B.Spine2, R.Spine2, 0.8, 0.2);
      wave(B.Caudal, R.Caudal, 1.4, 0.35);
    } else {
      a.group.userData.hop = 0;
      const amp = name === 'school' ? 0.18 : 0.14;
      wave(B.Spine1, R.Spine1, 0, amp * 0.5);
      wave(B.Spine2, R.Spine2, 0.7, amp * 0.85);
      wave(B.Spine3, R.Spine3, 1.2, amp);
      wave(B.Caudal, R.Caudal, 1.6, amp * 1.4);
      wave(B['Pectoral.L'], R['Pectoral.L'], 0.3, 0.25);
      wave(B['Pectoral.R'], R['Pectoral.R'], 0.3 + Math.PI, 0.25);
    }
  } else if (type === 'cervid') {
    const gaitHz = name === 'run' ? a.spec.runCycleHz : name === 'trot' ? a.spec.trotCycleHz : a.spec.walkCycleHz;
    if (name === 'graze') {
      addLocalX(B.Neck, R.Neck, 0.7);
      addLocalX(B.Head, R.Head, 0.35);
    } else if (name === 'alert') {
      addLocalX(B.Neck, R.Neck, -0.25);
      addLocalX(B.Head, R.Head, -0.1);
      addLocalZ(B['Ear.L'], R['Ear.L'], 0.2);
      addLocalZ(B['Ear.R'], R['Ear.R'], -0.2);
    } else if (name === 'walk' || name === 'trot' || name === 'run') {
      const s = t * gaitHz * Math.PI * 2;
      const amp = name === 'run' ? 0.55 : name === 'trot' ? 0.4 : 0.3;
      // diagonal gait: FL+HR together, FR+HL together
      const a1 = Math.sin(s) * amp, a2 = Math.sin(s + Math.PI) * amp;
      addLocalX(B['Shoulder.L'], R['Shoulder.L'], a1);
      addLocalX(B['Forearm.L'], R['Forearm.L'], -a1 * 0.6);
      addLocalX(B['Shoulder.R'], R['Shoulder.R'], a2);
      addLocalX(B['Forearm.R'], R['Forearm.R'], -a2 * 0.6);
      addLocalX(B['Thigh.L'], R['Thigh.L'], a2);
      addLocalX(B['Calf.L'], R['Calf.L'], -a2 * 0.6);
      addLocalX(B['Thigh.R'], R['Thigh.R'], a1);
      addLocalX(B['Calf.R'], R['Calf.R'], -a1 * 0.6);
      addLocalX(B.Spine, R.Spine, Math.sin(s) * amp * 0.08);
    }
  }
}

function renderPanel(sp, meta) {
  document.getElementById('name').textContent = sp.common;
  document.getElementById('sci').textContent = sp.scientific;
  const acc = meta.accuracy || {};
  const rows = [];
  rows.push(`<b>Body type</b> ${sp.bodyType}`);
  rows.push(`<b>Form</b> ${sp.form}`);
  if (sp.length) rows.push(`<b>Length</b> ${(sp.length * 100).toFixed(0)} cm` +
    (acc.lengthY ? ` <span style="color:#5c5348">(model ${(acc.lengthY.measured * 100).toFixed(0)} cm)</span>` : ''));
  if (sp.wingspan) rows.push(`<b>Wingspan</b> ${(sp.wingspan * 100).toFixed(0)} cm` +
    (acc.wingspanX ? ` <span style="color:#5c5348">(model ${(acc.wingspanX.measured * 100).toFixed(0)} cm)</span>` : ''));
  if (sp.shoulderHeight) {
    rows.push(`<b>Shoulder</b> ${sp.shoulderHeight.toFixed(2)} m`);
    rows.push(`<b>Nose–rump</b> ${sp.noseToRump.toFixed(2)} m` +
      (acc.noseToRumpY ? ` <span style="color:#5c5348">(model ${acc.noseToRumpY.measured.toFixed(2)} m)</span>` : ''));
    rows.push(`<b>Antler spread</b> ${(sp.antlerSpread * 100).toFixed(0)} cm`);
  }
  if (sp.bodyDepth) rows.push(`<b>Hump depth</b> ${(sp.bodyDepth * 100).toFixed(0)} cm${sp.bodyDepthEstimated ? ' (estimated)' : ''}`);
  if (sp.weightKg < 1) rows.push(`<b>Mass</b> ${(sp.weightKg * 1000).toFixed(0)} g`);
  else if (sp.weightKg) rows.push(`<b>Mass</b> ${sp.weightKg.toFixed(1)} kg`);
  if (sp.wingbeatHz) rows.push(`<b>Wingbeat</b> ${sp.wingbeatHz} Hz`);
  if (sp.tailBeatHz) rows.push(`<b>Tail-beat</b> ${sp.tailBeatHz} Hz`);
  rows.push(`<b>Triangles</b> ${meta.triCount} &nbsp;·&nbsp; <b>LOD</b> ${meta.lodTriCount || '—'} &nbsp;·&nbsp; GLB ${(meta.glbBytes / 1024).toFixed(0)} KB`);
  document.getElementById('meta').innerHTML = rows.join('<br>');
  document.getElementById('habitat').textContent = sp.habitat;
  document.getElementById('activity').textContent = sp.activity;
  document.getElementById('sources').textContent = (sp.sources || []).join(' ');
}

function layoutAnimButtons(sp) {
  const hold = document.getElementById('anims');
  const list = ['rest', ...(sp.animations || [])];
  hold.innerHTML = '';
  for (const name of list) {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = name;
    b.dataset.cycle = name;
    if (name === cycle) b.classList.add('on');
    b.addEventListener('click', () => {
      cycle = name;
      hold.querySelectorAll('button').forEach(x => x.classList.toggle('on', x.dataset.cycle === cycle));
    });
    hold.appendChild(b);
  }
}

function renderSil(sp) {
  const c = document.getElementById('sil');
  const ctx = c.getContext('2d');
  const w = c.width, h = c.height;
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = '#e8e2d4';
  ctx.fillRect(0, 0, w, h);
  ctx.strokeStyle = '#8a7a62';
  ctx.lineWidth = 2;
  // a simple length bar and a side-view schematic using the same numbers
  const L = sp.noseToRump || sp.length;
  const pad = 40;
  const scale = (w - pad * 2) / L;
  const y0 = h * 0.72;
  ctx.beginPath();
  ctx.moveTo(pad, y0 + 28);
  ctx.lineTo(pad + L * scale, y0 + 28);
  ctx.stroke();
  ctx.fillStyle = '#5c5348';
  ctx.font = '16px ui-sans-serif, system-ui, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText((L >= 1 ? L.toFixed(2) + ' m' : (L * 100).toFixed(0) + ' cm') + '  (sheet length)', w / 2, y0 + 52);
  // very light body ellipse at mid-length
  ctx.save();
  ctx.translate(pad + L * scale * 0.5, y0);
  ctx.scale(1, -1);
  ctx.fillStyle = '#6a542c';
  ctx.globalAlpha = 0.85;
  const p = sp.parts;
  const bodyL = p.body || L * 0.5;
  const bodyD = p.bodyDepth || p.chestDepth || p.humpHeight || 0.2;
  ctx.beginPath();
  ctx.ellipse(0, (sp.shoulderHeight ? sp.shoulderHeight * 0.4 : bodyD * 0.6) * scale, (bodyL * 0.5) * scale, (bodyD * 0.5) * scale, 0, 0, Math.PI * 2);
  ctx.fill();
  if (sp.wingspan) {
    ctx.globalAlpha = 0.35;
    ctx.fillRect(-sp.wingspan * 0.5 * scale, (bodyD * 0.7) * scale, sp.wingspan * scale, 6);
  }
  if (sp.antlerSpread) {
    ctx.globalAlpha = 0.45;
    ctx.fillRect(-sp.antlerSpread * 0.5 * scale, (sp.shoulderHeight - 0.1) * scale, sp.antlerSpread * scale, 8);
  }
  ctx.restore();
}

// nav cards
const nav = document.getElementById('nav');
for (const id of ORDER) {
  const sp = SPEC.species[id];
  const b = document.createElement('button');
  b.className = 'card';
  b.dataset.id = id;
  b.innerHTML = `${sp.common}<small>${sp.scientific}</small>`;
  b.addEventListener('click', () => setAnimal(id));
  nav.appendChild(b);
}

document.getElementById('btn-framed').addEventListener('click', () => { mode = 'framed'; syncBtns(); fitCamera(); });
document.getElementById('btn-real').addEventListener('click', () => { mode = 'real'; syncBtns(); fitCamera(); });
document.getElementById('btn-spin').addEventListener('click', ev => { spin = !spin; ev.currentTarget.classList.toggle('on', spin); });
document.getElementById('btn-lod').addEventListener('click', ev => { showLod = !showLod; ev.currentTarget.classList.toggle('on', showLod); applyLod(); });
function syncBtns() {
  document.getElementById('btn-framed').classList.toggle('on', mode === 'framed');
  document.getElementById('btn-real').classList.toggle('on', mode === 'real');
}

// drag to orbit
let dragging = false, lastX = 0;
stage.addEventListener('pointerdown', e => { dragging = true; lastX = e.clientX; stage.setPointerCapture(e.pointerId); });
stage.addEventListener('pointerup', () => { dragging = false; });
stage.addEventListener('pointermove', e => {
  if (!dragging) return;
  const dx = (e.clientX - lastX) * 0.005;
  lastX = e.clientX;
  const look = camera.userData.look || new THREE.Vector3();
  const off = camera.position.clone().sub(look);
  const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -dx);
  off.applyQuaternion(q);
  camera.position.copy(look).add(off);
  camera.lookAt(look);
});

await loadAll();
resize();
setAnimal(ORDER[0]);

let yaw = 0;
function tick(now) {
  const t = (now - t0) / 1000;
  const a = animals[current];
  if (a) {
    animate(a, cycle, t);
    const hop = a.group.userData.hop || 0;
    // hop is applied on top of the sit-on-ground position; store base
    if (a.group.userData.baseY === undefined) a.group.userData.baseY = a.group.position.y;
    a.group.position.y = a.group.userData.baseY + hop;
    if (spin && !dragging) {
      yaw += 0.25 * (1 / 60);
      const look = camera.userData.look || new THREE.Vector3();
      const r = camera.userData.radius || 2;
      const elev = camera.userData.elev || 0.25;
      camera.position.set(look.x + Math.sin(yaw) * r, look.y + elev * r, look.z + Math.cos(yaw) * r);
      camera.lookAt(look);
    }
    const { size } = extentOf(a);
    hud.textContent = `${a.spec.common}  ·  ${cycle}  ·  ${mode === 'real' ? '1:1 metres' : 'framed'}  ·  bbox ${size.x.toFixed(2)} × ${size.y.toFixed(2)} × ${size.z.toFixed(2)} m`;
  }
  renderer.render(scene, camera);
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);

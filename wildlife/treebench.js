// Standalone VR / desktop tree frame-rate bench (branch tree-bench only).
// Set A: current wildlife 3D trees (v1.31.117 LOD bands, far cards).
// Set B: Synty POLYGON Nature L0/L1/L2 with alpha-tested leaf cards, same placements.
// Set C: Synty plus a cheap far-leaf brightening and softer cutout.
// Same seed and positions in every set. Does not change index.html.

import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { VRButton } from 'three/addons/webxr/VRButton.js';

const SPECIES = ['conifer', 'conifer2', 'birch', 'snag'];
const UNIT_H = [10.5, 10.5, 9.1208, 10.0];
const SIZE_M = [
  [4.573, 4.554, 10.5],
  [5.504, 5.549, 10.5],
  [3.989, 3.660, 9.121],
  [2.276, 1.908, 10.0],
];
const CENTER_Y = [5.262, 5.270, 4.500, 4.996];
const N_LOD = 5;
const COLS = 16, ROWS = 5, N_YAW = 8, N_VIEWS = 17;
const HYST = 12;
const NEAR0 = [68, 92];
const BASE_OUT = [NEAR0, [100, 135], [150, 195], [210, 265], [285, 370]];
const JIT = 0.12;
const JIT_GLSL = 'd *= 1.0 + ' + JIT.toFixed(3) + ' * (2.0 * fract(aKeep * 97.0 + 0.37) - 1.0);';
const NEAR_A = 70, NEAR_B = 150;
const PATCH = 400;
const INNER_R = 100;
const INNER_N = 500;
const SETS = ['current', 'synty', 'synty-fix'];
const SET_LABEL = ['A  current wildlife', 'B  Synty', 'C  Synty far-leaf fix'];
const MODES = ['stand', 'walk', 'fly'];
const MODE_LABEL = ['stand in the forest', 'walk  1.5 m/s', 'fly  30 m/s at 40 m AGL'];
const WALK_SPEED = 1.5;
const FLY_SPEED = 30;
const FLY_AGL = 40;
const WALK_RX = 48, WALK_RZ = 36;
const FLY_RX = 130, FLY_RZ = 110;
const EYE = 1.7;

// Synty models used for each wildlife species (birch -> birch, spruce -> pines).
const SYN_MAP = [
  ['SM_Tree_Pine_Large_01', 'SM_Tree_Pine_01'],
  ['SM_Tree_Pine_02', 'SM_Tree_PolyPine_01'],
  ['SM_Tree_Birch_02', 'SM_Tree_Birch_04'],
  ['SM_Tree_Dead_01', 'SM_Tree_Pine_Dead_01'],
];

const errs = [];
function hookErr(msg) { errs.push(String(msg)); console.error(msg); }
addEventListener('error', e => hookErr((e.message || e) + (e.filename ? ' @' + e.filename + ':' + e.lineno : '')));
addEventListener('unhandledrejection', e => hookErr('promise: ' + (e.reason && (e.reason.message || e.reason))));

function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
function hash01(x, z) { const h = Math.sin(x * 12.9898 + z * 78.233) * 43758.5453; return h - Math.floor(h); }
function hashK(x, z, k) { const h = Math.sin(x * 12.9898 + z * 78.233 + k * 47.391) * 43758.5453; return h - Math.floor(h); }
function jitF(keep) { const u = keep * 97 + 0.37; return 1 + JIT * (2 * (u - Math.floor(u)) - 1); }

function mulberry(seed) {
  let s = seed >>> 0 || 1;
  return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}

function makePlacements() {
  const density = INNER_N / (Math.PI * INNER_R * INNER_R);
  const nTarget = Math.round(density * PATCH * PATCH);
  const cols = Math.ceil(Math.sqrt(nTarget));
  const cell = PATCH / cols;
  const rec = [];
  for (let gx = 0; gx < cols; gx++) {
    for (let gz = 0; gz < cols; gz++) {
      const u = hash01(gx + 0.31, gz + 2.7), v = hash01(gx + 19.1, gz + 37.4);
      const x = (gx + 0.08 + 0.84 * u) * cell - PATCH * 0.5;
      const z = (gz + 0.08 + 0.84 * v) * cell - PATCH * 0.5;
      if (Math.abs(x) > PATCH * 0.5 || Math.abs(z) > PATCH * 0.5) continue;
      const k = hash01(x, z);
      let sp;
      if (k < 0.04) sp = 3;
      else if (k < 0.52) sp = 2;
      else if (k < 0.76) sp = 0;
      else sp = 1;
      const j = 0.90 + hashK(x, z, 4) * 0.22;
      const hWorld = ([14.5, 16.0, 12.5, 8.5][sp]) * j;
      const sm = SIZE_M[sp];
      const sy = hWorld / sm[2];
      const wx = (sp === 3) ? sy : (sm[0] * sy / sm[2]) * (0.85 + hashK(x, z, 5) * 0.3) * (hWorld / sm[2]) / (sy || 1);
      // Keep proportions: leafy trees stretch a little in XZ, snags stay uniform.
      const scY = sy;
      const scX = sp === 3 ? sy : sy * (0.92 + hashK(x, z, 6) * 0.16);
      const scZ = sp === 3 ? sy : sy * (0.92 + hashK(x, z, 7) * 0.16);
      rec.push({
        x, y: 0, z,
        yaw: hashK(x, z, 1) * Math.PI * 2,
        leanA: hashK(x, z, 2) * Math.PI * 2,
        lean: hashK(x, z, 3) * 0.07,
        scX, scY, scZ,
        midY: CENTER_Y[sp] * scY,
        sp,
        keep: hash01(x + 0.2, z - 0.1),
        varI: hashK(x, z, 8) < 0.5 ? 0 : 1,
      });
    }
  }
  return rec;
}

function writeTRS(arr, i, x, y, z, yaw, sx, sy, sz, leanA, lean) {
  const cy = Math.cos(yaw), syw = Math.sin(yaw);
  let r00 = cy, r01 = 0, r02 = syw;
  let r10 = 0, r11 = 1, r12 = 0;
  let r20 = -syw, r21 = 0, r22 = cy;
  if (lean && Math.abs(lean) > 1e-6) {
    const ax = Math.cos(leanA || 0), az = Math.sin(leanA || 0);
    const cl = Math.cos(lean), sl = Math.sin(lean), ic = 1 - cl;
    const l00 = cl + ax * ax * ic, l01 = -az * sl, l02 = ax * az * ic;
    const l10 = az * sl, l11 = cl, l12 = -ax * sl;
    const l20 = ax * az * ic, l21 = ax * sl, l22 = cl + az * az * ic;
    const n00 = l00 * r00 + l01 * r10 + l02 * r20;
    const n01 = l00 * r01 + l01 * r11 + l02 * r21;
    const n02 = l00 * r02 + l01 * r12 + l02 * r22;
    const n10 = l10 * r00 + l11 * r10 + l12 * r20;
    const n11 = l10 * r01 + l11 * r11 + l12 * r21;
    const n12 = l10 * r02 + l11 * r12 + l12 * r22;
    const n20 = l20 * r00 + l21 * r10 + l22 * r20;
    const n21 = l20 * r01 + l21 * r11 + l22 * r21;
    const n22 = l20 * r02 + l21 * r12 + l22 * r22;
    r00 = n00; r01 = n01; r02 = n02;
    r10 = n10; r11 = n11; r12 = n12;
    r20 = n20; r21 = n21; r22 = n22;
  }
  const o = i * 16;
  arr[o] = r00 * sx; arr[o + 1] = r10 * sx; arr[o + 2] = r20 * sx; arr[o + 3] = 0;
  arr[o + 4] = r01 * sy; arr[o + 5] = r11 * sy; arr[o + 6] = r21 * sy; arr[o + 7] = 0;
  arr[o + 8] = r02 * sz; arr[o + 9] = r12 * sz; arr[o + 10] = r22 * sz; arr[o + 11] = 0;
  arr[o + 12] = x; arr[o + 13] = y; arr[o + 14] = z; arr[o + 15] = 1;
}

function scaledBands(agl) {
  const u = clamp((agl - 15) / 260, 0, 1);
  const wS = 1 + 0.40 * u, midS = 1 - 0.22 * u, sc = 1;
  const bands = BASE_OUT.map(([a, b], l) => {
    const mid = 0.5 * (a + b) * (l ? midS : 1) * sc;
    const w = (b - a) * (l ? wS : 1) * sc;
    return { outS: Math.max(8, mid - 0.5 * w), outE: mid + 0.5 * w };
  });
  for (let l = 1; l < 5; l++) {
    if (bands[l].outS < bands[l - 1].outE) bands[l].outS = bands[l - 1].outE;
    if (bands[l].outE < bands[l].outS + 6) bands[l].outE = bands[l].outS + 6;
  }
  const far = 2600;
  bands.push({ outS: far * (2200 / 2600), outE: far * (2800 / 2600) });
  return bands;
}

function lodRange(d, bands) {
  let lo = 5, hi = 0;
  for (let l = 0; l < 5; l++) if (d <= bands[l].outE + HYST) { lo = l; break; }
  for (let l = 1; l < 5; l++) if (d >= bands[l - 1].outS - HYST) hi = l;
  if (d >= bands[4].outS - HYST) hi = 5;
  return lo | (hi << 4);
}

// Synty only has L0/L1/L2. Map game LOD 0 -> L0, 1-2 -> L1, 3-4 -> L2, 5 -> card.
function synLodRange(d, bands) {
  const r = lodRange(d, bands);
  let lo = r & 15, hi = r >> 4;
  const map = l => (l >= 5 ? 3 : l >= 3 ? 2 : l >= 1 ? 1 : 0);
  lo = map(lo); hi = map(hi);
  return lo | (hi << 4);
}

function geoFrom(gltf) {
  let g = null;
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => { if (o.isMesh && !g) g = o.geometry; });
  if (!g) throw new Error('empty glb');
  if (!g.attributes.color && g.attributes.color_0) g.setAttribute('color', g.attributes.color_0);
  return g;
}

// -------------------------------------------------------------------------------- scene
const clock = new THREE.Clock();
const scene = new THREE.Scene();
scene.background = new THREE.Color(0xa9c8de);
scene.fog = new THREE.Fog(0xa9c8de, 1200, 8500);

const camera = new THREE.PerspectiveCamera(70, innerWidth / innerHeight, 0.08, 9000);
camera.position.set(0, EYE, 0);

const dolly = new THREE.Group();
dolly.position.set(0, 0, 0);
scene.add(dolly);
dolly.add(camera);

const hemi = new THREE.HemisphereLight(0xd8eaff, 0x56603a, 1.2);
scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff1dc, 2.0);
sun.position.set(300, 500, 200);
scene.add(sun);
scene.add(sun.target);

const VL = {
  vlS: { value: new THREE.Color() },
  vlG: { value: new THREE.Color() },
  vlC: { value: new THREE.Color() },
  vlD: { value: new THREE.Vector3() },
};
function vlTick() {
  const hi = hemi.intensity, si = sun.intensity;
  VL.vlS.value.copy(hemi.color).multiplyScalar(hi);
  VL.vlG.value.copy(hemi.groundColor).multiplyScalar(hi);
  VL.vlC.value.copy(sun.color).multiplyScalar(si);
  VL.vlD.value.copy(sun.position).sub(sun.target.position).normalize();
}
vlTick();

// Midday sky dome (GRADE zenith / horizon).
{
  const g = new THREE.SphereGeometry(6500, 24, 16);
  const m = new THREE.ShaderMaterial({
    side: THREE.BackSide, fog: false, depthWrite: false,
    uniforms: { uH: { value: new THREE.Color(0xa9c8de) }, uZ: { value: new THREE.Color(0x4f86cf) } },
    vertexShader: 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'varying vec3 vP; uniform vec3 uH, uZ; void main(){ float h = normalize(vP).y; gl_FragColor = vec4(mix(uH, uZ, smoothstep(-0.02, 0.65, h)), 1.0); }',
  });
  const sky = new THREE.Mesh(g, m);
  sky.frustumCulled = false;
  sky.renderOrder = -20;
  sky.name = 'SKY';
  scene.add(sky);
}

{
  const g = new THREE.CircleGeometry(700, 48);
  g.rotateX(-Math.PI / 2);
  const m = new THREE.MeshLambertMaterial({ color: 0x5a6840 });
  const ground = new THREE.Mesh(g, m);
  ground.position.y = 0;
  ground.name = 'GROUND';
  scene.add(ground);
}

// Comfort vignette (head-locked).
const vig = (() => {
  const g = new THREE.PlaneGeometry(2, 2);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthTest: false, depthWrite: false, toneMapped: false,
    uniforms: { uK: { value: 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
    fragmentShader: `varying vec2 vUv; uniform float uK;
      void main(){ vec2 p = vUv * 2.0 - 1.0; float r = length(p); float a = smoothstep(0.35, 1.15, r) * uK;
        gl_FragColor = vec4(0.0, 0.0, 0.0, a); }`,
  });
  const mesh = new THREE.Mesh(g, m);
  mesh.frustumCulled = false;
  mesh.renderOrder = 10;
  mesh.visible = false;
  scene.add(mesh);
  return { mesh, mat: m };
})();

// -------------------------------------------------------------------------------- renderer
let renderer, msaa = true;
const xrFoveation = 1;
function makeRenderer(aa) {
  const r = new THREE.WebGLRenderer({ antialias: !!aa, alpha: false, powerPreference: 'high-performance', preserveDrawingBuffer: true });
  r.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
  r.setSize(innerWidth, innerHeight);
  r.outputColorSpace = THREE.SRGBColorSpace;
  r.toneMapping = THREE.NoToneMapping;
  r.xr.enabled = true;
  r.xr.setReferenceSpaceType('local-floor');
  r.xr.setFoveation(xrFoveation);
  r.shadowMap.enabled = false;
  document.body.appendChild(r.domElement);
  return r;
}
renderer = makeRenderer(msaa);
const vrBtn = VRButton.createButton(renderer);
vrBtn.style.zIndex = '5';
document.body.appendChild(vrBtn);

addEventListener('resize', () => {
  if (renderer.xr.isPresenting) return;
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
  renderer.setSize(innerWidth, innerHeight);
});

function glExt() {
  const gl = renderer.getContext();
  return gl && gl.getExtension && gl.getExtension('EXT_disjoint_timer_query_webgl2');
}

// -------------------------------------------------------------------------------- materials (game trees)
function makeMeshMaterial() {
  return new THREE.ShaderMaterial({
    lights: false, fog: true, vertexColors: true,
    uniforms: {
      vlS: VL.vlS, vlG: VL.vlG, vlC: VL.vlC, vlD: VL.vlD,
      uOutS: { value: 0 }, uOutE: { value: 1 }, uTD: { value: 1 }, uTN: { value: 1 },
      uInS: { value: -2 }, uInE: { value: -1 },
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 8000 }, fogDensity: { value: 0 },
      uFill: { value: 0.62 }, uGain: { value: 1.32 },
    },
    vertexShader: /* glsl */`
      attribute vec3 aTint; attribute float aKeep;
      uniform float uTD, uTN, uOutS, uOutE, uInS, uInE;
      varying float vIn; varying vec3 vColor, vTint, vN, vWorldPos; varying float vFade;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vColor = color.rgb; vTint = aTint;
        vec3 pos = position; vec3 n = normal; vec4 wp = vec4(pos, 1.0);
        #ifdef USE_INSTANCING
          n = mat3(instanceMatrix) * n; wp = instanceMatrix * wp;
        #endif
        n = mat3(modelMatrix) * n; wp = modelMatrix * wp;
        vWorldPos = wp.xyz; vN = normalize(n);
        vec3 origin = wp.xyz;
        #ifdef USE_INSTANCING
          origin = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
        #endif
        float d = distance(origin, cameraPosition);
        float dT = smoothstep(${NEAR_A.toFixed(1)}, ${NEAR_B.toFixed(1)}, d);
        ${JIT_GLSL}
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vFade *= clamp((mix(uTN, uTD, dT) * 1.08 - aKeep) / 0.08, 0.0, 1.0);
        vIn = smoothstep(uInS, uInE, d);
        vec4 mvPosition = viewMatrix * wp;
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }
    `,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform vec3 vlS, vlG, vlC, vlD; uniform float uFill, uGain;
      varying vec3 vColor, vTint, vN, vWorldPos; varying float vFade, vIn;
      vec3 toLinear(vec3 c) {
        bvec3 cutoff = lessThanEqual(c, vec3(0.04045));
        return mix(pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4)), c / 12.92, vec3(cutoff));
      }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);
        int xx = int(mod(f.x, 8.0)); int yy = int(mod(f.y, 8.0)); int v = 0; int bit = 1;
        for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
        return (float(v) + 0.5) / 64.0;
      }
      void main() {
        if (vFade < 0.02) discard;
        if (vFade < 0.999 && vFade < worldDither(vWorldPos)) discard;
        if (vIn < 0.999 && vIn <= 1.0 - worldDither(vWorldPos)) discard;
        vec3 n = normalize(vN);
        float fol = smoothstep(0.02, 0.07, vColor.g - vColor.r);
        vec3 albedo = toLinear(vColor * mix(vec3(1.0), vTint, fol));
        vec3 nTerm = mix(vlG, vlS, 0.5 + 0.5 * n.y) + vlC * max(dot(n, vlD), 0.0);
        vec3 upTerm = mix(vlG, vlS, 1.0) + vlC * max(vlD.y, 0.0);
        vec3 lit = albedo * mix(nTerm, upTerm, uFill) * 0.3183099 * uGain;
        gl_FragColor = vec4(lit, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }
    `,
    side: THREE.DoubleSide, transparent: false, depthWrite: true,
  });
}

function makeImpostorMaterial(tex, ntex) {
  for (const tx of [tex, ntex]) {
    tx.colorSpace = THREE.NoColorSpace;
    tx.flipY = true;
    tx.wrapS = tx.wrapT = THREE.ClampToEdgeWrapping;
    tx.magFilter = THREE.LinearFilter;
    tx.minFilter = THREE.LinearMipmapLinearFilter;
    tx.generateMipmaps = true;
    tx.anisotropy = 4;
  }
  const mat = new THREE.ShaderMaterial({
    lights: false, fog: true,
    uniforms: {
      vlS: VL.vlS, vlG: VL.vlG, vlC: VL.vlC, vlD: VL.vlD,
      uMap: { value: tex }, uNMap: { value: ntex },
      uOutS: { value: 0 }, uOutE: { value: 1 }, uTD: { value: 1 }, uTN: { value: 1 },
      uInS: { value: -2 }, uInE: { value: -1 },
      uCols: { value: COLS }, uRows: { value: ROWS }, uNViews: { value: N_VIEWS }, uNYaw: { value: N_YAW },
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 8000 }, fogDensity: { value: 0 },
      uFill: { value: 0.62 }, uGain: { value: 1.32 },
    },
    vertexShader: /* glsl */`
      attribute float aSpecies, aYaw, aKeep; attribute vec3 aTint;
      uniform float uTD, uTN, uOutS, uOutE, uInS, uInE;
      varying float vIn, vSpecies, vYaw, vFade; varying vec3 vTint, vTreeCenter, vBillRight, vBillUp, vBillFwd; varying vec2 vQuad;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vSpecies = aSpecies; vTint = aTint; vYaw = aYaw;
        vec3 instPos = vec3(0.0); float instSX = 1.0, instSY = 1.0;
        #ifdef USE_INSTANCING
          instPos = (instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
          instSX = length(instanceMatrix[0].xyz); instSY = length(instanceMatrix[1].xyz);
        #endif
        vTreeCenter = (modelMatrix * vec4(instPos, 1.0)).xyz;
        vec3 worldUp = vec3(0.0, 1.0, 0.0);
        vec3 toCam = cameraPosition - vTreeCenter;
        vec3 toCamXZ = vec3(toCam.x, 0.0, toCam.z);
        float xzLen = length(toCamXZ);
        vec3 billRight = (xzLen > 1.0e-5) ? normalize(cross(worldUp, toCamXZ)) : vec3(1.0, 0.0, 0.0);
        vec3 billFwd = (xzLen > 1.0e-5) ? (toCamXZ / xzLen) : vec3(0.0, 0.0, 1.0);
        vBillRight = billRight; vBillUp = worldUp; vBillFwd = billFwd; vQuad = position.xy;
        vec3 worldPos = vTreeCenter + position.x * billRight * instSX + position.y * worldUp * instSY;
        float d = distance(vTreeCenter, cameraPosition);
        float dT = smoothstep(${NEAR_A.toFixed(1)}, ${NEAR_B.toFixed(1)}, d);
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vFade *= clamp((mix(uTN, uTD, dT) * 1.08 - aKeep) / 0.08, 0.0, 1.0);
        vIn = smoothstep(uInS, uInE, d * (1.0 + ${JIT.toFixed(3)} * (2.0 * fract(aKeep * 97.0 + 0.37) - 1.0)));
        vec4 mvPosition = viewMatrix * vec4(worldPos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }
    `,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform vec3 vlS, vlG, vlC, vlD; uniform float uFill, uGain;
      uniform sampler2D uMap, uNMap; uniform float uCols, uRows, uNViews, uNYaw;
      varying float vSpecies, vYaw, vFade, vIn; varying vec3 vTint, vTreeCenter, vBillRight, vBillUp, vBillFwd; varying vec2 vQuad;
      vec3 toLinear(vec3 c) {
        bvec3 cutoff = lessThanEqual(c, vec3(0.04045));
        return mix(pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4)), c / 12.92, vec3(cutoff));
      }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);
        int xx = int(mod(f.x, 8.0)); int yy = int(mod(f.y, 8.0)); int v = 0; int bit = 1;
        for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
        return (float(v) + 0.5) / 64.0;
      }
      vec2 cellUv(int viewIndex, vec2 local) {
        int base = int(vSpecies + 0.5) * int(uNViews + 0.5) + viewIndex;
        int col = base % int(uCols + 0.5); int row = base / int(uCols + 0.5);
        vec2 inset = vec2(0.5 / (uCols * 256.0), 0.5 / (uRows * 256.0));
        return (vec2(float(col), float(row)) + clamp(local, inset * vec2(uCols, uRows), vec2(1.0) - inset * vec2(uCols, uRows))) / vec2(uCols, uRows);
      }
      vec4 sampleView(int viewIndex, vec2 local) { return texture2D(uMap, cellUv(viewIndex, local)); }
      vec3 sampleN(int viewIndex, vec2 local) { return texture2D(uNMap, cellUv(viewIndex, local)).rgb * 2.0 - 1.0; }
      void main() {
        vec2 local = vQuad + 0.5;
        vec3 dir = normalize(cameraPosition - vTreeCenter);
        float elev = asin(clamp(dir.y, 0.0, 1.0));
        float yaw = atan(dir.x, dir.z) - vYaw;
        if (yaw < 0.0) yaw += 6.28318530718;
        yaw = mod(yaw, 6.28318530718);
        float yawF = yaw / 6.28318530718 * uNYaw;
        int y0 = int(floor(yawF)); if (y0 < 0) y0 += int(uNYaw); y0 = y0 % int(uNYaw);
        int y1 = (y0 + 1) % int(uNYaw); float yt = fract(yawF);
        float e8 = 0.13962634, e45 = 0.78539816, e90 = 1.57079633, w = 0.105;
        float mid845 = 0.5 * (e8 + e45), mid4590 = 0.5 * (e45 + e90);
        float ecoord = (elev < mid4590) ? smoothstep(mid845 - w, mid845 + w, elev) : 1.0 + smoothstep(mid4590 - w, mid4590 + w, elev);
        int e0 = int(floor(ecoord)); if (e0 > 1) e0 = 1; int e1 = e0 + 1; if (e1 > 2) e1 = 2;
        float et = clamp(ecoord - float(e0), 0.0, 1.0);
        vec2 topLocal = local;
        if (e0 == 1 || e1 == 2) {
          vec2 upXZ = normalize(vec2(vBillRight.x, vBillRight.z) + 1e-5);
          float ang = atan(upXZ.x, -upXZ.y); float c = cos(ang), s = sin(ang); vec2 p = local - 0.5;
          topLocal = vec2(c * p.x - s * p.y, s * p.x + c * p.y) + 0.5;
        }
        int vA0, vA1, vB0, vB1; vec2 lA = local, lB = local;
        if (e0 == 0) { vA0 = y0; vA1 = y1; } else if (e0 == 1) { vA0 = 8 + y0; vA1 = 8 + y1; } else { vA0 = 16; vA1 = 16; lA = topLocal; }
        if (e1 == 0) { vB0 = y0; vB1 = y1; } else if (e1 == 1) { vB0 = 8 + y0; vB1 = 8 + y1; } else { vB0 = 16; vB1 = 16; lB = topLocal; }
        vec4 tex = mix(mix(sampleView(vA0, lA), sampleView(vA1, lA), yt), mix(sampleView(vB0, lB), sampleView(vB1, lB), yt), et);
        vec3 nc = mix(mix(sampleN(vA0, lA), sampleN(vA1, lA), yt), mix(sampleN(vB0, lB), sampleN(vB1, lB), yt), et);
        float a = clamp((tex.a - 0.38) / max(fwidth(tex.a), 1e-4) + 0.5, 0.0, 1.0);
        if (vFade < 0.999) a *= step(worldDither(vTreeCenter + vec3(vQuad, 0.0) * 4.0), vFade);
        if (vIn < 0.999) a *= step(1.0 - worldDither(vTreeCenter + vec3(vQuad, 0.0) * 4.0), vIn - 1e-4);
        if (a < 0.5) discard;
        float fol = smoothstep(0.02, 0.07, tex.g - tex.r);
        vec3 albedo = toLinear(tex.rgb * mix(vec3(1.0), vTint, fol));
        vec3 nWorld = normalize(-nc.x * vBillRight - nc.y * vBillUp + nc.z * vBillFwd);
        vec3 nTerm = mix(vlG, vlS, 0.5 + 0.5 * nWorld.y) + vlC * max(dot(nWorld, vlD), 0.0);
        vec3 upTerm = mix(vlG, vlS, 1.0) + vlC * max(vlD.y, 0.0);
        vec3 lit = albedo * mix(nTerm, upTerm, uFill) * 0.3183099 * uGain;
        gl_FragColor = vec4(lit, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }
    `,
    side: THREE.DoubleSide, transparent: false, depthWrite: true, alphaToCoverage: msaa,
  });
  return mat;
}

function makeSynMaterial(atlas, leaf, fix) {
  const m = new THREE.MeshLambertMaterial({
    map: atlas, flatShading: true, side: THREE.DoubleSide,
    alphaTest: leaf ? 0.5 : 0, transparent: false, depthWrite: true,
  });
  if (msaa && leaf) m.alphaToCoverage = true;
  const U = m.userData.u = {
    uHead: { value: head }, uFix: { value: fix ? 1 : 0 },
    uOutS: { value: 0 }, uOutE: { value: 1 }, uInS: { value: -2 }, uInE: { value: -1 },
  };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    m.userData._sh = sh;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>
        attribute float aKeep;
        uniform vec3 uHead; uniform float uOutS, uOutE, uInS, uInE;
        varying float vFade, vIn; varying vec3 vWPos;`)
      .replace('#include <project_vertex>', `#include <project_vertex>
        {
          vec3 origin = vec3(0.0);
          #ifdef USE_INSTANCING
            origin = (modelMatrix * instanceMatrix * vec4(0.0,0.0,0.0,1.0)).xyz;
          #else
            origin = (modelMatrix * vec4(0.0,0.0,0.0,1.0)).xyz;
          #endif
          vWPos = (modelMatrix * vec4(transformed, 1.0)).xyz;
          float d = distance(origin, cameraPosition);
          ${JIT_GLSL}
          vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
          vIn = smoothstep(uInS, uInE, d);
        }`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
        uniform float uFix; uniform vec3 uHead;
        varying float vFade, vIn; varying vec3 vWPos;
        float worldDither(vec3 p) {
          vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);
          int xx = int(mod(f.x, 8.0)); int yy = int(mod(f.y, 8.0)); int v = 0; int bit = 1;
          for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
          return (float(v) + 0.5) / 64.0;
        }`)
      .replace('#include <alphatest_fragment>', `
        {
          if (vFade < 0.02) discard;
          if (vFade < 0.999 && vFade < worldDither(vWPos)) discard;
          if (vIn < 0.999 && vIn <= 1.0 - worldDither(vWPos)) discard;
          float d = distance(uHead, vWPos);
          float far = smoothstep(30.0, 160.0, d);
          if (uFix > 0.5) {
            // Keep leaf coverage at range: mip-average alpha would otherwise fail a fixed 0.5 test
            // and leave only dark branches. Boost alpha and lower the cut as distance grows.
            diffuseColor.a = min(1.0, diffuseColor.a * mix(1.0, 1.5, far));
            float edge = mix(0.46, 0.16, far);
            if (diffuseColor.a < edge) discard;
            float fol = smoothstep(0.02, 0.10, diffuseColor.g - diffuseColor.r) * smoothstep(0.12, 0.45, diffuseColor.a);
            float luma = dot(diffuseColor.rgb, vec3(0.2126, 0.7152, 0.0722));
            vec3 canopy = mix(vec3(luma), vec3(0.42, 0.54, 0.28), 0.68);
            diffuseColor.rgb = mix(diffuseColor.rgb, canopy, far * fol * 0.60);
            diffuseColor.rgb *= 1.0 + 0.55 * far * fol;
          } else {
            #ifdef USE_ALPHATEST
            if (diffuseColor.a < alphaTest) discard;
            #endif
          }
        }`);
    m.userData._sh = sh;
  };
  m.customProgramCacheKey = () => 'syn-' + (leaf ? 'L' : 'S') + (fix ? 'F' : 'B') + (msaa ? 'A' : '');
  m.userData.fix = fix;
  return m;
}

function makeSynCardMaterial(tex, fix) {
  const m = new THREE.ShaderMaterial({
    lights: false, fog: true, transparent: false, depthWrite: true, side: THREE.DoubleSide,
    alphaToCoverage: !!(fix && msaa),
    uniforms: {
      uMap: { value: tex },
      uOutS: { value: 0 }, uOutE: { value: 1 }, uInS: { value: -2 }, uInE: { value: -1 },
      uFix: { value: fix ? 1 : 0 },
      uNYaw: { value: 8 }, uNMod: { value: 8 },
      vlS: VL.vlS, vlG: VL.vlG, vlC: VL.vlC, vlD: VL.vlD,
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 8000 }, fogDensity: { value: 0 },
    },
    vertexShader: /* glsl */`
      attribute float aKeep, aCell, aYaw; varying float vFade, vIn, vCell, vYaw; varying vec2 vUv; varying vec3 vW;
      uniform float uOutS, uOutE, uInS, uInE;
      #include <common>
      #include <fog_pars_vertex>
      void main(){
        vCell = aCell; vYaw = aYaw; vUv = uv;
        vec3 instPos = vec3(0.0); float instSX = 1.0, instSY = 1.0;
        #ifdef USE_INSTANCING
          instPos = (instanceMatrix * vec4(0.0,0.0,0.0,1.0)).xyz;
          instSX = length(instanceMatrix[0].xyz); instSY = length(instanceMatrix[1].xyz);
        #endif
        vW = (modelMatrix * vec4(instPos, 1.0)).xyz;
        vec3 up = vec3(0.0,1.0,0.0);
        vec3 toCam = cameraPosition - vW; vec3 xz = vec3(toCam.x, 0.0, toCam.z);
        float L = length(xz);
        vec3 right = (L > 1e-5) ? normalize(cross(up, xz)) : vec3(1.0,0.0,0.0);
        vec3 wp = vW + position.x * right * instSX + position.y * up * instSY;
        float d = distance(vW, cameraPosition);
        ${JIT_GLSL}
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vIn = smoothstep(uInS, uInE, d);
        vec4 mvPosition = viewMatrix * vec4(wp, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }
    `,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform sampler2D uMap; uniform float uFix, uNYaw, uNMod; uniform vec3 vlS, vlG, vlC, vlD;
      varying float vFade, vIn, vCell, vYaw; varying vec2 vUv; varying vec3 vW;
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);
        int xx = int(mod(f.x, 8.0)); int yy = int(mod(f.y, 8.0)); int v = 0; int bit = 1;
        for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
        return (float(v) + 0.5) / 64.0;
      }
      void main(){
        if (vFade < 0.02) discard;
        if (vFade < 0.999 && vFade < worldDither(vW)) discard;
        if (vIn < 0.999 && vIn <= 1.0 - worldDither(vW)) discard;
        vec4 t;
        if (uFix > 0.5) {
          vec3 dir = cameraPosition - vW;
          float yaw = atan(dir.x, dir.z) - vYaw;
          if (yaw < 0.0) yaw += 6.28318530718;
          yaw = mod(yaw, 6.28318530718);
          float yf = yaw / 6.28318530718 * uNYaw;
          float y0 = floor(yf);
          float inset = 1.5 / 128.0;
          vec2 loc = vec2(inset + vUv.x * (1.0 - 2.0 * inset), inset + vUv.y * (1.0 - 2.0 * inset));
          vec2 uv = vec2((y0 + loc.x) / uNYaw, (vCell + loc.y) / uNMod);
          t = texture2D(uMap, uv);
          // already lit at bake, already dilated so mips keep leaf colour
          float edge = 0.22;
          float a = smoothstep(edge - 0.10, edge + 0.16, t.a);
          if (a < 0.04) discard;
          vec3 col = t.rgb;
          float fol = smoothstep(0.02, 0.10, col.g - col.r);
          float luma = dot(col, vec3(0.2126, 0.7152, 0.0722));
          vec3 canopy = mix(vec3(luma), vec3(0.42, 0.54, 0.28), 0.68);
          col = mix(col, canopy, fol * 0.60);
          col *= 1.0 + 0.55 * fol;
          gl_FragColor = vec4(col, a);
        } else {
          float cell = vCell; float cx = mod(cell, 8.0), cy = floor(cell / 8.0);
          vec2 uv = vec2((cx + 0.03 + vUv.x * 0.94) / 8.0, (cy + 0.03 + vUv.y * 0.94) / 2.0);
          t = texture2D(uMap, uv);
          if (t.a < 0.40) discard;
          // raw reference: the r14 path (squared albedo, lit again)
          vec3 col = t.rgb * t.rgb;
          vec3 lit = col * (mix(vlG, vlS, 0.85) + vlC * 0.35);
          gl_FragColor = vec4(lit, 1.0);
        }
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }
    `,
  });
  return m;
}

// Dilate opaque RGB into transparent texels of one atlas cell, leaving alpha at 0
// so mipmaps average leaf colour instead of black.
function dilateCellRGBA(data, w, h, x0, y0, cw, ch, solidMin) {
  const filled = new Uint8Array(cw * ch);
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
    const i = ((y0 + y) * w + (x0 + x)) * 4;
    if (data[i + 3] >= solidMin) filled[y * cw + x] = 1;
  }
  const nbr = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
  const addR = new Uint16Array(cw * ch), addG = new Uint16Array(cw * ch), addB = new Uint16Array(cw * ch);
  for (let pass = 0; pass < 32; pass++) {
    let grown = 0;
    addR.fill(0); addG.fill(0); addB.fill(0);
    const addN = new Uint8Array(cw * ch);
    for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
      if (filled[y * cw + x]) continue;
      let n = 0, r = 0, g = 0, b = 0;
      for (let k = 0; k < 8; k++) {
        const xx = x + nbr[k][0], yy = y + nbr[k][1];
        if (xx < 0 || yy < 0 || xx >= cw || yy >= ch) continue;
        if (!filled[yy * cw + xx]) continue;
        const i = ((y0 + yy) * w + (x0 + xx)) * 4;
        r += data[i]; g += data[i + 1]; b += data[i + 2]; n++;
      }
      if (n) { addR[y * cw + x] = r; addG[y * cw + x] = g; addB[y * cw + x] = b; addN[y * cw + x] = n; grown++; }
    }
    if (!grown) break;
    for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
      const n = addN[y * cw + x]; if (!n) continue;
      const i = ((y0 + y) * w + (x0 + x)) * 4;
      data[i] = (addR[y * cw + x] / n) | 0;
      data[i + 1] = (addG[y * cw + x] / n) | 0;
      data[i + 2] = (addB[y * cw + x] / n) | 0;
      // alpha stays 0 (or original); this pixel is now a colour source for the next pass
      filled[y * cw + x] = 1;
    }
  }
}

function meanOpaqueRGBA(data, w, x0, y0, cw, ch, solidMin) {
  let r = 0, g = 0, b = 0, n = 0;
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
    const i = ((y0 + y) * w + (x0 + x)) * 4;
    if (data[i + 3] < solidMin) continue;
    r += data[i]; g += data[i + 1]; b += data[i + 2]; n++;
  }
  return n ? { r: r / n, g: g / n, b: b / n, n } : null;
}

function scaleCellRGB(data, w, x0, y0, cw, ch, sr, sg, sb) {
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
    const i = ((y0 + y) * w + (x0 + x)) * 4;
    if (!data[i] && !data[i + 1] && !data[i + 2]) continue;
    data[i] = Math.max(0, Math.min(255, Math.round(data[i] * sr)));
    data[i + 1] = Math.max(0, Math.min(255, Math.round(data[i + 1] * sg)));
    data[i + 2] = Math.max(0, Math.min(255, Math.round(data[i + 2] * sb)));
  }
}

function lin8(c) { const s = c / 255; return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4); }
function lumaRGB(r, g, b) { return 0.2126 * lin8(r) + 0.7152 * lin8(g) + 0.0722 * lin8(b); }

function beginBakeState() {
  const oldTarget = renderer.getRenderTarget();
  const oldClear = new THREE.Color();
  renderer.getClearColor(oldClear);
  const oldAlpha = renderer.getClearAlpha();
  const oldSize = new THREE.Vector2();
  renderer.getSize(oldSize);
  return { oldTarget, oldClear, oldAlpha, oldSize };
}
function endBakeState(st) {
  renderer.setScissorTest(false);
  renderer.setRenderTarget(st.oldTarget);
  renderer.setClearColor(st.oldClear, st.oldAlpha);
  renderer.setSize(st.oldSize.x, st.oldSize.y, false);
  renderer.setViewport(0, 0, st.oldSize.x, st.oldSize.y);
}

// -------------------------------------------------------------------------------- forests
const head = new THREE.Vector3();
const placements = makePlacements();
const nTrees = placements.length;
const nInner = placements.filter(t => t.x * t.x + t.z * t.z <= INNER_R * INNER_R).length;
const spCount = [0, 0, 0, 0];
for (const t of placements) spCount[t.sp]++;

const game = { ready: false, group: new THREE.Group(), meshes: {}, mats: {}, triPer: {}, quad: 11.45, draws: 0, tris: 0 };
const synty = { ready: false, group: new THREE.Group(), meshes: {}, matsB: {}, matsC: {}, triPer: {}, cards: null, draws: 0, tris: 0, meta: null };
game.group.name = 'SET_A';
synty.group.name = 'SET_SYN';
scene.add(game.group);
scene.add(synty.group);

async function loadGameTrees() {
  const loader = new GLTFLoader();
  const texL = new THREE.TextureLoader();
  const base = 'wildlife/glb/';
  const jobs = [];
  for (const sp of SPECIES) for (let l = 0; l < N_LOD; l++) {
    jobs.push(new Promise((res, rej) => loader.load(base + sp + '_lod' + l + '.glb', res, undefined, rej)));
  }
  jobs.push(fetch(base + 'forest_impostor_meta.json').then(r => r.json()));
  jobs.push(new Promise((res, rej) => texL.load(base + 'forest_impostor.png', res, undefined, rej)));
  jobs.push(new Promise((res, rej) => texL.load(base + 'forest_impostor_n.png', res, undefined, rej)));
  const out = await Promise.all(jobs);
  const glbs = out.slice(0, SPECIES.length * N_LOD);
  const meta = out[SPECIES.length * N_LOD];
  const alb = out[SPECIES.length * N_LOD + 1];
  const nrm = out[SPECIES.length * N_LOD + 2];
  game.quad = meta.quad || 11.45;
  for (let l = 0; l < N_LOD; l++) game.mats['lod' + l] = makeMeshMaterial();
  game.mats.imp = makeImpostorMaterial(alb, nrm);
  const cap = nTrees;
  for (let s = 0; s < 4; s++) {
    for (let l = 0; l < N_LOD; l++) {
      const g = geoFrom(glbs[s * N_LOD + l]);
      const idx = g.index;
      const tris = idx ? (idx.count / 3) : (g.attributes.position.count / 3);
      game.triPer[s + '_' + l] = tris;
      const im = new THREE.InstancedMesh(g, game.mats['lod' + l], cap);
      im.frustumCulled = false;
      im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      im.count = 0; im.visible = false;
      im.castShadow = false; im.receiveShadow = false;
      im.matrixAutoUpdate = false; im.updateMatrix();
      im.name = 'TREE3D_' + SPECIES[s] + '_LOD' + l;
      const tint = new THREE.InstancedBufferAttribute(new Float32Array(cap * 3).fill(1), 3);
      tint.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute('aTint', tint);
      const keepA = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
      keepA.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute('aKeep', keepA);
      game.group.add(im);
      game.meshes[s + '_' + l] = im;
    }
  }
  const quad = new THREE.PlaneGeometry(1, 1);
  const aSp = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aSp.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aSpecies', aSp);
  const aTn = new THREE.InstancedBufferAttribute(new Float32Array(cap * 3).fill(1), 3);
  aTn.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aTint', aTn);
  const aKp = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aKp.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aKeep', aKp);
  const aYw = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aYw.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aYaw', aYw);
  const im = new THREE.InstancedMesh(quad, game.mats.imp, cap);
  im.frustumCulled = false; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  im.count = 0; im.visible = false; im.castShadow = false; im.receiveShadow = false;
  im.matrixAutoUpdate = false; im.updateMatrix();
  im.name = 'TREE3D_IMPOSTOR';
  game.group.add(im);
  game.meshes.imp = im;
  game.triPer.imp = 2;
  game.ready = true;
}

async function loadSynty() {
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const base = 'assets/synty/';
  const [gltf, meta, atlasImg] = await Promise.all([
    loader.loadAsync(base + 'synty-nature.glb'),
    fetch(base + 'synty-meta.json').then(r => r.json()),
    new Promise((res, rej) => { const im = new Image(); im.onload = () => res(im); im.onerror = rej; im.src = base + 'synty-atlas.webp'; }),
  ]);
  synty.meta = meta;
  const atlas = new THREE.Texture(atlasImg);
  atlas.flipY = false; atlas.colorSpace = THREE.SRGBColorSpace; atlas.anisotropy = 8;
  atlas.generateMipmaps = true; atlas.minFilter = THREE.LinearMipmapLinearFilter;
  atlas.magFilter = THREE.LinearFilter; atlas.needsUpdate = true;
  const geoOf = {};
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => { if (o.isMesh) geoOf[o.name] = o.geometry; });

  const used = [];
  SYN_MAP.forEach((names, sp) => names.forEach((n, v) => used.push({ name: n, sp, v, leaf: !!(meta[n] && meta[n].leaf), h: meta[n] ? meta[n].h : 6 })));

  const cap = nTrees;
  for (const u of used) {
    for (let l = 0; l < 3; l++) {
      const geoName = u.name + '_L' + l;
      const src = geoOf[geoName];
      if (!src) throw new Error('missing Synty mesh ' + geoName);
      const g = src.clone();
      const idx = g.index;
      const tris = idx ? (idx.count / 3) : (g.attributes.position.count / 3);
      const key = u.sp + '_' + u.v + '_' + l;
      synty.triPer[key] = tris;
      const matB = makeSynMaterial(atlas, u.leaf, false);
      const matC = makeSynMaterial(atlas, u.leaf, true);
      synty.matsB[key] = matB; synty.matsC[key] = matC;
      const im = new THREE.InstancedMesh(g, matB, cap);
      im.frustumCulled = false; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      im.count = 0; im.visible = false; im.castShadow = false; im.receiveShadow = false;
      im.matrixAutoUpdate = false; im.updateMatrix();
      im.name = 'SYN_' + u.name + '_L' + l;
      const keepA = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
      keepA.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute('aKeep', keepA);
      synty.group.add(im);
      synty.meshes[key] = im;
    }
  }

  // ---- card atlases ----------------------------------------------------------
  // Set B keeps the r14 raw bake (MeshBasic, black clear, no dilation, 8x2 with
  // only row 0 filled) so the dark far cards stay visible as a reference.
  // Set C bakes each model from 8 yaws, lit with the game sun + sky, then dilates
  // leaf colour into the transparent edge so mips do not bleed black.
  const stBake = beginBakeState();
  const prevPR = renderer.getPixelRatio();
  renderer.setPixelRatio(1);

  function bakeRawAtlas() {
    const cell = 128, cols = 8, rows = 2;
    const rt = new THREE.WebGLRenderTarget(cols * cell, rows * cell, { depthBuffer: true, samples: 0, format: THREE.RGBAFormat });
    rt.texture.colorSpace = THREE.SRGBColorSpace;
    const bakeScene = new THREE.Scene();
    bakeScene.background = new THREE.Color(0x000000);
    bakeScene.add(new THREE.HemisphereLight(0xffffff, 0x445533, 1.1));
    const bs = new THREE.DirectionalLight(0xfff1dc, 1.6); bs.position.set(2, 4, 3); bakeScene.add(bs);
    const bakeCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 40);
    const bakeMat = new THREE.MeshBasicMaterial({ map: atlas, side: THREE.DoubleSide, alphaTest: 0.4, transparent: false });
    const cellOf = {};
    renderer.setClearColor(0x000000, 0);
    renderer.setRenderTarget(rt);
    renderer.setScissorTest(true);
    renderer.setViewport(0, 0, cols * cell, rows * cell);
    renderer.setScissor(0, 0, cols * cell, rows * cell);
    renderer.clear();
    used.forEach((u, ui) => {
      if (ui >= cols * rows) return;
      const g = geoOf[u.name + '_L2'] || geoOf[u.name + '_L0'];
      const mesh = new THREE.Mesh(g, bakeMat);
      bakeScene.add(mesh);
      const hh = u.h || 6, r = (meta[u.name] && meta[u.name].r) || hh * 0.35;
      const yaw = 0;
      mesh.rotation.y = 0;
      const halfW = Math.max(r, hh * 0.28) * 1.08, halfH = hh * 0.54;
      bakeCam.left = -halfW; bakeCam.right = halfW; bakeCam.top = halfH; bakeCam.bottom = -halfH;
      bakeCam.position.set(Math.sin(yaw) * (r + 8), hh * 0.5, Math.cos(yaw) * (r + 8));
      bakeCam.lookAt(0, hh * 0.5, 0); bakeCam.updateProjectionMatrix();
      renderer.setViewport((ui % cols) * cell, Math.floor(ui / cols) * cell, cell, cell);
      renderer.setScissor((ui % cols) * cell, Math.floor(ui / cols) * cell, cell, cell);
      renderer.render(bakeScene, bakeCam);
      cellOf[u.sp + '_' + u.v] = ui;
      bakeScene.remove(mesh);
    });
    renderer.setScissorTest(false);
    const tex = rt.texture;
    tex.minFilter = THREE.LinearMipmapLinearFilter;
    tex.magFilter = THREE.LinearFilter;
    tex.generateMipmaps = true;
    tex.needsUpdate = true;
    return { tex, cellOf };
  }

  function bakeFixedAtlas() {
    const cell = 128, nYaw = 8, nMod = used.length;
    const cols = nYaw, rows = nMod;
    const W = cols * cell, H = rows * cell;
    const rt = new THREE.WebGLRenderTarget(W, H, {
      depthBuffer: true, samples: 0, format: THREE.RGBAFormat, type: THREE.UnsignedByteType,
    });
    rt.texture.colorSpace = THREE.SRGBColorSpace;
    const bakeScene = new THREE.Scene();
    bakeScene.background = null;
    // Same midday lights as the bench / the game GRADE row.
    bakeScene.add(new THREE.HemisphereLight(0xd8eaff, 0x56603a, 1.2));
    const sunB = new THREE.DirectionalLight(0xfff1dc, 2.0);
    sunB.position.set(300, 500, 200);
    bakeScene.add(sunB);
    bakeScene.add(sunB.target);
    const bakeCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.05, 80);
    const mats = {
      leaf: new THREE.MeshLambertMaterial({ map: atlas, flatShading: true, side: THREE.DoubleSide, alphaTest: 0.4, depthWrite: true }),
      solid: new THREE.MeshLambertMaterial({ map: atlas, flatShading: true, side: THREE.DoubleSide, alphaTest: 0.0, depthWrite: true }),
    };
    const cellOf = {};
    renderer.setClearColor(0x000000, 0);
    renderer.setRenderTarget(rt);
    renderer.setScissorTest(true);
    renderer.setViewport(0, 0, W, H);
    renderer.setScissor(0, 0, W, H);
    renderer.clear();
    used.forEach((u, ui) => {
      cellOf[u.sp + '_' + u.v] = ui;
      const g = geoOf[u.name + '_L2'] || geoOf[u.name + '_L0'];
      const md = meta[u.name] || {};
      const mesh = new THREE.Mesh(g, u.leaf ? mats.leaf : mats.solid);
      bakeScene.add(mesh);
      const y0 = md.y0 || 0;
      const hh = (md.h != null ? md.h : (u.h || 6));
      const rr = md.r != null ? md.r : hh * 0.35;
      // Frame must match the card quad in packSynty.
      const halfW = rr * 1.08 * 1.02;
      const halfH = (hh - y0) * 1.06 * 0.5 * 1.02;
      const midY = y0 + (hh - y0) * 1.06 * 0.5;
      // top/bottom are VIEW-space extents around the look target, not world Y
      bakeCam.left = -halfW; bakeCam.right = halfW; bakeCam.top = halfH; bakeCam.bottom = -halfH;
      bakeCam.updateProjectionMatrix();
      const dist = Math.max(rr + 8, hh + 4);
      for (let k = 0; k < nYaw; k++) {
        const yaw = k * Math.PI * 2 / nYaw;
        bakeCam.position.set(Math.sin(yaw) * dist, midY, Math.cos(yaw) * dist);
        bakeCam.up.set(0, 1, 0);
        bakeCam.lookAt(0, midY, 0);
        bakeCam.updateProjectionMatrix();
        // RT origin is bottom-left; row 0 (model 0) at the bottom matches DataTexture flipY=false + Plane uv.
        renderer.setViewport(k * cell, ui * cell, cell, cell);
        renderer.setScissor(k * cell, ui * cell, cell, cell);
        renderer.render(bakeScene, bakeCam);
      }
      bakeScene.remove(mesh);
    });
    renderer.setScissorTest(false);
    const buf = new Uint8Array(W * H * 4);
    renderer.readRenderTargetPixels(rt, 0, 0, W, H, buf);

    // Per-model mean of the L2 bake (yaw 0) — this IS the L2 lit colour. After dilation
    // the opaque mean must stay within ~5 %; dilation does not touch opaque texels.
    const match = [];
    used.forEach((u, ui) => {
      const before = meanOpaqueRGBA(buf, W, 0, ui * cell, cell, cell, 40);
      for (let k = 0; k < nYaw; k++) dilateCellRGBA(buf, W, H, k * cell, ui * cell, cell, cell, 40);
      const after = meanOpaqueRGBA(buf, W, 0, ui * cell, cell, cell, 40);
      const ratio = (before && after && before.n) ? {
        r: after.r / before.r, g: after.g / before.g, b: after.b / before.b,
      } : { r: 1, g: 1, b: 1 };
      const luma = after ? lumaRGB(after.r, after.g, after.b) : 0;
      match.push({
        name: u.name, n: after ? after.n : 0,
        mean: after, luma,
        opaqueShift: ratio,
      });
    });

    const tex = new THREE.DataTexture(buf, W, H, THREE.RGBAFormat, THREE.UnsignedByteType);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.flipY = false;
    tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping;
    tex.minFilter = THREE.LinearMipmapLinearFilter;
    tex.magFilter = THREE.LinearFilter;
    tex.generateMipmaps = true;
    tex.needsUpdate = true;
    rt.dispose();
    return { tex, cellOf, match, width: W, height: H };
  }

  const rawAtlas = bakeRawAtlas();
  const fixAtlas = bakeFixedAtlas();
  renderer.setPixelRatio(prevPR);
  endBakeState(stBake);
  synty.cellOf = rawAtlas.cellOf;
  synty.cardMatch = fixAtlas.match;
  synty.cardAtlasC = fixAtlas.tex;

  const quad = new THREE.PlaneGeometry(1, 1);
  const aKp = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aKp.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aKeep', aKp);
  const aCell = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aCell.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aCell', aCell);
  const aYaw = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
  aYaw.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aYaw', aYaw);
  const matB = makeSynCardMaterial(rawAtlas.tex, false);
  const matC = makeSynCardMaterial(fixAtlas.tex, true);
  synty.matsB.imp = matB; synty.matsC.imp = matC;
  const im = new THREE.InstancedMesh(quad, matB, cap);
  im.frustumCulled = false; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  im.count = 0; im.visible = false; im.matrixAutoUpdate = false; im.updateMatrix();
  im.name = 'SYN_IMPOSTOR';
  synty.group.add(im);
  synty.meshes.imp = im;
  synty.used = used;
  synty.triPer.imp = 2;
  synty.ready = true;
}


function packGame(cx, cy, cz) {
  if (!game.ready) return;
  const agl = Math.max(0, cy);
  const bands = scaledBands(agl);
  const packed = {};
  for (let s = 0; s < 4; s++) for (let l = 0; l < 5; l++) packed[s + '_' + l] = 0;
  packed.imp = 0;
  const wr = new Uint8Array(nTrees);
  for (let i = 0; i < nTrees; i++) {
    const t = placements[i];
    const d = Math.hypot(t.x - cx, t.midY - cy, t.z - cz) * jitF(t.keep);
    const r = lodRange(d, bands);
    const lo = r & 15, hi = r >> 4;
    for (let l = lo; l <= hi; l++) {
      if (wr[i] & (1 << l)) continue;
      wr[i] |= 1 << l;
      if (l < 5) {
        const k = t.sp + '_' + l, im = game.meshes[k], slot = packed[k];
        if (slot >= im.instanceMatrix.count) continue;
        writeTRS(im.instanceMatrix.array, slot, t.x, t.y, t.z, t.yaw, t.scX, t.scY, t.scZ, t.leanA, t.lean);
        im.geometry.attributes.aKeep.array[slot] = t.keep;
        packed[k] = slot + 1;
      } else {
        const im = game.meshes.imp, slot = packed.imp;
        if (slot >= im.instanceMatrix.count) continue;
        const sx = game.quad * 0.5 * (t.scX + t.scZ);
        const sy = game.quad * t.scY;
        writeTRS(im.instanceMatrix.array, slot, t.x, t.midY, t.z, 0, sx, sy, sx);
        im.geometry.attributes.aSpecies.setX(slot, t.sp);
        im.geometry.attributes.aYaw.setX(slot, t.yaw);
        im.geometry.attributes.aKeep.array[slot] = t.keep;
        packed.imp = slot + 1;
      }
    }
  }
  let draws = 0, tris = 0;
  for (let s = 0; s < 4; s++) for (let l = 0; l < 5; l++) {
    const k = s + '_' + l, im = game.meshes[k], c = packed[k];
    im.count = c; im.visible = c > 0 && game.group.visible;
    if (c) {
      im.instanceMatrix.needsUpdate = true;
      im.geometry.attributes.aKeep.needsUpdate = true;
      draws++; tris += c * (game.triPer[k] || 0);
    }
    const U = game.mats['lod' + l].uniforms;
    U.uTD.value = 1; U.uTN.value = 1;
    U.uOutS.value = bands[l].outS; U.uOutE.value = bands[l].outE;
    U.uInS.value = l ? bands[l - 1].outS : -2;
    U.uInE.value = l ? bands[l - 1].outE : -1;
  }
  {
    const im = game.meshes.imp, c = packed.imp;
    im.count = c; im.visible = c > 0 && game.group.visible;
    if (c) {
      im.instanceMatrix.needsUpdate = true;
      im.geometry.attributes.aSpecies.needsUpdate = true;
      im.geometry.attributes.aYaw.needsUpdate = true;
      im.geometry.attributes.aKeep.needsUpdate = true;
      draws++; tris += c * 2;
    }
    const U = game.mats.imp.uniforms;
    U.uTD.value = 1; U.uTN.value = 1;
    U.uOutS.value = bands[5].outS; U.uOutE.value = bands[5].outE;
    U.uInS.value = bands[4].outS; U.uInE.value = bands[4].outE;
  }
  game.draws = draws; game.tris = tris; game.packed = packed; game.bands = bands;
}

function packSynty(cx, cy, cz) {
  if (!synty.ready) return;
  const agl = Math.max(0, cy);
  const bands = scaledBands(agl);
  // Synty L0/L1/L2 use the game's 0 / 1-2 / 3-4 ends so the swap distances match.
  const synBands = [
    bands[0],
    { outS: bands[1].outS, outE: bands[2].outE },
    { outS: bands[3].outS, outE: bands[4].outE },
    bands[5],
  ];
  const packed = { imp: 0 };
  synty.used.forEach(u => { for (let l = 0; l < 3; l++) packed[u.sp + '_' + u.v + '_' + l] = 0; });
  const wr = new Uint8Array(nTrees);
  for (let i = 0; i < nTrees; i++) {
    const t = placements[i];
    const d = Math.hypot(t.x - cx, t.midY - cy, t.z - cz) * jitF(t.keep);
    const r = synLodRange(d, bands);
    const lo = r & 15, hi = r >> 4;
    const v = t.varI;
    const md = synty.meta[SYN_MAP[t.sp][v]];
    const mh = md && md.h ? md.h : UNIT_H[t.sp];
    const sc = t.scY * UNIT_H[t.sp] / mh;
    for (let l = lo; l <= hi; l++) {
      if (wr[i] & (1 << l)) continue;
      wr[i] |= 1 << l;
      if (l < 3) {
        const k = t.sp + '_' + v + '_' + l, im = synty.meshes[k], slot = packed[k];
        if (!im || slot >= im.instanceMatrix.count) continue;
        writeTRS(im.instanceMatrix.array, slot, t.x, t.y, t.z, t.yaw, sc, sc, sc, t.leanA, t.lean);
        im.geometry.attributes.aKeep.array[slot] = t.keep;
        packed[k] = slot + 1;
      } else {
        const im = synty.meshes.imp, slot = packed.imp;
        if (slot >= im.instanceMatrix.count) continue;
        const w = (md && md.r ? md.r * 2 * 1.08 : 4) * sc;
        const h = (md ? (md.h - (md.y0 || 0)) * 1.06 : 8) * sc;
        const y = t.y + ((md && md.y0) || 0) * sc + h * 0.5;
        writeTRS(im.instanceMatrix.array, slot, t.x, y, t.z, 0, w, h, w);
        im.geometry.attributes.aKeep.array[slot] = t.keep;
        im.geometry.attributes.aCell.array[slot] = synty.cellOf[t.sp + '_' + v] || 0;
        im.geometry.attributes.aYaw.array[slot] = t.yaw;
        packed.imp = slot + 1;
      }
    }
  }
  let draws = 0, tris = 0;
  for (const key of Object.keys(synty.meshes)) {
    if (key === 'imp') continue;
    const im = synty.meshes[key], c = packed[key] || 0;
    im.count = c; im.visible = c > 0 && synty.group.visible;
    if (c) {
      im.instanceMatrix.needsUpdate = true;
      im.geometry.attributes.aKeep.needsUpdate = true;
      draws++; tris += c * (synty.triPer[key] || 0);
    }
    const lod = +key.split('_')[2];
    const apply = mat => {
      const U = (mat.userData && mat.userData.u) || (mat.userData && mat.userData._sh && mat.userData._sh.uniforms);
      if (!U || !U.uOutS) return;
      U.uOutS.value = synBands[lod].outS;
      U.uOutE.value = synBands[lod].outE;
      U.uInS.value = lod ? synBands[lod - 1].outS : -2;
      U.uInE.value = lod ? synBands[lod - 1].outE : -1;
    };
    apply(synty.matsB[key]); apply(synty.matsC[key]);
  }
  {
    const im = synty.meshes.imp, c = packed.imp;
    im.count = c; im.visible = c > 0 && synty.group.visible;
    if (c) {
      im.instanceMatrix.needsUpdate = true;
      im.geometry.attributes.aKeep.needsUpdate = true;
      im.geometry.attributes.aCell.needsUpdate = true;
      im.geometry.attributes.aYaw.needsUpdate = true;
      draws++; tris += c * 2;
    }
    for (const mat of [synty.matsB.imp, synty.matsC.imp]) {
      mat.uniforms.uOutS.value = synBands[3].outS;
      mat.uniforms.uOutE.value = synBands[3].outE;
      mat.uniforms.uInS.value = synBands[2].outS;
      mat.uniforms.uInE.value = synBands[2].outE;
    }
  }
  synty.draws = draws; synty.tris = tris; synty.packed = packed; synty.bands = synBands;
}

function applySynMaterials(fix) {
  const mats = fix ? synty.matsC : synty.matsB;
  for (const key of Object.keys(synty.meshes)) {
    const im = synty.meshes[key];
    if (mats[key]) im.material = mats[key];
  }
}

// -------------------------------------------------------------------------------- state, overlay, controls
let setI = 0, modeI = 0, pathT = 0, holdPose = null;
let lastPack = new THREE.Vector3(1e9, 0, 0);
const ftWin = [];
const results = [];
let measure = null;
let gpuMs = null, gpuPending = null, gpuExt = null;
const btnPrev = { a: false, b: false, grip: false, trig: false };

const hudEl = document.getElementById('hud');
const loadEl = document.getElementById('load');
const panel = document.createElement('canvas');
panel.width = 768; panel.height = 640;
const pctx = panel.getContext('2d');
const ptex = new THREE.CanvasTexture(panel);
ptex.minFilter = THREE.LinearFilter; ptex.magFilter = THREE.LinearFilter;
const pmat = new THREE.MeshBasicMaterial({ map: ptex, transparent: true, depthTest: false, depthWrite: false, toneMapped: false });
const pmesh = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.35), pmat);
pmesh.position.set(-0.22, -0.18, -0.7);
pmesh.frustumCulled = false;
pmesh.renderOrder = 8;
camera.add(pmesh);

function currentForest() { return setI === 0 ? game : synty; }

function setSet(i) {
  setI = ((i % 3) + 3) % 3;
  game.group.visible = setI === 0;
  synty.group.visible = setI !== 0;
  if (setI !== 0) applySynMaterials(setI === 2);
  lastPack.set(1e9, 0, 0);
  packNow();
}

function setMode(i) {
  modeI = ((i % 3) + 3) % 3;
  if (modeI === 0) pathT = 0;
  lastPack.set(1e9, 0, 0);
}

function pathPose(mode, t) {
  if (mode === 'stand') {
    return { x: 0, y: EYE, z: 0, lx: 6, ly: 8, lz: 22, vig: 0 };
  }
  if (mode === 'walk') {
    const peri = 2 * Math.PI * Math.sqrt((WALK_RX * WALK_RX + WALK_RZ * WALK_RZ) * 0.5);
    const a = (t * WALK_SPEED / peri) * Math.PI * 2;
    const x = Math.cos(a) * WALK_RX, z = Math.sin(a) * WALK_RZ;
    const tx = -Math.sin(a) * WALK_RX, tz = Math.cos(a) * WALK_RZ;
    const len = Math.hypot(tx, tz) || 1;
    return { x, y: EYE, z, lx: x + tx / len * 16, ly: 7, lz: z + tz / len * 16, vig: 0.28 };
  }
  const peri = 2 * Math.PI * Math.sqrt((FLY_RX * FLY_RX + FLY_RZ * FLY_RZ) * 0.5);
  const a = (t * FLY_SPEED / peri) * Math.PI * 2;
  const x = Math.cos(a) * FLY_RX, z = Math.sin(a) * FLY_RZ;
  const tx = -Math.sin(a) * FLY_RX, tz = Math.cos(a) * FLY_RZ;
  const len = Math.hypot(tx, tz) || 1;
  return { x, y: FLY_AGL, z, lx: x + tx / len * 80, ly: FLY_AGL * 0.35, lz: z + tz / len * 80, vig: 0.58 };
}

function poseDesktop(p) {
  dolly.position.set(p.x, 0, p.z);
  camera.position.set(0, p.y, 0);
  camera.up.set(0, 1, 0);
  camera.lookAt(p.lx, p.ly, p.lz);
  camera.updateMatrixWorld(true);
}

function poseXR(p) {
  // Keep the headset as the view; move the rig so the floor origin follows the path.
  dolly.position.set(p.x, modeI === 2 ? (p.y - EYE) : 0, p.z);
  const dx = p.lx - p.x, dz = p.lz - p.z;
  dolly.rotation.y = Math.atan2(dx, dz);
}

function packNow() {
  const cam = renderer.xr.isPresenting ? renderer.xr.getCamera(camera) : camera;
  cam.getWorldPosition(head);
  if (setI === 0) packGame(head.x, head.y, head.z);
  else packSynty(head.x, head.y, head.z);
  lastPack.copy(head);
}

function toggleMSAA() {
  if (renderer.xr.isPresenting) {
    // WebGL antialias is fixed at context creation; leave VR first.
    flash = 'Exit VR to toggle MSAA';
    flashT = 2.5;
    return;
  }
  msaa = !msaa;
  const old = renderer;
  const btn = vrBtn;
  renderer = makeRenderer(msaa);
  document.body.appendChild(btn);
  old.dispose();
  old.domElement.remove();
  // Materials that bake alphaToCoverage / programs need a refresh: force a recompile by bumping needsUpdate.
  scene.traverse(o => { const m = o.material; if (!m) return; const arr = Array.isArray(m) ? m : [m]; arr.forEach(x => { x.needsUpdate = true; if ('alphaToCoverage' in x) x.alphaToCoverage = !!(msaa && x.alphaTest); }); });
  renderer.setAnimationLoop(loop);
  flash = 'MSAA ' + (msaa ? 'ON' : 'OFF');
  flashT = 2;
}

let flash = '', flashT = 0;

function startMeasure() {
  measure = { t0: performance.now(), frames: [], gpu: [], set: setI, mode: modeI };
  flash = 'Measuring 10 s…';
  flashT = 10;
}

function finishMeasure() {
  if (!measure) return;
  const frames = measure.frames;
  const n = frames.length;
  const rec = { set: SETS[measure.set], mode: MODES[measure.mode], n, ms: 0, avg: 0, p1: 0, fps: 0, draws: 0, tris: 0, gpu: null };
  if (n) {
    const sorted = frames.slice().sort((a, b) => a - b);
    const sum = frames.reduce((a, b) => a + b, 0);
    rec.avg = sum / n;
    rec.p1 = sorted[Math.min(n - 1, Math.max(0, Math.ceil(n * 0.99) - 1))];
    rec.fps = 1000 / rec.avg;
  }
  const info = renderer.info.render;
  rec.draws = info.calls; rec.tris = info.triangles;
  rec.treeDraws = currentForest().draws;
  rec.treeTris = currentForest().tris;
  if (measure.gpu.length) rec.gpu = measure.gpu.reduce((a, b) => a + b, 0) / measure.gpu.length;
  results.push(rec);
  measure = null;
  flash = 'Saved ' + rec.set + ' / ' + rec.mode;
  flashT = 2.5;
}

function statsLine(now) {
  const win = ftWin.filter(s => now - s.t <= 5000);
  const n = win.length;
  let avg = 0, p1 = 0, fps = 0;
  if (n > 1) {
    const dts = [];
    for (let i = 1; i < n; i++) dts.push(win[i].t - win[i - 1].t);
    dts.sort((a, b) => a - b);
    avg = dts.reduce((a, b) => a + b, 0) / dts.length;
    p1 = dts[Math.min(dts.length - 1, Math.max(0, Math.ceil(dts.length * 0.99) - 1))];
    fps = 1000 / avg;
  }
  return { fps, avg, p1, n };
}

function drawOverlay(now) {
  const st = statsLine(now);
  const info = renderer.info.render;
  const forest = currentForest();
  const gpu = gpuMs != null ? gpuMs.toFixed(2) + ' ms' : (gpuExt ? '…' : 'n/a');
  const meas = measure ? ('MEASURING  ' + ((10 - (now - measure.t0) / 1000)).toFixed(1) + ' s left') : '';
  const lines = [
    'TREE BENCH',
    'Set   ' + SET_LABEL[setI],
    'Mode  ' + MODE_LABEL[modeI],
    'MSAA  ' + (msaa ? 'ON' : 'OFF') + '    shadows OFF    foveation HIGH',
    '',
    'fps        ' + (st.fps ? st.fps.toFixed(1) : '—'),
    'frame avg  ' + (st.avg ? st.avg.toFixed(2) + ' ms' : '—') + '   (5 s)',
    '1% low     ' + (st.p1 ? st.p1.toFixed(2) + ' ms' : '—'),
    'GPU        ' + gpu,
    'draws      ' + info.calls + '    tris ' + info.triangles.toLocaleString(),
    'trees      ' + forest.draws + ' draws / ' + (forest.tris || 0).toLocaleString() + ' tris',
    'patch      ' + nTrees + ' trees, ' + nInner + ' within 100 m',
    '           birch ' + spCount[2] + '  spruce ' + (spCount[0] + spCount[1]) + '  snag ' + spCount[3],
  ];
  if (flashT > 0) lines.push('', flash);
  if (meas) lines.push(meas);
  if (results.length) {
    lines.push('', '10 s results');
    lines.push('set        mode   fps   avg  1%lo  draws    tris');
    for (const r of results) {
      lines.push(
        (r.set + '         ').slice(0, 10) + ' ' +
        (r.mode + '     ').slice(0, 6) + ' ' +
        (r.fps ? r.fps.toFixed(1) : '—').padStart(5) + ' ' +
        (r.avg ? r.avg.toFixed(1) : '—').padStart(5) + ' ' +
        (r.p1 ? r.p1.toFixed(1) : '—').padStart(5) + ' ' +
        String(r.draws).padStart(5) + ' ' +
        (r.tris || 0).toLocaleString()
      );
    }
  }
  const text = lines.join('\n');
  hudEl.textContent = text;

  const c = pctx, W = panel.width, H = panel.height;
  c.clearRect(0, 0, W, H);
  c.fillStyle = 'rgba(0,0,0,0.62)';
  c.fillRect(0, 0, W, H);
  c.fillStyle = '#e8f0e4';
  c.font = '22px monospace';
  c.textBaseline = 'top';
  let y = 16;
  for (const line of lines) {
    c.fillText(line, 16, y);
    y += 26;
    if (y > H - 20) break;
  }
  ptex.needsUpdate = true;
}

function pollXR() {
  const session = renderer.xr.getSession && renderer.xr.getSession();
  if (!session) return;
  let a = false, b = false, grip = false, trig = false;
  for (const src of session.inputSources) {
    const gp = src.gamepad; if (!gp || !gp.buttons) continue;
    if (gp.buttons[4] && gp.buttons[4].pressed) a = true;
    if (gp.buttons[5] && gp.buttons[5].pressed) b = true;
    if (gp.buttons[1] && gp.buttons[1].pressed) grip = true;
    if (gp.buttons[0] && gp.buttons[0].pressed) trig = true;
  }
  if (a && !btnPrev.a) setSet(setI + 1);
  if (b && !btnPrev.b) setMode(modeI + 1);
  if (grip && !btnPrev.grip) toggleMSAA();
  if (trig && !btnPrev.trig) startMeasure();
  btnPrev.a = a; btnPrev.b = b; btnPrev.grip = grip; btnPrev.trig = trig;
}

addEventListener('keydown', e => {
  if (e.repeat) return;
  const k = e.key;
  if (k === '1') setSet(0);
  else if (k === '2') setSet(1);
  else if (k === '3') setSet(2);
  else if (k === 'm' || k === 'M') setMode(modeI + 1);
  else if (k === 'g' || k === 'G') toggleMSAA();
  else if (k === 't' || k === 'T' || k === ' ') { e.preventDefault(); startMeasure(); }
});

// GPU timer (optional, WebGL2). One outstanding query; result is read a frame later.
const gpuQ = [];
function gpuBegin() {
  const gl = renderer.getContext();
  gpuExt = gpuExt || (gl && gl.getExtension && gl.getExtension('EXT_disjoint_timer_query_webgl2'));
  if (!gpuExt) return;
  try {
    if (gpuPending != null) {
      const avail = gl.getQueryParameter(gpuPending, gl.QUERY_RESULT_AVAILABLE);
      const disjoint = gl.getParameter(gpuExt.GPU_DISJOINT_EXT);
      if (avail && !disjoint) {
        const ns = gl.getQueryParameter(gpuPending, gl.QUERY_RESULT);
        gpuMs = ns / 1e6;
        if (measure) measure.gpu.push(gpuMs);
      }
      if (avail || disjoint) { gl.deleteQuery(gpuPending); gpuPending = null; }
    }
    if (gpuPending == null) {
      const q = gl.createQuery();
      gl.beginQuery(gpuExt.TIME_ELAPSED_EXT, q);
      gpuPending = q;
      return true;
    }
  } catch (e) { gpuExt = null; }
  return false;
}
function gpuEnd(started) {
  if (!started || !gpuExt || gpuPending == null) return;
  try { renderer.getContext().endQuery(gpuExt.TIME_ELAPSED_EXT); } catch (e) {}
}

let lastHud = 0, ready = false;
function loop(time, frame) {
  const dt = Math.min(0.08, clock.getDelta());
  if (flashT > 0) flashT -= dt;
  if (modeI !== 0) pathT += dt;
  const p = holdPose || pathPose(MODES[modeI], pathT);
  if (holdPose) poseDesktop(holdPose);
  else if (renderer.xr.isPresenting) poseXR(p);
  else poseDesktop(p);
  vig.mat.uniforms.uK.value = holdPose ? 0 : (renderer.xr.isPresenting ? p.vig : 0);
  vig.mesh.visible = vig.mat.uniforms.uK.value > 0.01;
  pollXR();
  const cam = renderer.xr.isPresenting ? renderer.xr.getCamera(camera) : camera;
  cam.getWorldPosition(head);
  if (head.distanceToSquared(lastPack) > 8 * 8) packNow();
  if (setI !== 0) {
    const syncHead = mat => { const U = mat && mat.userData && mat.userData.u; if (U && U.uHead) U.uHead.value = head; };
    for (const key of Object.keys(synty.matsB)) { syncHead(synty.matsB[key]); syncHead(synty.matsC[key]); }
  }
  renderer.info.reset();
  const gOn = gpuBegin();
  renderer.render(scene, camera);
  gpuEnd(gOn);
  const now = performance.now();
  ftWin.push({ t: now });
  while (ftWin.length && now - ftWin[0].t > 5500) ftWin.shift();
  if (measure) {
    if (ftWin.length >= 2) measure.frames.push(now - ftWin[ftWin.length - 2].t);
    if (now - measure.t0 >= 10000) finishMeasure();
  }
  if (now - lastHud > 100) { lastHud = now; drawOverlay(now); }
}

function poseShot(kind) {
  // kind: stand | mid | air | edge  (fixed cameras for screenshots, not the moving modes)
  let p;
  if (kind === 'mid' || kind === '30m') p = { x: 0, y: 3.2, z: -32, lx: 0, ly: 8, lz: 18 };
  else if (kind === 'air') p = { x: 0, y: 40, z: -90, lx: 0, ly: 8, lz: 0 };
  else if (kind === 'edge' || kind === 'far') p = { x: 0, y: 18, z: -170, lx: 0, ly: 8, lz: 140 };
  else p = { x: 0, y: EYE, z: 0, lx: 6, ly: 8, lz: 22 };
  holdPose = p;
  poseDesktop(p);
  packNow();
  renderer.info.reset();
  renderer.render(scene, camera);
  return { draws: renderer.info.render.calls, tris: renderer.info.render.triangles, treeDraws: currentForest().draws, treeTris: currentForest().tris };
}

function capture(kind) {
  const stats = poseShot(kind);
  const data = renderer.domElement.toDataURL('image/png');
  return Object.assign({ data }, stats);
}

function releaseShot() { holdPose = null; }

function hideUI(on) {
  const v = !on;
  pmesh.visible = v;
  hudEl.style.display = v ? '' : 'none';
  const hint = document.getElementById('hint');
  if (hint) hint.style.display = v ? '' : 'none';
  if (vrBtn) vrBtn.style.display = v ? '' : 'none';
}

function screenshot() {
  return renderer.domElement.toDataURL('image/png');
}

function farLuminance() {
  const canvas = renderer.domElement;
  const w = canvas.width, h = canvas.height;
  const gl = renderer.getContext();
  const pixels = new Uint8Array(w * h * 4);
  gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, pixels); // origin bottom-left
  const isSky = (r, g, b) => b > g + 8 && b > r + 8 && b > 120;
  const ground = { r: 90, g: 104, b: 64 };
  const isGround = (r, g, b) => {
    const dr = r - ground.r, dg = g - ground.g, db = b - ground.b;
    return (dr * dr + dg * dg + db * db) < 38 * 38;
  };
  let topForest = -1;
  for (let y = h - 1; y >= 0; y--) {
    let skyN = 0;
    for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4;
      if (isSky(pixels[i], pixels[i + 1], pixels[i + 2])) skyN++;
    }
    if (skyN / w < 0.62) { topForest = y; break; }
  }
  if (topForest < 0) topForest = Math.floor(h * 0.55);
  const forestH = topForest + 1;
  const bandTop = topForest;
  const bandBot = Math.max(0, Math.floor(topForest - forestH * 0.25));
  let sumAll = 0, nAll = 0, sumTree = 0, nTree = 0;
  for (let y = bandBot; y <= bandTop; y++) {
    for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4;
      const r = pixels[i], g = pixels[i + 1], b = pixels[i + 2];
      if (isSky(r, g, b)) continue;
      const Y = lumaRGB(r, g, b);
      sumAll += Y; nAll++;
      if (!isGround(r, g, b)) { sumTree += Y; nTree++; }
    }
  }
  return {
    width: w, height: h,
    horizonYfromTop: h - 1 - topForest,
    bandFromTop: [h - 1 - bandTop, h - 1 - bandBot],
    bandFrac: { top: (h - 1 - bandTop) / h, bot: (h - 1 - bandBot) / h },
    meanAll: nAll ? sumAll / nAll : 0,
    nAll,
    meanTree: nTree ? sumTree / nTree : 0,
    nTree,
  };
}

function dumpCardAtlasC() {
  const tex = synty.cardAtlasC;
  if (!tex || !tex.image) return null;
  const img = tex.image;
  const { width: W, height: H, data } = img;
  const c = document.createElement('canvas');
  c.width = W; c.height = H;
  const ctx = c.getContext('2d');
  const id = ctx.createImageData(W, H);
  // DataTexture is bottom-up (flipY false); canvas is top-down.
  for (let y = 0; y < H; y++) {
    const src = (H - 1 - y) * W * 4;
    const dst = y * W * 4;
    id.data.set(data.subarray(src, src + W * 4), dst);
  }
  ctx.putImageData(id, 0, 0);
  return c.toDataURL('image/png');
}

window.__TREEBENCH = {
  get ready() { return ready; },
  errors: errs,
  nTrees, nInner, spCount,
  SETS, MODES,
  setSet, setMode,
  get set() { return setI; },
  get mode() { return modeI; },
  poseShot, screenshot, capture, releaseShot, packNow, hideUI,
  farLuminance, dumpCardAtlasC,
  startMeasure,
  results,
  get cardMatch() { return synty.cardMatch; },
  stats() {
    const info = renderer.info.render;
    const st = statsLine(performance.now());
    return {
      set: SETS[setI], mode: MODES[modeI], msaa,
      fps: st.fps, avg: st.avg, p1: st.p1, gpuMs,
      draws: info.calls, tris: info.triangles,
      treeDraws: currentForest().draws, treeTris: currentForest().tris,
      nTrees, nInner, spCount, results: results.slice(),
      errors: errs.slice(),
    };
  },
};

window.__ready = false;

(async function boot() {
  try {
    loadEl.textContent = 'Loading current trees…';
    await loadGameTrees();
    loadEl.textContent = 'Loading Synty trees…';
    await loadSynty();
    setSet(0);
    setMode(0);
    packNow();
    // Warm programs (each set once) so the first headset measurement is clean.
    for (let i = 0; i < 3; i++) { setSet(i); poseShot('stand'); poseShot('mid'); poseShot('air'); }
    setSet(0); poseShot('stand');
    loadEl.classList.add('hidden');
    ready = true;
    window.__ready = true;
    renderer.setAnimationLoop(loop);
  } catch (e) {
    hookErr(e && e.stack ? e.stack : e);
    loadEl.textContent = 'Failed to load: ' + (e && e.message ? e.message : e);
    window.__ready = true;
  }
})();

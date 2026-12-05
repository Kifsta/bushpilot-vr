// 3D LOD forest for the wildlife branch. TREE3D=0 (or ?tree3d=0) reverts to the
// existing cone / sprite forest instantly. Same placements, density and scale as
// the billboard forest (sprite CHUNKS after rd2Clear). Far range uses 3D-derived
// impostors (raw albedo + camera-space normal atlas, lit with the world's VL +
// height fog). No credit spend; no new save keys.
//
// 2D billboard types (4-cell tree atlas + 4-cell bush atlas) and TREE3D map:
//   FOREST2D L[0]  4-tier spruce #284d2e/#1b3822  -> conifer  (3% birch, 5% snag)
//   FOREST2D L[1]  5-tier spruce #2d5532/#1f3f26  -> conifer2 (same mix)
//   FOREST2D L[2]  deciduous     #55803a/#3f6430  -> birch    (4% snag)
//   FOREST2D L[3]  deciduous     #6f8a34/#556c28  -> birch, yellow-green tint (4% snag)
//   BUSH2D   0..3  shrub/juniper/berry/sage       -> stay 2D (ground clutter)
// Lighting: 2D cards use normals-up, so a Lambert 3D tree reads much darker in
// VR (undersides, trunks, inner volume). Mesh + impostor mix toward that
// billboard light and apply a modest gain so the stand matches or slightly
// exceeds the 2D cards under the same sun / hemi, with fades still matched.
// Snags use uniform scale from the placement height (the 2D card they replace
// is a live-tree billboard, and a per-axis fit was blowing up the flared base).
// Other species still stretch XZ to the card so crowns match the 2D footprint.
// Each tree gets a deterministic world yaw (and a little lean / scale jitter)
// so stands do not all face one way; impostors pick the atlas view relative to
// that yaw. Impostor quads are cylindrical (world-up, yaw-only) so they do not
// tilt with the player's head roll. 2D crossed-quads were already world-upright.

import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const SPECIES = ['conifer', 'conifer2', 'birch', 'snag'];
const N_LOD = 5;
const COLS = 16, ROWS = 5, N_YAW = 8, N_VIEWS = 17;   // v1.31.4 68 views fit 5 rows: the atlas is 4096x1280 (was 4096x2048 with 3 empty rows)
const HYST = 12;                      // m: a LOD is kept this far outside its fade band; > camera step per pack (8 m) + lodScale shift (< 4 m / pack)
const CELL = 256, CELL_OFF = 2048, CELL_MUL = 8192;   // v1.31.13 cell number keys: (cx + 2048) * 8192 + (cz + 2048)
const MK = [0, 1, 2, 3].map(s => [0, 1, 2, 3, 4].map(l => s + '_' + l));   // v1.31.13 the 's_l' mesh keys, built once
// v1.31.117 r13 (Neil: 'the mesh and textures flicker 20-30 m away, fine under 20'): the first swap, the full 1500-tri tree to the 840-tri one,
// was at 22-40 m (x lodScale, so 8-40 m) and its leaf shapes differ, so the dither read as a flicker on every tree you walk past. LOD 0 now keeps its
// own full-size, never-scaled band (NEAR0, 68-92 m: with the +-12 % per-tree jitter nothing swaps under ~60 m) and the budget scale only compresses the
// bands BEYOND it (see applyScale), so the near ring never moves with auto quality, density or altitude either.
const NEAR0 = [68, 92];
const BASE_OUT = [
  NEAR0,
  [100, 135],
  [150, 195],
  [210, 265],
  [285, 370],
];
// v1.30.3 pop-in fix: the old per-LOD rank caps (36/80/120/200/320) and the hard triangle budget demoted the
// farthest trees of a LOD to the next one with NO fade, and the set changed on every repack: dense forest
// flickered (hundreds of 3D <-> impostor and LOD swaps a minute at 120-370 m). Now the cost is held by ONE
// smooth LOD radius scale (lodScale, in pack): every tree keeps a distance-driven dither fade, so a budget
// change moves the fade bands, it never swaps a tree. BUF is only the instance-buffer size per mesh.
const BUF = [128, 640, 800, 1200, 1400];
const TRI_BUDGET = 220000;            // cost the scale holds (the old hard cap was 240k but sat on top of the pops; the estimate runs ~5 % low in a ramp)
const TRI_L = [1500, 800, 450, 250, 120];   // mean tris per tree at each LOD (all species within 1 %)
const SCALE_MIN = 0.35, SCALE_DOWN = 0.4, SCALE_UP = 0.05, SCALE_STEP = 0.015;   // lodScale: shrink <= 40 %/s, grow <= 5 %/s, never more than 1.5 % per pack (a band edge moves <= 7 m per pack)
const LOOK_S = [2, 4], LOOK_MAX = 300;   // lookahead for the budget: seconds ahead (cost is the max over now + these), max metres per axis
const TD_RATE = 0.3, LK_RATE = 0.3, DYN_STEP = 0.012;   // auto-quality steps (DYN.tk density, DYN.lk far reach) are slewed (per second, and <= 0.012 per pack: the far band then moves < 35 m, the keep fade < 15 %), so a step is a few-second dissolve, not a pop of thousands of trees
// v1.31.27 per-tree LOD distance jitter: every tree switches LOD at its own distance (d * JIT_F, +-12 %), so the
// switches are spread over a ~25 % deep zone instead of one ring round the player. The factor comes from the tree's
// 'keep' number (the same Float32 the shader gets as aKeep), so the CPU LOD choice and the shader fade agree.
const JIT = 0.12;
const JIT_GLSL = 'd *= 1.0 + ' + JIT.toFixed(3) + ' * (2.0 * fract(aKeep * 97.0 + 0.37) - 1.0);   // per-tree LOD distance jitter, same as jitF() in tree3d.js';
function jitF(keep) { const u = keep * 97 + 0.37; return 1 + JIT * (2 * (u - Math.floor(u)) - 1); }
const HB = 256, BW = 2.5;             // distance histogram (640 m of 2.5 m bins) for the cost estimate
const UNIT_H = [10.5, 10.5, 9.0, 10.0];

const api = {
  ready: false,
  n: 0,
  draws: 0,
  tris: 0,
  packed: {},
  hotspot: null,
  forceLod: null,                       // QA only: draw every tree in this LOD (0-4, 5 = impostor), no fade
  qa: null,
  qaTick: null,
  tick,
  pack,
  stats,
  setEnabled,
  kick,
  setLook,
  look,
  setModels,
  models: 0,                           // v1.31.118 0 = Classic (Quaternius) trees, 1 = Synty (Tree models setting)
  synty: 0,                            // 0 not loaded, 1 loading, 2 ready, -1 failed
};

let ctx = null;
let enabled = true;
let kickF = 0;   // v1.31.114 r12 a settings change (or the menu closing) asks for a repack now. v1.31.117: only a settings change snaps density + bands (one frame, not a ~15 s shimmer of dissolving trees); closing the menu just repacks
let kickSnap = 0;
function kick(snap) { kickF = 1; if (snap) kickSnap = 1; }
// v1.31.118 Tree models setting (GFX.tmod: 0 CLASSIC, 1 SYNTY). Synty is a separate module, fetched only when it is first chosen. The switch
// is a snap repack (like a density change): the whole forest is rebuilt in one frame, no reload, no story restart.
let syn = null, synWant = 0, modelsMode = 0, synLoad = null;
async function setModels(m) {
  m = m ? 1 : 0;
  synWant = m;
  if (!api.ready || !ctx) return;
  if (m && !syn && !synLoad) {
    api.synty = 1;
    if (ctx.say) ctx.say('SYNTY TREES: LOADING');
    synLoad = (async () => {
      try {
        const mod = await import('./tree3d-synty.js');
        syn = await mod.loadSynty({ ctx, T: trees, meta, SPECIES, hashK, writeTRS, uSet, NEAR_A, NEAR_B, JIT, JIT_GLSL });
        for (const k in syn.mats) mats[k] = syn.mats[k];
        api.synty = 2;
        if (ctx.bootLog) ctx.bootLog('tree3d: Synty tree models ready');
      } catch (e) {
        syn = null; api.synty = -1; synWant = 0;
        if (ctx.bootLog) ctx.bootLog('tree3d: Synty tree models failed: ' + (e && e.message || e), true);
        if (ctx.GFX) ctx.GFX.tmod = 0;
        if (ctx.say) ctx.say('SYNTY TREES FAILED TO LOAD: CLASSIC');
      }
      synLoad = null;
    })();
  }
  if (synLoad) await synLoad;
  const want = synWant && syn ? 1 : 0;
  if (want === modelsMode) return;
  modelsMode = want; api.models = want;
  if (!want && syn) syn.hide();
  kick(true);
}
let trees = null; // SoA
let meshes = {};  // `${s}_${lod}` or 'imp'
let mats = {};
let meta = null;
let triPer = {};
let lastCp = new THREE.Vector3(1e9, 1e9, 1e9);
let packAcc = 0;
let packDt = 0;                       // seconds since the previous pack (tick), for the lodScale slew
let lodScale = 1, lodScaleInit = false;
let gS = null, tkS = 1, lkS = 1;      // slewed tree density setting (GFX.trees), the auto-quality thinning (DYN.tk) and far-reach factor (DYN.lk)
// v1.31.79 (round 6): auto quality (DYN.tk) only thins trees BEYOND NEAR_A..NEAR_B metres. It used to dissolve trees at every distance, so whenever auto quality stepped (or bounced) the trees round you, 5-70 m away, faded out and back in: the 'close trees flicker'. Your own Tree density setting still applies everywhere.
const NEAR_A = 70, NEAR_B = 150;
function tdAt(d) { const u = clamp((d - NEAR_A) / (NEAR_B - NEAR_A), 0, 1), s = u * u * (3 - 2 * u); return gS * (1 + (tkS - 1) * s); }   // = mix(uTN, uTD, smoothstep(NEAR_A, NEAR_B, d)) in the shaders
const distHist = new Float32Array(HB), aheadHist = LOOK_S.map(() => new Float32Array(HB)), farA = LOOK_S.map(() => 0);
const _cp = new THREE.Vector3();
const _look = new THREE.Vector3();

function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }

// v1.31.99 (round 8, close-tree flicker) The fade-band and density uniforms used to jump at every pack (~3 times a second): in a
// dense stand the LOD radius scale moves a little each pack, so every tree inside a fade band changed its dither cells at once,
// a sparkle at the pack rate. Now a pack sets a target and tick() glides each uniform there over GLIDE_T seconds. The CPU
// lists already reach HYST (12 m) past each band, more than one pack's band shift (< 7 m), so the glide never outruns them.
const GLIDE_T = 0.35;
const uGl = new Map();
let uInit = false;
function uSet(u, v, snap) {
  if (snap || Math.abs(u.value) > 1e8 || Math.abs(v) > 1e8) { u.value = v; uGl.delete(u); return; }
  if (u.value === v) { uGl.delete(u); return; }
  uGl.set(u, { from: u.value, to: v, t: 0 });
}
function uGlide(dt) {
  if (!uGl.size) return;
  for (const [u, g] of uGl) {
    g.t = Math.min(1, g.t + dt / GLIDE_T);
    u.value = g.from + (g.to - g.from) * g.t;
    if (g.t >= 1) uGl.delete(u);
  }
}

function hash01(x, z) {
  const h = Math.sin(x * 12.9898 + z * 78.233) * 43758.5453;
  return h - Math.floor(h);
}

function hashK(x, z, k) {
  const h = Math.sin(x * 12.9898 + z * 78.233 + k * 47.391) * 43758.5453;
  return h - Math.floor(h);
}

function mixSpecies(list, x, z) {
  const u = hash01(x, z);
  if (list <= 1) {
    if (u < 0.03) return 2; // birch
    if (u < 0.08) return 3; // snag
    return list;            // conifer / conifer2
  }
  return u < 0.04 ? 3 : 2;  // L2+L3: 96% birch, 4% snag
}

function scaledBands(agl, D, LA) {
  const u = clamp((agl - 15) / 260, 0, 1);
  const wS = 1 + 0.40 * u;
  const midS = 1 - 0.22 * u;
  const sc = D;
  const bands = BASE_OUT.map(([a, b], l) => {
    if (!l && api.near0) { a = api.near0[0]; b = api.near0[1]; }   // QA override
    const mid = 0.5 * (a + b) * (l ? midS : 1) * sc;
    const w = (b - a) * (l ? wS : 1) * sc;
    return { outS: Math.max(8, mid - 0.5 * w), outE: mid + 0.5 * w };
  });
  // fade bands must not overlap: where one LOD is still dithering out the next must already be solid behind it
  // (the altitude widening of the bands made them overlap above ~100 m agl, leaving see-through trees)
  for (let l = 1; l < 5; l++) {
    if (bands[l].outS < bands[l - 1].outE) bands[l].outS = bands[l - 1].outE;
    if (bands[l].outE < bands[l].outS + 6) bands[l].outE = bands[l].outS + 6;
  }
  const far = 2600 * LA * D;
  bands.push({ outS: far * (2200 / 2600), outE: far * (2800 / 2600) });
  return bands;
}

// v1.31.117 r13 the budget scale compresses the bands beyond LOD 0's end only (LOD 0 never moves); returns new {outS, outE} for LODs 0-4
function applyScale(b, sc) {
  const o = [{ outS: b[0].outS, outE: b[0].outE }], n0 = b[0].outE;
  for (let l = 1; l < 5; l++) { let S = n0 + (b[l].outS - n0) * sc, E = n0 + (b[l].outE - n0) * sc; if (S < o[l - 1].outE) S = o[l - 1].outE; if (E < S + 6) E = S + 6; o.push({ outS: S, outE: E }); }
  return o;
}

// Which LODs a tree at distance d must be drawn in (stateless, no hysteresis state to go stale): LOD l is
// needed from the start of the band before it (it backs that LOD up while it dithers out) to its own band end.
// Both ends are widened by HYST, more than the camera moves between packs (8 m), so a tree is never caught
// between packs with a fading LOD and no LOD behind it. Returns lo | hi << 4 (LOD 5 = impostor); lo <= hi.
function lodRange(d, bands) {
  let lo = 5, hi = 0;
  for (let l = 0; l < 5; l++) if (d <= bands[l].outE + HYST) { lo = l; break; }
  for (let l = 1; l < 5; l++) if (d >= bands[l - 1].outS - HYST) hi = l;
  if (d >= bands[4].outS - HYST) hi = 5;
  return lo | (hi << 4);
}

function writeTRS(arr, i, x, y, z, yaw, sx, sy, sz, leanA, lean) {
  const cy = Math.cos(yaw), syw = Math.sin(yaw);
  // Ry(yaw): X=(c,0,-s), Z=(s,0,c)
  let r00 = cy, r01 = 0, r02 = syw;
  let r10 = 0, r11 = 1, r12 = 0;
  let r20 = -syw, r21 = 0, r22 = cy;
  if (lean && Math.abs(lean) > 1e-6) {
    const ax = Math.cos(leanA || 0), az = Math.sin(leanA || 0);
    const cl = Math.cos(lean), sl = Math.sin(lean), ic = 1 - cl;
    // Rodrigues about world-horizontal axis (ax,0,az), applied after yaw
    const l00 = cl + ax * ax * ic, l01 = -az * sl, l02 = ax * az * ic;
    const l10 = az * sl, l11 = cl, l12 = -ax * sl;
    const l20 = az * ax * ic, l21 = ax * sl, l22 = cl + az * az * ic;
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

function makeMeshMaterial() {
  const G = ctx.GFX, S = ctx.SWAY;
  const mat = new THREE.ShaderMaterial({
    lights: false,
    fog: true,
    vertexColors: true,
    uniforms: {
      vlS: ctx.VL.vlS, vlG: ctx.VL.vlG, vlC: ctx.VL.vlC, vlD: ctx.VL.vlD,
      uOutS: { value: 0 }, uOutE: { value: 1 }, uTD: { value: 1 }, uTN: { value: 1 },
      uInS: { value: -2 }, uInE: { value: -1 },
      uSwT: S.t, uSwK: S.k,
      uSwH: { value: 10.5 }, uSwA: { value: 0.09 }, uSwB: { value: 0 }, uSwF: { value: 1.25 },
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() },
      fogNear: { value: 1 },
      fogFar: { value: 8000 },
      fogDensity: { value: 0 },
      uFill: { value: 0.62 },
      uGain: { value: 1.32 },
    },
    vertexShader: /* glsl */`
      attribute vec3 aTint;
      attribute float aKeep;
      uniform float uTD, uTN;
      uniform float uOutS, uOutE;
      uniform float uInS, uInE;   // v1.31.99 the band of the LOD before this one: this LOD dithers IN over it, cell for cell where that one dithers out
      varying float vIn;
      uniform float uSwT, uSwK, uSwH, uSwA, uSwB, uSwF;
      uniform vec3 vlS, vlG, vlC, vlD;
      varying vec3 vColor;
      varying vec3 vTint;
      varying vec3 vN;
      varying vec3 vWorldPos;
      varying float vFade;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vColor = color.rgb;
        vTint = aTint;
        vec3 pos = position;
        #ifdef USE_INSTANCING
          {
            vec3 swP = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
            float swW = clamp((position.y - uSwB) / uSwH, 0.0, 1.0); swW *= swW;
            float swT = uSwT * uSwF + swP.x * 0.043 + swP.z * 0.061;
            float swG = 0.55 + 0.45 * sin(uSwT * 0.23 + swP.x * 0.0041 - swP.z * 0.0027);
            pos.xz += vec2(sin(swT) + 0.35 * sin(swT * 2.7 + 1.3), 0.55 * cos(swT * 0.83 + 0.4)) * (uSwA * uSwK * swG * swW);
          }
        #endif
        vec3 n = normal;
        vec4 wp = vec4(pos, 1.0);
        #ifdef USE_INSTANCING
          n = mat3(instanceMatrix) * n;
          wp = instanceMatrix * wp;
        #endif
        n = mat3(modelMatrix) * n;
        wp = modelMatrix * wp;
        vWorldPos = wp.xyz;
        vN = normalize(n);
        vec3 origin = wp.xyz;
        #ifdef USE_INSTANCING
          origin = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
        #endif
        float d = distance(origin, cameraPosition);
        float dT = smoothstep(${NEAR_A.toFixed(1)}, ${NEAR_B.toFixed(1)}, d);   // v1.31.79 near trees keep the full density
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
      uniform vec3 vlS, vlG, vlC, vlD;
      uniform float uFill, uGain;
      varying vec3 vColor;
      varying vec3 vTint;
      varying vec3 vN;
      varying vec3 vWorldPos;
      varying float vFade;
      varying float vIn;
      vec3 toLinear(vec3 c) {
        bvec3 cutoff = lessThanEqual(c, vec3(0.04045));
        vec3 lo = c / 12.92;
        vec3 hi = pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4));
        return mix(hi, lo, vec3(cutoff));
      }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);   // v1.31.117 r13 0.12 m cells (was 0.32 m: the dither cells were 18 px wide at 20 m)
        int x = int(mod(f.x, 8.0));
        int y = int(mod(f.y, 8.0));
        int v = 0;
        int xx = x, yy = y;
        int bit = 1;
        for (int k = 0; k < 3; k++) {
          v += ((xx & 1) ^ (yy & 1)) * (bit << 1);
          v += (xx & 1) * bit;
          xx >>= 1; yy >>= 1; bit <<= 2;
        }
        return (float(v) + 0.5) / 64.0;
      }
      void main() {
        if (vFade < 0.02) discard;
        if (vFade < 0.999 && vFade < worldDither(vWorldPos)) discard;
        if (vIn < 0.999 && vIn <= 1.0 - worldDither(vWorldPos)) discard;   // v1.31.99 (round 8) the complement of the outgoing LOD's dither: one LOD per cell, never two solid LODs on top of each other
        vec3 n = normalize(vN);
        float fol = smoothstep(0.02, 0.07, vColor.g - vColor.r);   // v1.31.4 the yellow-green tint is for leaves only; bark (never green-dominant) stays plain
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
    side: THREE.DoubleSide,
    transparent: false,
    depthWrite: true,
  });
  return mat;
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
    lights: false,
    fog: true,
    uniforms: {
      vlS: ctx.VL.vlS, vlG: ctx.VL.vlG, vlC: ctx.VL.vlC, vlD: ctx.VL.vlD,
      uMap: { value: tex }, uNMap: { value: ntex },
      uOutS: { value: 0 }, uOutE: { value: 1 }, uTD: { value: 1 }, uTN: { value: 1 },
      uInS: { value: -2 }, uInE: { value: -1 },   // v1.31.114 r12 the last 3D LOD's band: the card dithers IN over it, cell for cell where that LOD dithers out (it was drawn solid under a still-solid 3D tree from 12 m before the band)
      uCols: { value: COLS }, uRows: { value: ROWS },
      uNViews: { value: N_VIEWS }, uNYaw: { value: N_YAW },
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() },
      fogNear: { value: 1 },
      fogFar: { value: 8000 },
      fogDensity: { value: 0 },
      uFill: { value: 0.62 },
      uGain: { value: 1.32 },
    },
    vertexShader: /* glsl */`
      attribute float aSpecies;
      attribute vec3 aTint;
      attribute float aYaw;
      attribute float aKeep;
      uniform float uTD, uTN;
      uniform float uOutS, uOutE;
      uniform float uInS, uInE;
      varying float vIn;
      varying float vSpecies;
      varying vec3 vTint;
      varying float vYaw;
      varying float vFade;
      varying vec3 vTreeCenter;
      varying vec2 vQuad;
      varying vec3 vBillRight;
      varying vec3 vBillUp;
      varying vec3 vBillFwd;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vSpecies = aSpecies;
        vTint = aTint;
        vYaw = aYaw;
        vec3 instPos = vec3(0.0);
        float instSX = 1.0, instSY = 1.0;
        #ifdef USE_INSTANCING
          instPos = (instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
          instSX = length(instanceMatrix[0].xyz);
          instSY = length(instanceMatrix[1].xyz);
        #endif
        vTreeCenter = (modelMatrix * vec4(instPos, 1.0)).xyz;
        vec3 worldUp = vec3(0.0, 1.0, 0.0);
        vec3 toCam = cameraPosition - vTreeCenter;
        vec3 toCamXZ = vec3(toCam.x, 0.0, toCam.z);
        float xzLen = length(toCamXZ);
        // Cylindrical billboard: face the camera in yaw only, stay world-upright
        // (does not inherit the headset's roll). right = worldUp × toCamXZ.
        vec3 billRight = (xzLen > 1.0e-5) ? normalize(cross(worldUp, toCamXZ)) : vec3(1.0, 0.0, 0.0);
        vec3 billFwd = (xzLen > 1.0e-5) ? (toCamXZ / xzLen) : vec3(0.0, 0.0, 1.0);
        vBillRight = billRight;
        vBillUp = worldUp;
        vBillFwd = billFwd;
        vQuad = position.xy;
        vec3 worldPos = vTreeCenter + position.x * billRight * instSX + position.y * worldUp * instSY;
        float d = distance(vTreeCenter, cameraPosition);
        float dT = smoothstep(${NEAR_A.toFixed(1)}, ${NEAR_B.toFixed(1)}, d);
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vFade *= clamp((mix(uTN, uTD, dT) * 1.08 - aKeep) / 0.08, 0.0, 1.0);
        vIn = smoothstep(uInS, uInE, d * (1.0 + ${JIT.toFixed(3)} * (2.0 * fract(aKeep * 97.0 + 0.37) - 1.0)));   // same per-tree jitter as the LOD meshes' bands
        vec4 mvPosition = viewMatrix * vec4(worldPos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }
    `,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform vec3 vlS, vlG, vlC, vlD;
      uniform float uFill, uGain;
      uniform sampler2D uMap;
      uniform sampler2D uNMap;
      uniform float uCols, uRows, uNViews, uNYaw;
      varying float vSpecies;
      varying vec3 vTint;
      varying float vYaw;
      varying float vFade;
      varying float vIn;
      varying vec3 vTreeCenter;
      varying vec2 vQuad;
      varying vec3 vBillRight;
      varying vec3 vBillUp;
      varying vec3 vBillFwd;
      vec3 toLinear(vec3 c) {
        bvec3 cutoff = lessThanEqual(c, vec3(0.04045));
        vec3 lo = c / 12.92;
        vec3 hi = pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4));
        return mix(hi, lo, vec3(cutoff));
      }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);   // v1.31.117 r13 0.12 m cells (was 0.32 m: the dither cells were 18 px wide at 20 m)
        int xx = int(mod(f.x, 8.0));
        int yy = int(mod(f.y, 8.0));
        int v = 0; int bit = 1;
        for (int k = 0; k < 3; k++) {
          v += ((xx & 1) ^ (yy & 1)) * (bit << 1);
          v += (xx & 1) * bit;
          xx >>= 1; yy >>= 1; bit <<= 2;
        }
        return (float(v) + 0.5) / 64.0;
      }
      vec2 cellUv(int viewIndex, vec2 local) {
        int base = int(vSpecies + 0.5) * int(uNViews + 0.5) + viewIndex;
        int col = base % int(uCols + 0.5);
        int row = base / int(uCols + 0.5);
        vec2 inset = vec2(0.5 / (uCols * 256.0), 0.5 / (uRows * 256.0));
        return (vec2(float(col), float(row)) + clamp(local, inset * vec2(uCols, uRows), vec2(1.0) - inset * vec2(uCols, uRows))) / vec2(uCols, uRows);
      }
      vec4 sampleView(int viewIndex, vec2 local) { return texture2D(uMap, cellUv(viewIndex, local)); }
      vec3 sampleN(int viewIndex, vec2 local) { return texture2D(uNMap, cellUv(viewIndex, local)).rgb * 2.0 - 1.0; }
      void main() {
        vec2 local = vQuad + 0.5;
        vec3 dir = normalize(cameraPosition - vTreeCenter);
        float elev = asin(clamp(dir.y, 0.0, 1.0));
        // Atlas views were baked with the tree at identity yaw; subtract the
        // instance yaw so a rotated mesh fades to the matching impostor cell.
        float yaw = atan(dir.x, dir.z) - vYaw;
        if (yaw < 0.0) yaw += 6.28318530718;
        yaw = mod(yaw, 6.28318530718);
        float yawF = yaw / 6.28318530718 * uNYaw;
        int y0 = int(floor(yawF));
        if (y0 < 0) y0 += int(uNYaw);
        y0 = y0 % int(uNYaw);
        int y1 = (y0 + 1) % int(uNYaw);
        float yt = fract(yawF);
        float e8 = 0.13962634;
        float e45 = 0.78539816;
        float e90 = 1.57079633;
        float w = 0.105;
        float mid845 = 0.5 * (e8 + e45);
        float mid4590 = 0.5 * (e45 + e90);
        float ecoord;
        if (elev < mid4590) ecoord = smoothstep(mid845 - w, mid845 + w, elev);
        else ecoord = 1.0 + smoothstep(mid4590 - w, mid4590 + w, elev);
        int e0 = int(floor(ecoord));
        if (e0 > 1) e0 = 1;
        int e1 = e0 + 1;
        if (e1 > 2) e1 = 2;
        float et = clamp(ecoord - float(e0), 0.0, 1.0);
        vec2 topLocal = local;
        if (e0 == 1 || e1 == 2) {
          vec2 upXZ = normalize(vec2(vBillRight.x, vBillRight.z) + 1e-5);
          float ang = atan(upXZ.x, -upXZ.y);
          float c = cos(ang), s = sin(ang);
          vec2 p = local - 0.5;
          topLocal = vec2(c * p.x - s * p.y, s * p.x + c * p.y) + 0.5;
        }
        int vA0, vA1, vB0, vB1;
        vec2 lA = local, lB = local;
        if (e0 == 0) { vA0 = y0; vA1 = y1; } else if (e0 == 1) { vA0 = 8 + y0; vA1 = 8 + y1; } else { vA0 = 16; vA1 = 16; lA = topLocal; }
        if (e1 == 0) { vB0 = y0; vB1 = y1; } else if (e1 == 1) { vB0 = 8 + y0; vB1 = 8 + y1; } else { vB0 = 16; vB1 = 16; lB = topLocal; }
        vec4 tex = mix(mix(sampleView(vA0, lA), sampleView(vA1, lA), yt), mix(sampleView(vB0, lB), sampleView(vB1, lB), yt), et);
        vec3 nc = mix(mix(sampleN(vA0, lA), sampleN(vA1, lA), yt), mix(sampleN(vB0, lB), sampleN(vB1, lB), yt), et);
        float a = clamp((tex.a - 0.38) / max(fwidth(tex.a), 1e-4) + 0.5, 0.0, 1.0);
        if (vFade < 0.999) a *= step(worldDither(vTreeCenter + vec3(vQuad, 0.0) * 4.0), vFade);
        if (vIn < 0.999) a *= step(1.0 - worldDither(vTreeCenter + vec3(vQuad, 0.0) * 4.0), vIn - 1e-4);
        if (a < 0.5) discard;
        float fol = smoothstep(0.02, 0.07, tex.g - tex.r);   // same leaf-only tint as the meshes, so the dissolve does not change colour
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
    side: THREE.DoubleSide,
    transparent: false,
    depthWrite: true,
    alphaToCoverage: !!(ctx.GFX && ctx.GFX.msaa),
  });
  return mat;
}

function geoFrom(gltf) {
  let g = null;
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => { if (o.isMesh && !g) g = o.geometry; });
  if (!g) throw new Error('tree3d: empty glb');
  if (!g.attributes.color && g.attributes.color_0) g.setAttribute('color', g.attributes.color_0);
  return g;
}

function collectPlacements() {
  const chunks = ctx.CHUNKS.filter(k => k.spr && !k.bsh);
  const rec = [];
  for (const k of chunks) {
    let list = -1;
    const nm = (k.im && k.im.name) || '';
    const m = /^FOREST2D_(\d)/.exec(nm);
    if (m) list = +m[1];
    if (list < 0) continue;
    const F = k.full, xz = k.xz, tag = k.tag;
    for (let i = 0; i < k.n; i++) {
      const o = i * 16;
      if (!F[o + 15]) continue; // rd2Clear
      const x = xz[i * 3], y = xz[i * 3 + 1], z = xz[i * 3 + 2];
      const sx = Math.hypot(F[o], F[o + 1], F[o + 2]) || 1;
      const sy = Math.hypot(F[o + 4], F[o + 5], F[o + 6]) || 1;
      const sz = Math.hypot(F[o + 8], F[o + 9], F[o + 10]) || 1;
      const yaw = Math.atan2(F[o + 2] / sx, F[o] / sx);
      const sp = mixSpecies(list, x, z);
      rec.push({ x, y, z, yaw, sx, sy, sz, sp, list, tag: tag ? (tag[i] || 0) : 0 });
    }
  }
  return rec;
}

function buildSoA(rec) {
  const n = rec.length;
  const T = {
    n, x: new Float32Array(n), y: new Float32Array(n), z: new Float32Array(n),
    yaw: new Float32Array(n), leanA: new Float32Array(n), lean: new Float32Array(n),
    scX: new Float32Array(n), scY: new Float32Array(n), scZ: new Float32Array(n), midY: new Float32Array(n),
    sp: new Uint8Array(n), list: new Uint8Array(n), tag: new Uint8Array(n), keep: new Float32Array(n), 
    cells: new Map(),
  };
  const counts = new Map(); // all
  const conCounts = new Map(); // conifer only (L0/L1 species 0/1), for flyover
  for (let i = 0; i < n; i++) {
    const r = rec[i];
    T.x[i] = r.x; T.y[i] = r.y; T.z[i] = r.z;
    // Fresh deterministic yaw over a full turn (the 2D card yaw is only 0..π
    // and crossed quads hid the lack of variation; 3D models have a facing).
    T.yaw[i] = hashK(r.x, r.z, 1) * Math.PI * 2;
    T.leanA[i] = hashK(r.x, r.z, 2) * Math.PI * 2;
    T.lean[i] = hashK(r.x, r.z, 3) * 0.07; // up to ~4°
    T.sp[i] = r.sp; T.list[i] = r.list; T.tag[i] = r.tag;
    T.keep[i] = hash01(r.x, r.z);   // density thinning: tree shown while keep < density (faded over 0.08)
    const spn = meta.species[SPECIES[r.sp]] || {};
    const sm = spn.size_m || [4.6, 4.6, UNIT_H[r.sp]];
    const j = 0.93 + hashK(r.x, r.z, 4) * 0.14;
    // Height scale is shared. Leafy species still stretch XZ to the 2D card
    // so crowns fill the billboard footprint. Snags are much skinnier than the
    // live-tree card they replace; per-axis fit inflated the flared base, so
    // they use uniform scale from height and keep the model's proportions.
    const sy = r.sy / (sm[2] || UNIT_H[r.sp]) * j;
    if (r.sp === 3) {
      T.scX[i] = T.scY[i] = T.scZ[i] = sy;
    } else {
      T.scX[i] = r.sx / (sm[0] || 4.6) * j;
      T.scY[i] = sy;
      T.scZ[i] = r.sz / (sm[1] || 4.6) * j;
    }
    const cy = spn.center_y || (UNIT_H[r.sp] * 0.5);
    T.midY[i] = r.y + cy * T.scY[i];
    const cx = Math.floor(r.x / CELL), cz = Math.floor(r.z / CELL);
    const key = cx + ',' + cz;
    let arr = T.cells.get(key);
    if (!arr) T.cells.set(key, arr = []);
    arr.push(i);
    counts.set(key, (counts.get(key) || 0) + 1);
    if (r.sp <= 1 && (r.tag || 0) < 3) conCounts.set(key, (conCounts.get(key) || 0) + 1);
  }
  // densest CONIFER cell (skip the home-strip neighbourhood) — match the 2D mountain forest, not a valley grove
  let best = 0, bk = null;
  for (const [k, c] of conCounts) {
    const [cx, cz] = k.split(',').map(Number);
    const x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL;
    if (Math.abs(x) < 250 && z > -800 && z < 400) continue;
    if (c > best) { best = c; bk = k; }
  }
  if (bk) {
    const [cx, cz] = bk.split(',').map(Number);
    api.hotspot = { x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL, n: best, cell: bk, kind: 'conifer' };
  }
  // ground camera: on the home strip, looking at the nearest conifer forest edge (the 2D billboard edge)
  {
    let sx = 0, sy = 0, sz = 0, sn = 0;
    for (let i = 0; i < n; i++) {
      if (T.sp[i] > 1 || (T.tag[i] || 0) >= 3) continue;
      const x = T.x[i], z = T.z[i];
      if (Math.abs(x) < 70 && z > -700 && z < 300) continue; // on the strip
      const d = Math.hypot(x - (-25), z - (-9)); // hangar
      if (d < 90 || d > 280) continue;
      sx += x; sy += T.y[i]; sz += z; sn++;
    }
    if (sn > 8) {
      const lx = sx / sn, lz = sz / sn, ly = sy / sn;
      // stand on the strip, 25 m inside the clear, looking at the cluster
      const dx = lx - (-25.5), dz = lz - (-9);
      const len = Math.hypot(dx, dz) || 1;
      const cx = -25.5 + dx / len * 45, cz = -9 + dz / len * 45;
      api.groundView = { x: cx, z: cz, lx, lz, ly, n: sn };
    } else {
      api.groundView = { x: 40, z: 40, lx: 160, lz: 80, ly: 20, n: 0 };
    }
  }
  // One close-up tree per species (near the home-strip forest edge) for trunk QA.
  {
    const hx = -25.5, hz = -9;
    api.trunkView = [null, null, null, null];
    const bestD = [1e9, 1e9, 1e9, 1e9];
    for (let i = 0; i < n; i++) {
      if ((T.tag[i] || 0) >= 3) continue;
      const s = T.sp[i];
      const d = Math.hypot(T.x[i] - hx, T.z[i] - hz);
      if (d < 80 || d > 420) continue;
      if (d < bestD[s]) { bestD[s] = d; api.trunkView[s] = i; }
    }
  }
  // freeze cell lists as Int32Array
  for (const [k, arr] of T.cells) T.cells.set(k, Int32Array.from(arr));
  T.cellsN = new Map();   // v1.31.13 the same cells under a number key (no 'x,z' string per cell per pack)
  for (const [k, arr] of T.cells) { const c = k.indexOf(','); T.cellsN.set((+k.slice(0, c) + CELL_OFF) * CELL_MUL + (+k.slice(c + 1) + CELL_OFF), arr); }
  T._wr = new Uint8Array(n);   // v1.31.13 bit l = tree already written into LOD l this pack (was a Set of ~thousands of keys per pack)
  T._idx = new Int32Array(n);
  T._d = new Float32Array(n);
  T._lodA = new Int8Array(n);
  T._lodB = new Int8Array(n);
  T._bucket = [[], [], [], [], [], []];
  return T;
}

async function loadAssets() {
  const loader = new GLTFLoader();
  const texL = new THREE.TextureLoader();
  const base = 'wildlife/glb/';
  const jobs = [];
  for (const sp of SPECIES) {
    for (let l = 0; l < N_LOD; l++) {
      jobs.push(new Promise((res, rej) => loader.load(base + sp + '_lod' + l + '.glb', res, undefined, rej)));
    }
  }
  jobs.push(fetch(base + 'forest_impostor_meta.json').then(r => r.json()));
  jobs.push(new Promise((res, rej) => texL.load(base + 'forest_impostor.png', res, undefined, rej)));
  jobs.push(new Promise((res, rej) => texL.load(base + 'forest_impostor_n.png', res, undefined, rej)));
  const out = await Promise.all(jobs);
  const glbs = out.slice(0, SPECIES.length * N_LOD);
  meta = out[SPECIES.length * N_LOD];
  const alb = out[SPECIES.length * N_LOD + 1];
  const nrm = out[SPECIES.length * N_LOD + 2];
  return { glbs, alb, nrm };
}

function makeMeshes(glbs, alb, nrm) {
  const scene = ctx.scene;
  // one material per LOD (shared), sway height set to a mid unit so all species breathe a little
  for (let l = 0; l < N_LOD; l++) {
    const m = makeMeshMaterial();
    m.uniforms.uSwH.value = 10.5;
    m.uniforms.uSwA.value = 0.09;
    mats['lod' + l] = m;
  }
  mats.imp = makeImpostorMaterial(alb, nrm);

  for (let s = 0; s < 4; s++) {
    for (let l = 0; l < N_LOD; l++) {
      const g = geoFrom(glbs[s * N_LOD + l]);
      const idx = g.index;
      const tris = idx ? (idx.count / 3) : (g.attributes.position.count / 3);
      triPer[s + '_' + l] = tris;
      const cap = BUF[l]; // one species can take the whole bucket
      const im = new THREE.InstancedMesh(g, mats['lod' + l], cap);
      im.frustumCulled = false;
      im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      im.count = 0;
      im.visible = false;
      im.castShadow = false;
      im.receiveShadow = false;
      im.matrixAutoUpdate = false;
      im.updateMatrix();
      im.userData.noCast = true;
      im.userData.noBatch = true;
      im.name = 'TREE3D_' + SPECIES[s] + '_LOD' + l;
      const tintArr = new Float32Array(cap * 3); tintArr.fill(1);
      const tint = new THREE.InstancedBufferAttribute(tintArr, 3);
      tint.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute('aTint', tint);
      const keepA = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1);
      keepA.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute('aKeep', keepA);
      scene.add(im);
      meshes[s + '_' + l] = im;
    }
  }
  const nImp = Math.min(trees.n, 40000);
  const quad = new THREE.PlaneGeometry(1, 1);
  const aSp = new THREE.InstancedBufferAttribute(new Float32Array(nImp), 1);
  aSp.setUsage(THREE.DynamicDrawUsage);
  quad.setAttribute('aSpecies', aSp);
  const aTnArr = new Float32Array(nImp * 3); aTnArr.fill(1);
  const aTn = new THREE.InstancedBufferAttribute(aTnArr, 3);
  aTn.setUsage(THREE.DynamicDrawUsage);
  quad.setAttribute('aTint', aTn);
  const aKp = new THREE.InstancedBufferAttribute(new Float32Array(nImp), 1);
  aKp.setUsage(THREE.DynamicDrawUsage);
  quad.setAttribute('aKeep', aKp);
  const aYw = new THREE.InstancedBufferAttribute(new Float32Array(nImp), 1);
  aYw.setUsage(THREE.DynamicDrawUsage);
  quad.setAttribute('aYaw', aYw);
  const im = new THREE.InstancedMesh(quad, mats.imp, nImp);
  im.frustumCulled = false;
  im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  im.count = 0;
  im.visible = false;
  im.castShadow = false;
  im.receiveShadow = false;
  im.matrixAutoUpdate = false;
  im.updateMatrix();
  im.userData.noCast = true;
  im.userData.noBatch = true;
  im.name = 'TREE3D_IMPOSTOR';
  scene.add(im);
  meshes.imp = im;
  triPer.imp = 2;
}

function hideLegacy(hide) {
  for (const k of ctx.CHUNKS) {
    if (k.bsh) continue;
    if ((k.spr && !k.bsh) || (k.tree && !k.spr)) {
      if (hide) { k.im.count = 0; k.im.visible = false; }
    }
  }
}


function look() {
  const m = mats.lod0 || mats.imp;
  return m && m.uniforms.uGain ? { fill: m.uniforms.uFill.value, gain: m.uniforms.uGain.value } : null;
}

function setLook(fill, gain) {
  if (fill != null) for (const k in mats) if (mats[k].uniforms.uFill) mats[k].uniforms.uFill.value = fill;
  if (gain != null) for (const k in mats) if (mats[k].uniforms.uGain) mats[k].uniforms.uGain.value = gain;
  return look();
}

function setEnabled(on) {
  enabled = !!on;
  api.enabled = enabled;
  if (!api.ready) return;
  if (!enabled) {
    for (const k in meshes) { meshes[k].count = 0; meshes[k].visible = false; }
    if (syn) syn.hide();
  } else {
    pack();
    hideLegacy(true);
  }
}

function gatherCandidates(cx, cy, cz, maxD) {
  const T = trees;
  const maxC = Math.ceil(maxD / CELL) + 1;
  const c0x = Math.floor(cx / CELL), c0z = Math.floor(cz / CELL);
  let n = 0;
  const idx = T._idx, dArr = T._d;
  const maxD2 = maxD * maxD;
  for (let iz = -maxC; iz <= maxC; iz++) {
    for (let ix = -maxC; ix <= maxC; ix++) {
      const arr = T.cellsN.get((c0x + ix + CELL_OFF) * CELL_MUL + (c0z + iz + CELL_OFF));
      if (!arr) continue;
      for (let j = 0; j < arr.length; j++) {
        const i = arr[j];
        const dx = T.x[i] - cx, dy = T.midY[i] - cy, dz = T.z[i] - cz;
        const d2 = dx * dx + dy * dy + dz * dz;
        if (d2 > maxD2) continue;
        idx[n] = i;
        dArr[i] = Math.sqrt(d2);
        n++;
      }
    }
  }
  return n;
}

function pack() {
  if (!api.ready || !enabled || !trees) return;
  const GFX = ctx.GFX, DYN = ctx.DYN, CHS = ctx.CHS;
  (api.viewCam || ctx.camera).getWorldPosition(_cp);   // v1.31.99 viewCam: the title camera while it is the one drawn
  const th = ctx.terrainHeight || ctx.groundY;
  const agl = Math.max(0, _cp.y - th(_cp.x, _cp.z));
  const D = GFX.dist;
  // auto quality (DYN) and the settings change density / reach in steps: follow them smoothly
  const gT = GFX.trees, kT = DYN && DYN.tk != null ? DYN.tk : 1, lkT = DYN && DYN.lk != null ? DYN.lk : 1;
  if (gS === null || kickSnap) { gS = gT; tkS = kT; lkS = lkT; }
  else { const dtp = clamp(packDt, 0.02, 0.5), st = Math.min(TD_RATE * dtp, DYN_STEP); gS += clamp(gT - gS, -st, st); tkS += clamp(kT - tkS, -st, st); lkS += clamp(lkT - lkS, -Math.min(LK_RATE * dtp, DYN_STEP), Math.min(LK_RATE * dtp, DYN_STEP)); }
  const TD = gS * tkS, TN = gS;   // far density, near density (see tdAt)
  const FD = GFX.fdens | 0, FM = GFX.forest | 0;
  const A = clamp((agl - 200) / 1000, 0, 1);
  const LA = (1 - 0.45 * A) * lkS;
  const bands = scaledBands(agl, D, LA);
  const maxD = bands[5].outE + 40;
  const nC = gatherCandidates(_cp.x, _cp.y, _cp.z, maxD);
  const T = trees, idx = T._idx, dArr = T._d;
  const SYM = modelsMode === 1 && syn ? syn : null;   // v1.31.118 Synty tree models
  const lodA = T._lodA, lodB = T._lodB;
  lodA.fill(-1); lodB.fill(-1);
  const buckets = T._bucket;
  for (let b = 0; b < 6; b++) buckets[b].length = 0;

  // LOD radius scale: estimate the tree cost from a distance histogram of what is shown, and
  // move one smooth scale (shrink fast, grow slowly) so the cost stays at TRI_BUDGET.
  // The far (impostor) band is not scaled. No tree ever changes LOD except through its fade.
  {
    distHist.fill(0);
    let farN = 0;                     // shown trees beyond the 3D LODs: one 2-tri impostor each
    const nearEnd = bands[4].outE + 2 * HYST;
    // where the camera will be in LOOK_S seconds (extrapolated from the last pack): the budget also has to hold there, so
    // the scale starts closing before a fast flyer reaches dense forest, not after (its slew is deliberately gentle)
    let vx = 0, vy = 0, vz = 0;
    if (packDt > 0.02 && lastCp.x < 1e8) { vx = (_cp.x - lastCp.x) / packDt; vy = (_cp.y - lastCp.y) / packDt; vz = (_cp.z - lastCp.z) / packDt; }
    const nA = (vx * vx + vy * vy + vz * vz > 1) ? LOOK_S.length : 0;
    const ax = [], ay = [], az = [];
    for (let a = 0; a < nA; a++) {
      aheadHist[a].fill(0); farA[a] = 0;
      ax[a] = _cp.x + clamp(vx * LOOK_S[a], -LOOK_MAX, LOOK_MAX); ay[a] = _cp.y + clamp(vy * LOOK_S[a], -LOOK_MAX, LOOK_MAX); az[a] = _cp.z + clamp(vz * LOOK_S[a], -LOOK_MAX, LOOK_MAX);
    }
    if (TN > 0) {
      for (let k = 0; k < nC; k++) {
        const i = idx[k], d = dArr[i] * jitF(T.keep[i]);
        const tg = T.tag[i];
        if ((tg === 3 && FD < 1) || (tg === 4 && FD < 2) || (tg === 5 && FD < 3)) continue;
        if (T.keep[i] >= tdAt(dArr[i] - 15) * 1.08) continue;   // (15 m margin: a superset of what the shader shows; the shader does the exact fade)
        if (d >= nearEnd) farN++; else { const b = (d / BW) | 0; if (b < HB) distHist[b]++; }
        for (let a = 0; a < nA; a++) {
          const ex = T.x[i] - ax[a], ey = T.midY[i] - ay[a], ez = T.z[i] - az[a], da = Math.sqrt(ex * ex + ey * ey + ez * ez) * jitF(T.keep[i]);
          if (da >= nearEnd) farA[a]++; else { const b = (da / BW) | 0; if (b < HB) aheadHist[a][b]++; }
        }
      }
    }
    // tris of one tree at distance d: each LOD l is drawn from the start of the band before it
    // (its partner there) to its own band end, both ends widened by the pair hysteresis
    const gTri = (d, bs) => {
      let c = 0, seen = 0;   // (Synty maps two Classic LODs onto one model LOD: it is drawn, and costed, once)
      for (let l = 0; l < 5; l++) {
        const a = l ? bs[l - 1].outS - HYST : -1, e = bs[l].outE + HYST;
        if (d >= a && d <= e) { const m = SYM ? SYM.map[l] : l; if (!(seen & (1 << m))) { seen |= 1 << m; c += SYM ? SYM.triL[m] : TRI_L[l]; } }
      }
      return d >= bs[4].outS - HYST ? c + 2 : c;
    };
    const histCost = (H, fN, sc) => { let c = 2 * fN; const bs = applyScale(bands, sc); for (let b = 0; b < HB; b++) { const h = H[b]; if (h) c += h * gTri((b + 0.5) * BW, bs); } return c; };
    const costAt = (sc) => histCost(distHist, farN, sc);
    const costMax = (sc) => { let c = histCost(distHist, farN, sc); for (let a = 0; a < nA; a++) c = Math.max(c, histCost(aheadHist[a], farA[a], sc)); return c; };
    const solve = (target) => {
      if (costMax(1) <= target) return 1;
      let lo = SCALE_MIN, hi = 1;
      for (let it = 0; it < 12; it++) { const m = 0.5 * (lo + hi); if (costMax(m) > target) hi = m; else lo = m; }
      return lo;
    };
    const sHi = solve(TRI_BUDGET), sLo = solve(TRI_BUDGET * 0.85);
    if (!lodScaleInit) { lodScale = sHi; lodScaleInit = true; }
    else {
      const dtp = clamp(packDt, 0.02, 0.5);
      if (lodScale > sHi) lodScale = Math.max(sHi, lodScale * (1 - Math.min(SCALE_DOWN * dtp, SCALE_STEP)));
      else if (lodScale < sLo) lodScale = Math.min(sLo, lodScale * (1 + Math.min(SCALE_UP * dtp, SCALE_STEP)));
    }
    api.lodScale = lodScale;
    api.costEst = costAt(lodScale);
    if (lodScale < 0.9999) {
      const bs = applyScale(bands, lodScale); for (let l = 0; l < 5; l++) { bands[l].outS = bs[l].outS; bands[l].outE = bs[l].outE; }
    }
  }
  if (TN > 0) {
    for (let k = 0; k < nC; k++) {
      const i = idx[k];
      const tg = T.tag[i];
      // TREE3D matches the 2D ONLY billboard set (tag 1/2 included). fdens tags still follow GFX.fdens.
      if (tg === 3 && FD < 1) continue;
      if (tg === 4 && FD < 2) continue;
      if (tg === 5 && FD < 3) continue;
      if (T.keep[i] >= tdAt(dArr[i] - 15) * 1.08) continue;   // thinned out (the shader dissolves it over keep .. keep + 0.08 of density)
      const d = dArr[i] * jitF(T.keep[i]);
      const r = api.forceLod != null ? (d < (api.forceMax || 262) ? (api.forceLod | (api.forceLod << 4)) : 0x55) : lodRange(d, bands);
      const lo = r & 15, hi = r >> 4;
      lodA[i] = lo; lodB[i] = hi;
      for (let l = lo; l <= hi; l++) buckets[l].push(i);
    }
  }

  if (api.forceLod != null) for (let l = 0; l < 6; l++) bands[l].outS = 1e9;   // QA: no fade
  // v1.31.99 the band / density uniforms glide to the new values over the next pack interval (tick) instead of stepping 3 times a second
  const snap = !uInit || kickSnap || api.forceLod != null || lastCp.x > 1e8 || _cp.distanceToSquared(lastCp) > 60 * 60;
  uInit = true; kickF = 0; kickSnap = 0;
  // Write instances.
  const packed = {};
  for (let s = 0; s < 4; s++) for (let l = 0; l < 5; l++) packed[MK[s][l]] = 0;
  packed.imp = 0;
  const quad = meta.quad;

  // L[3] is the yellower 2D deciduous card (#6f8a34 vs L[2] #55803a). Same birch
  // mesh / impostor, tinted; snags keep a neutral tint.
  const writeTint = (attr, slot, i) => {   // v1.31.13 written out (a 3-element array per instance was garbage)
    const a = attr.array, o = slot * 3;
    if (T.sp[i] === 2 && T.list[i] === 3) { a[o] = 1.26; a[o + 1] = 1.10; a[o + 2] = 0.90; }
    else { a[o] = 1; a[o + 1] = 1; a[o + 2] = 1; }
  };
  const writeMesh = (s, l, i) => {
    const k = MK[s][l];
    const im = meshes[k];
    const slot = packed[k];
    if (slot >= im.instanceMatrix.count) return;
    writeTRS(im.instanceMatrix.array, slot, T.x[i], T.y[i], T.z[i], T.yaw[i], T.scX[i], T.scY[i], T.scZ[i], T.leanA[i], T.lean[i]);
    writeTint(im.geometry.attributes.aTint, slot, i);
    im.geometry.attributes.aKeep.array[slot] = T.keep[i];
    packed[k] = slot + 1;
  };
  const writeImp = (i) => {
    const im = meshes.imp;
    const slot = packed.imp;
    if (slot >= im.instanceMatrix.count) return;
    const sx = quad * 0.5 * (T.scX[i] + T.scZ[i]);
    const sy = quad * T.scY[i];
    writeTRS(im.instanceMatrix.array, slot, T.x[i], T.midY[i], T.z[i], 0, sx, sy, sx);
    im.geometry.attributes.aSpecies.setX(slot, T.sp[i]);
    im.geometry.attributes.aYaw.setX(slot, T.yaw[i]);
    writeTint(im.geometry.attributes.aTint, slot, i);
    im.geometry.attributes.aKeep.array[slot] = T.keep[i];
    packed.imp = slot + 1;
  };

  // Unique write (a tree may be in two buckets, or twice in the same after demote)
  const wr = T._wr; wr.fill(0);
  const mark = (i, lod) => {
    const b = 1 << lod;
    if (wr[i] & b) return false;
    wr[i] |= b;
    return true;
  };
  if (SYM) {
    SYM.reset();
    for (let lod = 0; lod < 6; lod++) for (const i of buckets[lod]) SYM.add(i, lod);
  } else {
    for (let lod = 0; lod < 5; lod++) {
      for (const i of buckets[lod]) {
        if (!mark(i, lod)) continue;
        writeMesh(T.sp[i], lod, i);
      }
    }
    for (const i of buckets[5]) {
      if (!mark(i, 5)) continue;
      writeImp(i);
    }
  }

  let draws = 0, tris = 0;
  for (let s = 0; s < 4; s++) {
    for (let l = 0; l < 5; l++) {
      const k = MK[s][l], im = meshes[k], c = packed[k];
      im.count = c;
      im.visible = c > 0;
      if (c) {
        const M = im.instanceMatrix;
        if (M.addUpdateRange) { M.clearUpdateRanges(); M.addUpdateRange(0, c * 16); }
        M.needsUpdate = true;
        const tn = im.geometry.attributes.aTint;
        if (tn) {
          if (tn.addUpdateRange) { tn.clearUpdateRanges(); tn.addUpdateRange(0, c * 3); }
          tn.needsUpdate = true;
        }
        const kp = im.geometry.attributes.aKeep;
        if (kp.addUpdateRange) { kp.clearUpdateRanges(); kp.addUpdateRange(0, c); }
        kp.needsUpdate = true;
        draws++;
        tris += c * (triPer[k] || 0);
      }
      const U = mats['lod' + l].uniforms;
      uSet(U.uTD, TD, snap); uSet(U.uTN, TN, snap);
      uSet(U.uOutS, bands[l].outS, snap); uSet(U.uOutE, bands[l].outE, snap);
      uSet(U.uInS, (l && api.forceLod == null) ? bands[l - 1].outS : -2, snap);
      uSet(U.uInE, (l && api.forceLod == null) ? bands[l - 1].outE : -1, snap);
    }
  }
  {
    const im = meshes.imp, c = packed.imp;
    im.count = c;
    im.visible = c > 0;
    if (c) {
      const M = im.instanceMatrix;
      if (M.addUpdateRange) { M.clearUpdateRanges(); M.addUpdateRange(0, c * 16); }
      M.needsUpdate = true;
      im.geometry.attributes.aSpecies.needsUpdate = true;
      im.geometry.attributes.aYaw.needsUpdate = true;
      const tn = im.geometry.attributes.aTint;
      if (tn) {
        if (tn.addUpdateRange) { tn.clearUpdateRanges(); tn.addUpdateRange(0, c * 3); }
        tn.needsUpdate = true;
      }
      const kp = im.geometry.attributes.aKeep;
      if (kp.addUpdateRange) { kp.clearUpdateRanges(); kp.addUpdateRange(0, c); }
      kp.needsUpdate = true;
      draws++;
      tris += c * 2;
    }
    const U = mats.imp.uniforms;
    uSet(U.uTD, TD, snap); uSet(U.uTN, TN, snap);
    uSet(U.uOutS, bands[5].outS, snap); uSet(U.uOutE, bands[5].outE, snap);
    uSet(U.uInS, api.forceLod == null ? bands[4].outS : -2, snap); uSet(U.uInE, api.forceLod == null ? bands[4].outE : -1, snap);
  }
  api.bands = bands.map(b => [b.outS, b.outE]);   // QA: the fade bands of this pack (m)
  if (SYM) { const r = SYM.finish(bands, snap, TD, TN, api.forceLod != null, packed); draws += r.draws; tris += r.tris; }
  api.draws = draws;
  api.tris = tris;
  api.packed = packed;
  lastCp.copy(_cp);
}

function tick(dt) {
  if (!api.ready) return;
  if (!enabled) return;
  uGlide(dt || 0);
  (api.viewCam || ctx.camera).getWorldPosition(_cp);   // v1.31.99 viewCam: the title camera while it is the one drawn
  packAcc += dt || 0;
  const moved = _cp.distanceToSquared(lastCp) > 12 * 12;   // v1.31.32 was 8 m / 0.15 s: a pack costs ~3-8 ms (x3-4 on a Quest), 6-7 times a second. The per-frame shader fades use the true camera distance, so a 12 m / 0.35 s old list only decides what is drawn (the lists reach 40 m past the far fade)
  if (moved || packAcc > 0.35 || kickF) {
    packDt = packAcc;
    packAcc = 0;
    pack();
    packDt = 0;
  }
}

function stats() {
  const r = ctx.renderer && ctx.renderer.info && ctx.renderer.info.render;
  return {
    ready: api.ready,
    enabled,
    models: api.models,
    synty: api.synty,
    n: api.n,
    treeDraws: api.draws,
    treeTris: api.tris,
    lodScale: api.lodScale,
    packed: Object.assign({}, api.packed),
    hotspot: api.hotspot,
    sceneDraws: r ? r.calls : 0,
    sceneTris: r ? r.triangles : 0,
  };
}

function setQA(mode, t0, extra) {
  if (!mode) { api.qa = null; api.qaTick = null; return; }
  api.qa = { mode, t: t0 || 0, path: null, roll: 0, sp: 0, ang: 0 };
  if (extra) {
    if (extra.roll != null) api.qa.roll = extra.roll;
    if (extra.sp != null) api.qa.sp = extra.sp;
    if (extra.ang != null) api.qa.ang = extra.ang;
  }
  api.qaTick = function qaTick(dt) {
    const cam = ctx.camera;
    if (cam.parent) cam.parent.remove(cam);
    ctx.scene.add(cam);
    const gy = ctx.groundY || ctx.terrainHeight;
    const hs = api.hotspot || { x: 400, z: -200, n: 0 };
    const mode = api.qa.mode;
    const T = trees;
    if (mode === 'ground') {
      const gv = api.groundView || { x: 40, z: 40, lx: 160, lz: 80, ly: 20 };
      const x = gv.x, z = gv.z;
      const y = gy(x, z) + 1.7;
      cam.position.set(x, y, z);
      cam.up.set(0, 1, 0);
      cam.lookAt(gv.lx, (gv.ly || gy(gv.lx, gv.lz)) + 8, gv.lz);
    } else if (mode === 'trunk') {
      const sp = api.qa.sp | 0;
      const angI = api.qa.ang | 0;
      const i = (api.trunkView && api.trunkView[sp]);
      if (T && i != null) {
        const spn = meta.species[SPECIES[sp]] || {};
        const sm = spn.size_m || [4.6, 4.6, UNIT_H[sp]];
        const H = (sm[2] || UNIT_H[sp]) * T.scY[i];
        const W = Math.max((sm[0] || 4.6) * T.scX[i], (sm[1] || 4.6) * T.scZ[i]);
        const dist = Math.max(6, Math.min(22, Math.max(H * 0.55, W * 1.8)));
        const a = (angI / 3) * Math.PI * 2 + 0.35 + Math.PI;
        const x = T.x[i] + Math.cos(a) * dist;
        const z = T.z[i] + Math.sin(a) * dist;
        const y = T.y[i] + Math.max(1.4, H * 0.14);
        cam.position.set(x, y, z);
        cam.up.set(0, 1, 0);
        cam.lookAt(T.x[i], T.y[i] + H * 0.32, T.z[i]);
      }
    } else if (mode === 'low' || mode === 'high' || mode === 'fly' || mode === 'roll') {
      const agl = (mode === 'high' || mode === 'roll') ? 400 : 120;
      const speed = 60;
      if (!api.qa.path) {
        const x0 = hs.x - 360, z0 = hs.z - 80;
        api.qa.path = { x0, z0, hx: hs.x, hz: hs.z, heading: Math.atan2(80, 360) };
      }
      if (mode !== 'roll') api.qa.t += dt || 0;
      const t = (mode === 'roll') ? (api.qa.t || 5) : api.qa.t;
      const p = api.qa.path;
      const bank = (mode === 'roll') ? (api.qa.roll || 0) : Math.sin(t * 0.35) * 0.18;
      const head = p.heading + ((mode === 'roll') ? 0 : Math.sin(t * 0.25) * 0.12);
      const dist = speed * t;
      const x = p.x0 + Math.cos(head) * dist;
      const z = p.z0 + Math.sin(head) * dist;
      const y = gy(x, z) + agl;
      cam.position.set(x, y, z);
      const ax = x + Math.cos(head) * 340;
      const az = z + Math.sin(head) * 340;
      _look.set(ax, gy(ax, az) + agl * 0.15, az);
      cam.up.set(Math.sin(bank) * Math.sin(head), Math.cos(bank), -Math.sin(bank) * Math.cos(head));
      cam.lookAt(_look);
    } else {
      return;
    }
    cam.updateMatrixWorld(true);
  };
  api.qaTick(0);
}

function setupQA() {
  const q = (typeof location !== 'undefined' && location.search) || '';
  const m = /[?&]treeqa=([a-z0-9]+)/.exec(q);
  if (!m) return;
  const extra = {};
  const roll = /[?&]roll=([-0-9.]+)/.exec(q);
  if (roll) extra.roll = (parseFloat(roll[1]) || 0) * Math.PI / 180;
  const sp = /[?&]sp=([0-9]+)/.exec(q);
  if (sp) extra.sp = parseInt(sp[1], 10);
  const ang = /[?&]ang=([0-9]+)/.exec(q);
  if (ang) extra.ang = parseInt(ang[1], 10);
  setQA(m[1], m[1] === 'roll' ? 5 : 0, extra);
}

export async function init(c) {
  ctx = c;
  api.ctx = c;   // QA handle (camera / lights) for the headless tree shots
  enabled = true;
  api.enabled = true;
  const rec = collectPlacements();
  api.n = rec.length;
  if (ctx.bootLog) ctx.bootLog('tree3d: ' + rec.length + ' placements from sprite chunks');
  const { glbs, alb, nrm } = await loadAssets();
  trees = buildSoA(rec);
  api._trees = trees;   // QA handle
  makeMeshes(glbs, alb, nrm);
  api.ready = true;
  pack();
  hideLegacy(true);
  setupQA();
  if (ctx.GFX && ctx.GFX.tmod === 1) setModels(1);   // v1.31.118 saved choice: the Synty files load in the background, the swap is one frame once they are in
  if (ctx.bootLog) ctx.bootLog('tree3d ready: ' + api.n + ' trees, hotspot ' + (api.hotspot ? api.hotspot.n + ' in cell @' + Math.round(api.hotspot.x) + ',' + Math.round(api.hotspot.z) : 'none') + ', first pack ' + api.draws + ' draws / ' + api.tris + ' tris');
  return api;
}

export { api as tree3d, tick, pack, stats, setEnabled, setQA };
api.setQA = setQA;
export default api;

// 3D bushes and forest-floor / river-bank props for the wildlife branch.
// ?prop3d=0 reverts to the existing 2D bush sprites instantly. The four shrubs
// reuse the BUSH2D placements (same fade 140 / 330). Ferns, stumps, logs,
// boulders, willows and driftwood are placed with a private deterministic RNG
// on terrainHeight, never in water, never in the hangar / truck / strip yard.
// Instanced, vertex-coloured, Lambert + sky-fill (same look as TREE3D). No
// physics, no new save keys, no credit spend.

import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const SPECIES = [
  'leafy_shrub', 'juniper', 'berry_bush', 'sage_scrub',
  'fern_clump', 'fallen_log', 'stump',
  'mossy_boulder_a', 'mossy_boulder_b',
  'willow', 'driftwood', 'reed',
];

// size_m is [X, Z, Y-height] in metres (glTF Y-up). bury is subtracted from
// terrainHeight so the base sits in the ground (sage is already shifted in the mesh).
const SPEC = {
  leafy_shrub:     { kind: 'shrub', near: 55, mid: 140, far: 330, bury: 0.03, cap: [24, 96], sway: 0.035, long: 0 },
  juniper:         { kind: 'shrub', near: 55, mid: 140, far: 330, bury: 0.03, cap: [24, 96], sway: 0.028, long: 0 },
  berry_bush:      { kind: 'shrub', near: 55, mid: 140, far: 330, bury: 0.03, cap: [24, 96], sway: 0.032, long: 0 },
  sage_scrub:      { kind: 'shrub', near: 55, mid: 140, far: 330, bury: 0.00, cap: [24, 96], sway: 0.018, long: 0 },
  fern_clump:      { kind: 'floor', near: 35, mid:  80, far: 240, bury: 0.02, cap: [20, 56], sway: 0.040, long: 0 },
  fallen_log:      { kind: 'chunk', near: 50, mid: 120, far: 330, bury: 0.05, cap: [12, 28], sway: 0,     long: 3.82 },
  stump:           { kind: 'floor', near: 35, mid:  80, far: 240, bury: 0.04, cap: [14, 32], sway: 0,     long: 0 },
  mossy_boulder_a: { kind: 'chunk', near: 50, mid: 120, far: 330, bury: 0.22, cap: [12, 28], sway: 0,     long: 0 },
  mossy_boulder_b: { kind: 'chunk', near: 50, mid: 120, far: 330, bury: 0.28, cap: [10, 24], sway: 0,     long: 0 },
  willow:          { kind: 'tree',  near: 70, mid: 180, far: 400, bury: 0.05, cap: [10, 22], sway: 0.070, long: 0 },
  driftwood:       { kind: 'chunk', near: 50, mid: 120, far: 330, bury: 0.04, cap: [10, 22], sway: 0,     long: 2.80 },
  reed:            { kind: 'floor', near: 30, mid: 110, far: 210, bury: 0.00, cap: [320, 900], sway: 0,    long: 0 },   // v1.31.12 procedural (no GLB), river banks only
};

const TRI_BUDGET = 110000;
const HYST = 8;

const api = {
  ready: false,
  n: 0,
  draws: 0,
  tris: 0,
  packed: {},
  counts: {},
  flagged: ['leafy_shrub'],
  tick,
  pack,
  stats,
  find,
  nearby,
  lookAt,
  setEnabled,
  setQA,
  qaTick: null,
  qa: null,
};

let ctx = null;
let enabled = true;
let props = null;
let meshes = {};
let mats = {};
let triPer = {};
let lastCp = new THREE.Vector3(1e9, 1e9, 1e9);
let lkS = -1;
let packAcc = 0;
const _cp = new THREE.Vector3();
const _look = new THREE.Vector3();

function hashK(x, z, k) {
  const h = Math.sin(x * 12.9898 + z * 78.233 + k * 47.391) * 43758.5453;
  return h - Math.floor(h);
}
function mulRng(sdRef) {
  // sdRef is a one-element array so the caller keeps the seed.
  return () => { sdRef[0] = (sdRef[0] * 16807) % 2147483647; return sdRef[0] / 2147483647; };
}

function writeTRS(arr, i, x, y, z, yaw, sx, sy, sz) {
  const cy = Math.cos(yaw), syw = Math.sin(yaw);
  const o = i * 16;
  arr[o] = cy * sx;   arr[o + 1] = 0;     arr[o + 2] = -syw * sx; arr[o + 3] = 0;
  arr[o + 4] = 0;      arr[o + 5] = sy;    arr[o + 6] = 0;         arr[o + 7] = 0;
  arr[o + 8] = syw * sz; arr[o + 9] = 0;   arr[o + 10] = cy * sz;  arr[o + 11] = 0;
  arr[o + 12] = x;     arr[o + 13] = y;    arr[o + 14] = z;        arr[o + 15] = 1;
}

function makeMeshMaterial(swayAmp, swayH) {
  const S = ctx.SWAY;
  const mat = new THREE.ShaderMaterial({
    lights: false,
    fog: true,
    vertexColors: true,
    uniforms: {
      vlS: ctx.VL.vlS, vlG: ctx.VL.vlG, vlC: ctx.VL.vlC, vlD: ctx.VL.vlD,
      uOutS: { value: 0 }, uOutE: { value: 1 },
      uSwT: S.t, uSwK: S.k,
      uSwH: { value: swayH }, uSwA: { value: swayAmp }, uSwB: { value: 0 }, uSwF: { value: 1.35 },
      toneMappingExposure: { value: 1 },
      fogColor: { value: new THREE.Color() },
      fogNear: { value: 1 },
      fogFar: { value: 8000 },
      fogDensity: { value: 0 },
      uFill: { value: 0.62 },
      uGain: { value: 1.32 },
    },
    vertexShader: /* glsl */`
      uniform float uOutS, uOutE;
      uniform float uSwT, uSwK, uSwH, uSwA, uSwB, uSwF;
      varying vec3 vColor;
      varying vec3 vN;
      varying vec3 vWorldPos;
      varying float vFade;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vColor = color.rgb;
        vec3 pos = position;
        #ifdef USE_INSTANCING
          {
            vec3 swP = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
            float swW = clamp((position.y - uSwB) / max(uSwH, 0.05), 0.0, 1.0); swW *= swW;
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
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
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
      varying vec3 vN;
      varying vec3 vWorldPos;
      varying float vFade;
      vec3 toLinear(vec3 c) {
        bvec3 cutoff = lessThanEqual(c, vec3(0.04045));
        vec3 lo = c / 12.92;
        vec3 hi = pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4));
        return mix(hi, lo, vec3(cutoff));
      }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.32 + p.y * 0.7);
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
        vec3 n = normalize(vN);
        vec3 albedo = toLinear(vColor);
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

// ---- v1.31.12 reeds: procedural, flat-vertex-coloured clumps of thin drooping blades with a few brown cattail heads (replace the willows along rivers)
function reedGeo(lod) {
  const rnd = (() => { let s = 0x2e3d1 + lod * 77; return () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; })();
  const P = [], N = [], C = [], K = [];
  const tri = (a, b, c, ca, cb, cc, cat, up) => {
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    if (up) { if (ny < 0) { nx = -nx; ny = -ny; nz = -nz; } nx *= 0.5; ny = ny * 0.5 + 0.7; nz *= 0.5; const m = Math.hypot(nx, ny, nz); nx /= m; ny /= m; nz /= m; }
    for (const [p, c2] of [[a, ca], [b, cb], [c, cc]]) { P.push(p[0], p[1], p[2]); N.push(nx, ny, nz); C.push(c2[0], c2[1], c2[2]); K.push(cat); }
  };
  const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  const cBase = [0.13, 0.24, 0.07], cMid = [0.24, 0.37, 0.10], cTip = [0.33, 0.44, 0.14], cOlive = [0.30, 0.37, 0.11];
  const HI = lod === 0;
  const rings = HI ? [0, 0.3, 0.6, 0.82, 1] : [0, 0.55, 1];
  // one blade / stalk: base (bx,bz), height H, outward lean direction phi, half width hw
  const blade = (bx, bz, H, phi, lean, hw, tw, cat, droop) => {
    const cx = Math.cos(phi), cz = Math.sin(phi), px = -cz, pz = cx, ct = Math.cos(tw), st = Math.sin(tw);
    const rs = [];
    for (const t of rings) {
      const u = Math.max(0, (t - 0.55) / 0.45), d = lean * Math.pow(t, 1.5) + droop * H * 0.2 * u * u, y = H * t - droop * H * 0.13 * u * u;
      const w = hw * (1 - 0.88 * t), col = t < 0.5 ? mixc(cBase, cMid, t / 0.5) : mixc(cMid, cTip, (t - 0.5) / 0.5);
      const c2 = col.map((v, i) => v + (cOlive[i] - v) * (rnd() < 0.3 ? 0.5 : 0));
      const X = bx + cx * d, Z = bz + cz * d;
      rs.push({ l: [X - px * ct * w, y - st * w, Z - pz * ct * w], r: [X + px * ct * w, y + st * w, Z + pz * ct * w], c: c2, t });
    }
    for (let i = 0; i < rs.length - 1; i++) {
      const A = rs[i], B = rs[i + 1];
      if (i === rs.length - 2) { const tipP = [(B.l[0] + B.r[0]) / 2, (B.l[1] + B.r[1]) / 2, (B.l[2] + B.r[2]) / 2]; tri(A.l, A.r, tipP, A.c, A.c, B.c, cat, 1); }
      else { tri(A.l, A.r, B.r, A.c, A.c, B.c, cat, 1); tri(A.l, B.r, B.l, A.c, B.c, B.c, cat, 1); }
    }
  };
  const nB = HI ? 12 : 6, hwB = HI ? 0.019 : 0.034;
  for (let i = 0; i < nB; i++) {
    const a = (i + rnd() * 0.8) / nB * Math.PI * 2, rr = Math.sqrt(rnd()) * (HI ? 0.3 : 0.22);
    const H = (0.78 + 0.5 * rnd()) * (1 - 0.35 * rr / 0.3), phi = a + (rnd() - 0.5) * 0.7;
    blade(Math.cos(a) * rr, Math.sin(a) * rr, H, phi, 0.07 + 0.2 * H * rnd(), hwB, (rnd() - 0.5) * 1.6, 0, 0.5 + 0.8 * rnd());
  }
  // cattails: a tall straight green stalk topped with a brown seed head; the vertex shader shows them on ~35 % of the clumps
  const nC = HI ? 2 : 1;
  for (let i = 0; i < nC; i++) {
    const a = rnd() * Math.PI * 2, rr = 0.04 + 0.1 * rnd(), bx = Math.cos(a) * rr, bz = Math.sin(a) * rr, Hc = 1.34 + 0.16 * rnd(), lean = 0.04 + 0.08 * rnd(), ph = a + (rnd() - 0.5);
    const lx = Math.cos(ph) * lean, lz = Math.sin(ph) * lean, hw = HI ? 0.009 : 0.014;
    const sTop = Hc * 0.8, ax = bx + lx * 0.64, az = bz + lz * 0.64;   // stalk ribbon (one straight piece) up to the head
    const wx = -Math.sin(ph) * hw, wz = Math.cos(ph) * hw, cg = [0.2, 0.32, 0.1], cg2 = [0.26, 0.38, 0.12];
    tri([bx - wx, 0, bz - wz], [bx + wx, 0, bz + wz], [ax + wx, sTop, az + wz], cBase, cBase, cg2, 1, 1);
    tri([bx - wx, 0, bz - wz], [ax + wx, sTop, az + wz], [ax - wx, sTop, az - wz], cBase, cg2, cg2, 1, 1);
    const hr = HI ? 0.021 : 0.028, hl = HI ? 0.2 : 0.18, sides = HI ? 5 : 4, c0 = [0.25, 0.15, 0.08], c1 = [0.33, 0.2, 0.1];
    const ring = (y, r) => { const o = []; for (let k = 0; k < sides; k++) { const th = k / sides * Math.PI * 2; o.push([ax + Math.cos(th) * r, y, az + Math.sin(th) * r]); } return o; };
    const r0 = ring(sTop, hr * 0.6), r1 = ring(sTop + hl * 0.55, hr), tipP = [ax, sTop + hl, az];
    const band = (ra, rb, ca, cb) => { for (let k = 0; k < sides; k++) { const k2 = (k + 1) % sides; tri(ra[k], ra[k2], rb[k2], ca, ca, cb, 1, 0); tri(ra[k], rb[k2], rb[k], ca, cb, cb, 1, 0); } };
    band(r0, r1, c0, c1);
    const rt = r1; for (let k = 0; k < sides; k++) tri(rt[k], rt[(k + 1) % sides], tipP, c0, c0, c0, 1, 0);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
  g.setAttribute('aCat', new THREE.Float32BufferAttribute(K, 1));
  return g;
}

function reedMaterial() {
  const m = makeMeshMaterial(0, 0.5);
  m.uniforms.uCat = { value: 0.35 };
  m.vertexShader = m.vertexShader
    .replace('varying vec3 vColor;', 'varying vec3 vColor; attribute float aCat; uniform float uCat;')
    .replace('vColor = color.rgb;\n        vec3 pos = position;', `vec3 o0 = vec3(0.0);
        #ifdef USE_INSTANCING
          o0 = vec3(instanceMatrix[3][0], instanceMatrix[3][1], instanceMatrix[3][2]);
        #endif
        float hh = fract(sin(dot(o0.xz, vec2(12.9898, 78.233))) * 43758.5453), h2 = fract(hh * 7.13);
        vColor = color.rgb * vec3(1.0 + 0.2 * h2, 1.0 + 0.04 * h2, 1.0 - 0.12 * h2);
        vec3 pos = (aCat > 0.5 && hh > uCat) ? vec3(0.0) : position;`);
  return m;
}

function geoFrom(gltf) {
  let g = null;
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => { if (o.isMesh && !g) g = o.geometry; });
  if (!g) throw new Error('prop3d: empty glb');
  if (!g.attributes.color && g.attributes.color_0) g.setAttribute('color', g.attributes.color_0);
  if (!g.attributes.color && g.attributes.COLOR_0) g.setAttribute('color', g.attributes.COLOR_0);
  return g;
}

function yardBlocked(x, z) {
  const H = ctx.HANGAR, P = ctx.TRK_PARK;
  if (H && Math.hypot(x - H.x, z - H.z) < 28) return true;
  if (P && Math.hypot(x - P.x, z - P.z) < 12) return true;
  if (ctx.onStrip && ctx.onStrip(x, z, 8)) return true;
  return false;
}

function inWater(x, z) {
  if (ctx.rvWet && ctx.rvWet(x, z)) return true;
  if (ctx.waterDist && ctx.waterDist(x, z) <= 0) return true;
  return false;
}

// Shared hard exclusions (strip, hangar, towns, roads, water, farms) without
// vegBlocked's 4 m water margin, so river-bank props can sit 2–30 m from water.
function hardBlocked(x, z, r) {
  if (yardBlocked(x, z)) return true;
  if (inWater(x, z)) return true;
  if (ctx.vegBlocked) {
    // vegBlocked also rejects waterDist < 4, so only use it off the banks.
    const wd = ctx.waterDist ? ctx.waterDist(x, z) : 99;
    if (wd >= 5 && ctx.vegBlocked(x, z, r || 1)) return true;
  }
  if (ctx.inTown && ctx.inTown(x, z, 15 + (r || 1))) return true;
  if (ctx.rd2Dist && ctx.rd2Dist(x, z) < 2.5) return true;
  if (ctx.FARMS) {
    for (let i = 0; i < ctx.FARMS.length; i++) {
      const F = ctx.FARMS[i];
      if (Math.hypot(x - F[0], z - F[1]) < 30) return true;
    }
  }
  return false;
}

function plantY(x, z, bury, longLen, yaw) {
  const th = ctx.terrainHeight;
  if (!longLen || longLen < 0.6) return th(x, z) - (bury || 0);
  const h = longLen * 0.45;
  const c = Math.cos(yaw), s = Math.sin(yaw);
  // local +X maps to world (cos, 0, -sin) in writeTRS
  const y0 = th(x - c * h, z + s * h);
  const y1 = th(x, z);
  const y2 = th(x + c * h, z - s * h);
  return Math.min(y0, y1, y2) - (bury || 0);
}

function collectShrubs() {
  const rec = [];
  const chunks = (ctx.CHUNKS || []).filter(k => k.bsh);
  for (const k of chunks) {
    const nm = (k.im && k.im.name) || '';
    const m = /^BUSH2D_(\d)/.exec(nm);
    if (!m) continue;
    const sp = +m[1];
    const xz = k.xz, tag = k.tag, n = k.n;
    for (let i = 0; i < n; i++) {
      const x = xz[i * 3], z = xz[i * 3 + 2];
      if (yardBlocked(x, z) || inWater(x, z)) continue;
      const spec = SPEC[SPECIES[sp]];
      const yaw = hashK(x, z, 1) * Math.PI * 2;
      const sc = 0.88 + hashK(x, z, 4) * 0.28;
      const y = plantY(x, z, spec.bury, 0, yaw);
      rec.push({ x, y, z, yaw, sc, sp, tag: tag ? (tag[i] || 0) : 0 });
    }
  }
  return rec;
}

function tryPush(rec, x, z, sp, tag, long) {
  if (hardBlocked(x, z, 1)) return false;
  const ny = ctx.terrainNormal ? ctx.terrainNormal(x, z)[1] : 1;
  if (ny < 0.70) return false;
  const id = SPECIES[sp];
  const spec = SPEC[id];
  // boulders: prefer hills / valleys (not dead-flat ground)
  if (id === 'mossy_boulder_a' || id === 'mossy_boulder_b') {
    if (ny > 0.985) return false;
  }
  const yaw = hashK(x, z, 1) * Math.PI * 2;
  const sc = 0.88 + hashK(x, z, 4) * 0.28;
  const y = plantY(x, z, spec.bury * (0.85 + hashK(x, z, 5) * 0.3), long || spec.long, yaw);
  rec.push({ x, y, z, yaw, sc, sp, tag: tag || 0 });
  return true;
}

// v1.31.12 reeds along the rivers: for every 4 m of river and each bank find the waterline, then drop irregular clumps (1 - 3 together) from 1.5 m out in the
// shallows (water <= 0.5 m deep) to 3 m up the dry bank (<= 0.7 m over the waterline). Density and height drift slowly along the river; nothing in the
// Caribou Reach beach, the yard, towns, roads or farms. Own RNG, no collision, base on terrainHeight.
function vnoise(t, k) {
  const i = Math.floor(t), f = t - i, a = hashK(i, 0, k), b = hashK(i + 1, 0, k), u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
}
function scatterReeds(rec) {
  const rx = ctx.riverX, rs = ctx.rvSurf, th = ctx.terrainHeight;
  if (typeof rx !== 'function' || typeof rs !== 'function') return;
  const sd = [0x7ee6d5], r = mulRng(sd), beach = ctx.rvBeach || [];
  const z0 = 2380, z1 = -5880, dz = 4;
  let n0 = rec.length;
  for (let z = z0; z > z1; z -= dz) {
    const cx = rx(z), m = (rx(z - 6) - rx(z + 6)) / 12, s2 = Math.sqrt(1 + m * m), nx = 1 / s2, nz = -m / s2;
    if (rs(cx, z) === null) continue;
    const dens = 0.4 + 0.6 * Math.pow(vnoise(z / 95, 1), 1.1) * (0.45 + 0.55 * vnoise(z / 17, 2)), hv = 0.78 + 0.42 * vnoise(z / 140, 3);
    for (const side of [-1, 1]) {
      if (r() > dens * (0.7 + 0.6 * vnoise(z / 60, side > 0 ? 4 : 5))) continue;
      // the waterline: the first dry point going out from the centre line (1 m steps from 3 m, then bisect)
      let tw = -1, td = -1;
      for (let t = 3; t <= 27; t += 1) { if (rs(cx + side * t * nx, z + side * t * nz) === null) { td = t; tw = t - 1; break; } }
      if (td < 0) continue;
      for (let k = 0; k < 4; k++) { const tm = (tw + td) / 2; if (rs(cx + side * tm * nx, z + side * tm * nz) === null) td = tm; else tw = tm; }
      const wl = rs(cx + side * tw * nx, z + side * tw * nz), edge = td;
      const k = 1 + Math.floor(r() * 3.6);
      for (let q = 0; q < k; q++) {
        const t = edge + (r() * 3.6 - 1.4), al = (r() - 0.5) * 2 * dz * 0.9;
        // along-river jitter: move along the tangent (m, 1) / s2
        const ax = cx + side * t * nx + al * m / s2, az = z + side * t * nz + al / s2;
        const w = rs(ax, az), g = th(ax, az);
        if (w !== null) { if (w - g > 0.5) continue; } else if (g - wl > 0.7) continue;
        if (yardBlocked(ax, az) || (ctx.inTown && ctx.inTown(ax, az, 12))) continue;
        if (ctx.rd2Dist && ctx.rd2Dist(ax, az) < 3) continue;
        let bl = false; for (const B of beach) if (Math.hypot(ax - B.x, az - B.z) < (B.hl || 18) + 40) { bl = true; break; }
        if (bl) continue;
        const ny = ctx.terrainNormal ? ctx.terrainNormal(ax, az)[1] : 1;
        if (ny < 0.6) continue;
        const sc = 0.85 + r() * 0.4, sy = Math.max(0.6, Math.min(1.25, hv * (0.8 + r() * 0.4)));
        rec.push({ x: ax, y: g, z: az, yaw: r() * Math.PI * 2, sc, sy, sp: SPECIES.indexOf('reed'), tag: 0 });
      }
    }
  }
  api.reedCount = rec.length - n0;
}

function scatterFloor() {
  const rec = [];
  const trees = ctx.TREES || [];
  const groves = ctx.GROVES || [];
  const ext = (ctx.T_OUT || 6000) - 120;
  const sd = [0x51f00d];
  const r = mulRng(sd);

  const around = (cx, cz, r0, r1, n, sp, tag) => {
    let got = 0;
    for (let k = 0; k < n * 3 && got < n; k++) {
      const a = r() * Math.PI * 2, d = r0 + r() * (r1 - r0);
      if (tryPush(rec, cx + Math.cos(a) * d, cz + Math.sin(a) * d, sp, tag)) got++;
    }
    return got;
  };

  // Ferns, stumps, logs beside existing trees (forest floor).
  let ferns = 0, stumps = 0, logs = 0;
  for (let i = 0; i < trees.length; i++) {
    const tx = trees[i][0], tz = trees[i][2];
    const u = r();
    if (u < 0.10 && ferns < 900) {
      const a = r() * Math.PI * 2, d = 1.8 + r() * 5.0;
      if (tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 4, 0)) ferns++;
    } else if (u < 0.13 && stumps < 280) {
      const a = r() * Math.PI * 2, d = 1.2 + r() * 3.5;
      if (tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 6, 0)) stumps++;
    } else if (u < 0.155 && logs < 220) {
      const a = r() * Math.PI * 2, d = 2.5 + r() * 6.5;
      if (tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 5, 0)) logs++;
    }
  }
  // A few denser fern patches in groves + fdens extras.
  for (const G of groves) {
    around(G.x, G.z, 12, 180, 18, 4, 0);
    around(G.x, G.z, 16, 160, 8, 6, 0);
    around(G.x, G.z, 18, 150, 6, 5, 0);
  }
  // fdens extras (tags 3/4/5), same convention as 2D bushes.
  for (let i = 0; i < trees.length; i++) {
    const tx = trees[i][0], tz = trees[i][2], u = r();
    if (u < 0.04) {
      const a = r() * Math.PI * 2, d = 2 + r() * 5;
      tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 4, 3);
    } else if (u < 0.055) {
      const a = r() * Math.PI * 2, d = 2 + r() * 5;
      tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 4, 4);
    } else if (u < 0.065) {
      const a = r() * Math.PI * 2, d = 2 + r() * 5;
      tryPush(rec, tx + Math.cos(a) * d, tz + Math.sin(a) * d, 4, 5);
    }
  }

  // Boulders on sloped ground (valleys / hills), world scatter.
  let ba = 0, bb = 0;
  for (let i = 0; i < 14000 && (ba < 220 || bb < 160); i++) {
    const x = (r() - 0.5) * 2 * ext, z = (r() - 0.5) * 2 * ext;
    const h = ctx.terrainHeight(x, z);
    if (h < 25 || h > 900) continue;
    const sp = (r() < 0.55) ? 7 : 8;
    if (sp === 7 && ba >= 220) continue;
    if (sp === 8 && bb >= 160) continue;
    if (tryPush(rec, x, z, sp, 0)) {
      if (sp === 7) ba++; else bb++;
    }
  }

  // Driftwood along the river (and willows / driftwood round the lake shores). v1.31.12: the river willows are gone - reeds (below) line the banks instead.
  let drift = 0;
  const riverX = ctx.riverX;
  if (typeof riverX === 'function') {
    for (let z = -ext; z < ext; z += 16) {
      const cx = riverX(z);
      for (const side of [-1, 1]) {
        const off = 5 + r() * 22;
        const x = cx + side * off;
        const wd = ctx.waterDist ? ctx.waterDist(x, z) : 10;
        if (wd <= 1.2 || wd > 32) continue;
        const u = r();
        if (u < 0.22) continue;   // (was: a willow here; the draw is kept so the driftwood stays where it was)
        else if (u < 0.40 && drift < 120) {
          if (tryPush(rec, x, z, 10, 0)) drift++;
        }
      }
    }
  }
  const lakes = ctx.LAKES || [];
  for (const W of lakes) {
    const cr = (W.r || 80);
    around(W.x, W.z, cr + 4, cr + 28, 8, 9, 0);
    around(W.x, W.z, cr + 3, cr + 22, 10, 10, 0);
  }

  scatterReeds(rec);
  return rec;
}

function buildSoA(rec) {
  const n = rec.length;
  const T = {
    n,
    x: new Float32Array(n), y: new Float32Array(n), z: new Float32Array(n),
    yaw: new Float32Array(n), sc: new Float32Array(n), sy: new Float32Array(n),
    sp: new Uint8Array(n), tag: new Uint8Array(n),
    near: new Int8Array(n),
  };
  T.near.fill(-1);
  const counts = {};
  for (let i = 0; i < n; i++) {
    const r = rec[i];
    T.x[i] = r.x; T.y[i] = r.y; T.z[i] = r.z;
    T.yaw[i] = r.yaw; T.sc[i] = r.sc; T.sy[i] = r.sy || r.sc;
    T.sp[i] = r.sp; T.tag[i] = r.tag;
    const name = SPECIES[r.sp];
    counts[name] = (counts[name] || 0) + 1;
  }
  api.counts = counts;
  api.n = n;
  return T;
}

async function loadAssets() {
  const loader = new GLTFLoader();
  const load = (url) => new Promise((res, rej) => loader.load(url, res, undefined, rej));
  const glbs = [];
  for (let s = 0; s < SPECIES.length; s++) {
    const id = SPECIES[s];
    if (id === 'reed') continue;   // procedural
    glbs[s * 2] = await load('./wildlife/glb/prop_' + id + '_lod0.glb');
    glbs[s * 2 + 1] = await load('./wildlife/glb/prop_' + id + '_lod1.glb');
  }
  return glbs;
}

function makeMeshes(glbs) {
  const scene = ctx.scene;
  for (let s = 0; s < SPECIES.length; s++) {
    const id = SPECIES[s], spec = SPEC[id];
    for (let l = 0; l < 2; l++) {
      const g = id === 'reed' ? reedGeo(l) : geoFrom(glbs[s * 2 + l]);
      const idx = g.index;
      const tris = idx ? (idx.count / 3) : (g.attributes.position.count / 3);
      const key = s + '_' + l;
      triPer[key] = tris;
      const mat = id === 'reed' ? reedMaterial() : makeMeshMaterial(spec.sway, id === 'willow' ? 6.5 : (spec.kind === 'shrub' ? 0.9 : 0.5));
      mats[key] = mat;
      const cap = spec.cap[l] + 8;
      const im = new THREE.InstancedMesh(g, mat, cap);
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
      im.userData.noHit = true;
      im.name = 'PROP3D_' + id + '_LOD' + l;
      scene.add(im);
      meshes[key] = im;
    }
  }
}

function hideLegacy(hide) {
  if (!ctx.CHUNKS) return;
  for (const k of ctx.CHUNKS) {
    if (!k.bsh) continue;
    if (hide) { k.im.count = 0; k.im.visible = false; }
  }
}

function fdens() {
  const G = ctx.GFX || {};
  return (G.fdens | 0);
}

const _bk = [];   // pooled LOD buckets per species
let _d2 = new Float64Array(0), _d2c = _d2;
const _byD2 = (a, b) => _d2c[a] - _d2c[b];
function pack() {
  if (!api.ready || !enabled || !props) return;
  ctx.camera.getWorldPosition(_cp);
  const cx = _cp.x, cy = _cp.y, cz = _cp.z;
  const FD = fdens();
  // v1.30.3 auto quality (DYN.lk) steps the reach in jumps: follow it smoothly (<= 0.012 per pack) so a step is a dissolve, not a pop
  const lkT = (ctx.DYN && ctx.DYN.lk) ? ctx.DYN.lk : 1;
  if (lkS < 0) lkS = lkT; else lkS += Math.max(-0.012, Math.min(0.012, lkT - lkS));
  const D = lkS;
  const n = props.n;
  // v1.31.13 pooled buckets + squared distances (no Math.hypot, no per-pack arrays / sort closures: it was ~100 KB of garbage a pack)
  const buckets = _bk; for (let s = 0; s < SPECIES.length; s++) { if (!buckets[s]) buckets[s] = [[], []]; buckets[s][0].length = 0; buckets[s][1].length = 0; }
  if (_d2.length < n) _d2 = new Float64Array(n);
  const D2 = _d2; _d2c = D2;

  for (let i = 0; i < n; i++) {
    const tg = props.tag[i];
    if (tg === 3 && FD < 1) continue;
    if (tg === 4 && FD < 2) continue;
    if (tg === 5 && FD < 3) continue;
    const sp = props.sp[i];
    const spec = SPEC[SPECIES[sp]];
    const dx = props.x[i] - cx, dy = props.y[i] - cy, dz = props.z[i] - cz;
    const dd = dx * dx + dy * dy + dz * dz, d = Math.sqrt(dd);   // 3D, like the fade in the shader (v1.30.3: was flat 2D)
    D2[i] = dd;
    const far = spec.far * D;
    const near = spec.near * D;
    if (d >= far) continue;
    // v1.30.3 stateless, dithered LOD0 -> LOD1 hand-over over [near-6, near+10] m (was a hard swap at `near`):
    // LOD0 is drawn until it has faded out (+ HYST), LOD1 from before the fade starts (it is solid behind it)
    if (d <= near + 10 * D + HYST) buckets[sp][0].push(i);
    if (d >= near - 6 * D - HYST) buckets[sp][1].push(i);
  }

  // Distance-sort and cap; drop farthest if over the triangle budget.
  let tris = 0, draws = 0;
  const packed = {};
  for (let s = 0; s < SPECIES.length; s++) {
    const id = SPECIES[s], spec = SPEC[id];
    for (let l = 0; l < 2; l++) {
      const key = s + '_' + l;
      const im = meshes[key];
      const list = buckets[s][l];
      list.sort(_byD2);
      const cap = Math.min(im.instanceMatrix.count, spec.cap[l]);
      let take = Math.min(list.length, cap);
      const tEach = triPer[key] || 0;
      while (take > 0 && tris + take * tEach > TRI_BUDGET) take--;
      const arr = im.instanceMatrix.array;
      for (let k = 0; k < take; k++) {
        const i = list[k];
        writeTRS(arr, k, props.x[i], props.y[i], props.z[i], props.yaw[i], props.sc[i], props.sy[i], props.sc[i]);
      }
      im.count = take;
      im.visible = take > 0;
      if (take) {
        const M = im.instanceMatrix;
        if (M.addUpdateRange) { M.clearUpdateRanges(); M.addUpdateRange(0, take * 16); }
        M.needsUpdate = true;
        draws++;
        tris += take * tEach;
      }
      packed[key] = take;
      // Fade: lod0 holds until mid, lod1 fades mid→far (bushes keep 140/330).
      const mid = spec.mid * D, far = spec.far * D;
      if (l === 0) {
        mats[key].uniforms.uOutS.value = (spec.near - 6) * D;
        mats[key].uniforms.uOutE.value = (spec.near + 10) * D;
      } else {
        mats[key].uniforms.uOutS.value = mid;
        mats[key].uniforms.uOutE.value = far;
      }
    }
  }
  api.draws = draws;
  api.tris = tris;
  api.packed = packed;
  lastCp.copy(_cp);
}

function tick(dt) {
  if (!api.ready || !enabled) return;
  ctx.camera.getWorldPosition(_cp);
  packAcc += dt || 0;
  const moved = _cp.distanceToSquared(lastCp) > 8 * 8;
  if (moved || packAcc > 0.15) {
    packAcc = 0;
    pack();
  }
}

function find(spOrName, limit) {
  if (!props) return [];
  let sp = spOrName;
  if (typeof spOrName === 'string') sp = SPECIES.indexOf(spOrName);
  const out = [], lim = limit || 30;
  for (let i = 0; i < props.n && out.length < lim; i++) {
    if (sp >= 0 && props.sp[i] !== sp) continue;
    out.push({ x: props.x[i], y: props.y[i], z: props.z[i], sc: props.sc[i], sp: props.sp[i], name: SPECIES[props.sp[i]] });
  }
  return out;
}

function nearby(cx, cz, r, limit) {
  if (!props) return [];
  const r2 = (r || 80) * (r || 80);
  const out = [];
  const n = props.n, lim = limit || 40;
  for (let i = 0; i < n && out.length < lim; i++) {
    const dx = props.x[i] - cx, dz = props.z[i] - cz;
    if (dx * dx + dz * dz <= r2) out.push({ x: props.x[i], y: props.y[i], z: props.z[i], sp: props.sp[i], name: SPECIES[props.sp[i]] });
  }
  return out;
}

function stats() {
  const r = ctx.renderer && ctx.renderer.info && ctx.renderer.info.render;
  return {
    ready: api.ready,
    enabled,
    n: api.n,
    counts: Object.assign({}, api.counts),
    propDraws: api.draws,
    propTris: api.tris,
    packed: Object.assign({}, api.packed),
    flagged: api.flagged.slice(),
    sceneDraws: r ? r.calls : 0,
    sceneTris: r ? r.triangles : 0,
  };
}

function setEnabled(on) {
  enabled = !!on;
  api.enabled = enabled;
  if (!enabled) {
    for (const k in meshes) {
      meshes[k].count = 0;
      meshes[k].visible = false;
    }
    api.draws = 0;
    api.tris = 0;
    hideLegacy(false);
  } else {
    hideLegacy(true);
    pack();
  }
}

function lookAt(x, z, lx, lz, agl, lookY) {
  const gy = ctx.groundY || ctx.terrainHeight;
  const cam = ctx.camera;
  if (cam.parent) cam.parent.remove(cam);
  ctx.scene.add(cam);
  cam.up.set(0, 1, 0);
  cam.position.set(x, gy(x, z) + (agl || 1.65), z);
  cam.lookAt(lx, gy(lx, lz) + (lookY == null ? 1.2 : lookY), lz);
  cam.updateMatrixWorld(true);
  pack();
}

function setQA(mode, t0) {
  if (!mode) { api.qa = null; api.qaTick = null; return; }
  api.qa = { mode, t: t0 || 0 };
  const th = ctx.groundY || ctx.terrainHeight;
  const riverX = ctx.riverX;
  // Forest ground: a little east of the hangar, looking into the trees.
  const forest = { x: 48, z: 55, lx: 90, lz: 110 };
  // River bank: stand a few metres off the centre line south of the hangar.
  let bx = -80, bz = -280;
  if (typeof riverX === 'function') {
    bz = -260;
    bx = riverX(bz) + 11;
  }
  const bank = { x: bx, z: bz, lx: (typeof riverX === 'function' ? riverX(bz - 18) : bx - 8), lz: bz - 22 };
  const fly = { x: 40, z: 40, heading: Math.atan2(120, 180) };

  api.qaTick = function qaTick(dt) {
    const cam = ctx.camera;
    if (cam.parent) cam.parent.remove(cam);
    ctx.scene.add(cam);
    const mode = api.qa.mode;
    cam.up.set(0, 1, 0);
    if (mode === 'forest' || mode === 'ground') {
      const x = forest.x, z = forest.z;
      cam.position.set(x, th(x, z) + 1.65, z);
      cam.lookAt(forest.lx, th(forest.lx, forest.lz) + 1.4, forest.lz);
    } else if (mode === 'bank' || mode === 'river') {
      const x = bank.x, z = bank.z;
      cam.position.set(x, th(x, z) + 1.7, z);
      cam.lookAt(bank.lx, th(bank.lx, bank.lz) + 0.6, bank.lz);
    } else if (mode === 'fly' || mode === 'low') {
      if (mode !== 'fly' || true) api.qa.t += dt || 0;
      const t = api.qa.t;
      const head = fly.heading;
      const x = fly.x + Math.cos(head) * (40 + t * 28);
      const z = fly.z + Math.sin(head) * (40 + t * 28);
      const y = th(x, z) + 90;
      cam.position.set(x, y, z);
      const ax = x + Math.cos(head) * 220, az = z + Math.sin(head) * 220;
      _look.set(ax, th(ax, az) + 16, az);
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
  const m = /[?&]propqa=([a-z0-9]+)/.exec(q);
  if (!m) return;
  setQA(m[1], 0);
}

export async function init(c) {
  ctx = c;
  api.ctx = c;
  enabled = true;
  api.enabled = true;
  const shrubs = collectShrubs();
  const floor = scatterFloor();
  const rec = shrubs.concat(floor);
  if (ctx.bootLog) ctx.bootLog('prop3d: ' + shrubs.length + ' shrubs from 2D bushes, ' + floor.length + ' floor / bank props');
  const glbs = await loadAssets();
  props = buildSoA(rec);
  makeMeshes(glbs);
  api.ready = true;
  hideLegacy(true);
  pack();
  setupQA();
  if (ctx.bootLog) {
    const bits = Object.keys(api.counts).map(k => k + '=' + api.counts[k]).join(', ');
    ctx.bootLog('prop3d ready: ' + api.n + ' props (' + bits + '), first pack ' + api.draws + ' draws / ' + api.tris + ' tris');
  }
  return api;
}

export { api as prop3d, tick, pack, stats, setEnabled, setQA };
export default api;

// 2D reeds for the rivers (v1.31.24): instanced crossed cut-out cards with a procedural reed-blade texture (flat colours in the low-poly
// palette, alpha-tested, no blending), so they cost 1 draw call and 6 triangles a clump. Independent of prop3d (works with ?prop3d=0).
// ?reeds=0 turns them off. No collision, no sway, no new save keys. Placed from the real waterline (rvSurf), on terrainHeight.

import * as THREE from 'three';

const NEAR_FULL = 120, FAR = 200;   // fully drawn to 120 m, dithered away by 200 m (3D distance)
const CAP = 3000;                    // instance cap per frame (6 tris each)
const api = { ready: false, n: 0, draws: 0, tris: 0, drawn: 0, tick, pack, setEnabled: null, qaTick: null, ctx: null, binsDen: null };
let ctx = null, X = null, Y = null, Z = null, YAW = null, SX = null, SY = null, TG = null, mesh = null, mat = null;
let lastX = 1e9, lastZ = 1e9, lastY = 1e9, acc = 0, enabled = true;
const _cp = new THREE.Vector3();

function hashK(x, z, k) { const h = Math.sin(x * 12.9898 + z * 78.233 + k * 47.391) * 43758.5453; return h - Math.floor(h); }
function mulRng(sd) { return () => { sd[0] = (sd[0] * 16807) % 2147483647; return sd[0] / 2147483647; }; }
function vnoise(t, k) { const i = Math.floor(t), f = t - i, a = hashK(i, 0, k), b = hashK(i + 1, 0, k), u = f * f * (3 - 2 * f); return a + (b - a) * u; }

function yardBlocked(x, z) {
  const H = ctx.HANGAR, P = ctx.TRK_PARK;
  if (H && Math.hypot(x - H.x, z - H.z) < 28) return true;
  if (P && Math.hypot(x - P.x, z - P.z) < 12) return true;
  if (ctx.onStrip && ctx.onStrip(x, z, 8)) return true;
  return false;
}

// ---- placement: per 4 m of river and bank, find the waterline, then drop irregular groups of clumps from 1.4 m out in the shallows
// (water <= 0.5 m) to ~2.2 m up the dry bank (<= 0.7 m over the waterline). Density and height drift slowly along the river.
function scatter() {
  const rx = ctx.riverX, rs = ctx.rvSurf, th = ctx.terrainHeight;
  const out = [];
  if (typeof rx !== 'function' || typeof rs !== 'function') return out;
  const sd = [0x7ee6d5], r = mulRng(sd), beach = ctx.rvBeach || [];
  const z0 = 2380, z1 = -5880, dz = 4;
  const bins = {};
  for (let z = z0; z > z1; z -= dz) {
    const cx = rx(z), m = (rx(z - 6) - rx(z + 6)) / 12, s2 = Math.sqrt(1 + m * m), nx = 1 / s2, nz = -m / s2;
    if (rs(cx, z) === null) continue;
    const bin = Math.floor(z / 500) * 500; bins[bin] = bins[bin] || { rows: 0, edge: 0, put: 0 };
    const dens = 0.62 + 0.38 * vnoise(z / 95, 1) * (0.55 + 0.45 * vnoise(z / 17, 2)), hv = 0.78 + 0.42 * vnoise(z / 140, 3);
    for (const side of [-1, 1]) {
      bins[bin].rows++;
      if (r() > Math.min(1, dens * (0.8 + 0.5 * vnoise(z / 60, side > 0 ? 4 : 5)))) continue;
      // the waterline: first dry point going out from the centre line (1 m steps from 2 m, then bisect)
      let tw = -1, td = -1;
      for (let t = 2; t <= 40; t += 1) { if (rs(cx + side * t * nx, z + side * t * nz) === null) { td = t; tw = t - 1; break; } }
      if (td < 0) continue;
      for (let k = 0; k < 4; k++) { const tm = (tw + td) / 2; if (rs(cx + side * tm * nx, z + side * tm * nz) === null) td = tm; else tw = tm; }
      const wl = rs(cx + side * tw * nx, z + side * tw * nz), edge = td;
      bins[bin].edge++;
      const k = 2 + Math.floor(r() * 4.4);
      for (let q = 0; q < k; q++) {
        const t = edge + (r() * 3.6 - 1.4), al = (r() - 0.5) * 2 * dz * 0.95;
        const ax = cx + side * t * nx + al * m / s2, az = z + side * t * nz + al / s2;
        const w = rs(ax, az), g = th(ax, az);
        if (w !== null) { if (w - g > 0.5) continue; } else if (g - wl > 0.7) continue;
        if (yardBlocked(ax, az) || (ctx.inTown && ctx.inTown(ax, az, 12))) continue;
        if (ctx.rd2Dist && ctx.rd2Dist(ax, az) < 3) continue;
        let bl = false; for (const B of beach) if (Math.hypot(ax - B.x, az - B.z) < (B.hl || 18) + 40) { bl = true; break; }
        if (bl) continue;
        const ny = ctx.terrainNormal ? ctx.terrainNormal(ax, az)[1] : 1;
        if (ny < 0.55) continue;
        out.push({ x: ax, y: g - 0.2, z: az, yaw: r() * Math.PI, sx: 0.8 + r() * 0.5, sy: Math.max(0.6, Math.min(1.25, hv * (0.8 + r() * 0.4))), tg: r() });
        bins[bin].put++;
      }
    }
  }
  api.bins = bins;
  return out;
}

// ---- the texture: 2 variants side by side (leaves only | leaves + cattails), flat colours, RGB opaque everywhere (no dark mip fringe) + a hard-ish alpha
function makeTexture() {
  const W = 256, H = 256, cols = document.createElement('canvas'), alp = document.createElement('canvas');
  cols.width = alp.width = W * 2; cols.height = alp.height = H;
  const c = cols.getContext('2d'), a = alp.getContext('2d');
  c.fillStyle = '#3d5a1c'; c.fillRect(0, 0, W * 2, H); a.fillStyle = '#000'; a.fillRect(0, 0, W * 2, H);
  let s = 90210; const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const palette = ['#25421a', '#2f5420', '#3a6424', '#46722a', '#587f30', '#4d6e26'];
  const poly = (ctx2, pts, fill) => { ctx2.fillStyle = fill; ctx2.beginPath(); ctx2.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx2.lineTo(pts[i][0], pts[i][1]); ctx2.closePath(); ctx2.fill(); };
  const both = (pts, fill) => { poly(c, pts, fill); poly(a, pts, '#fff'); };
  // a blade: tapered, curved, drooping tip, as a short strip of quads (flat colour, darker toward the base)
  const blade = (ox, bx, by, hgt, lean, hw, col) => {
    const segs = 7, L = [], R = [];
    for (let i = 0; i <= segs; i++) {
      const t = i / segs, u = Math.max(0, (t - 0.6) / 0.4), x = bx + lean * Math.pow(t, 1.6) + lean * 0.55 * u * u * Math.sign(lean || 1), y = by - hgt * t + hgt * 0.1 * u * u, w = hw * (1 - 0.93 * t) + 0.6;
      if (x - w < 3 || x + w > 253) { const c2 = Math.max(3 + w, Math.min(253 - w, x)); L.push([ox + c2 - w, y]); R.push([ox + c2 + w, y]); continue; }
      L.push([ox + x - w, y]); R.push([ox + x + w, y]);
    }
    for (let i = 0; i < segs; i++) both([L[i], R[i], R[i + 1], L[i + 1]], col);
  };
  for (let v = 0; v < 2; v++) {
    const ox = v * W, n = v ? 24 : 30;
    for (let i = 0; i < n; i++) {
      const bx = W * (0.22 + 0.56 * rnd()), c0 = Math.abs(bx - W / 2) / (W / 2), hgt = H * (0.5 + 0.42 * rnd()) * (1 - 0.3 * c0);
      blade(ox, bx, H - 1, hgt, (bx - W / 2) * (0.35 + 0.5 * rnd()) * 0.5 + (rnd() - 0.5) * 24, 4.2 + 3 * rnd(), palette[Math.floor(rnd() * palette.length)]);
    }
    if (v) {   // cattails: straight stalk + brown sausage head
      for (const fx of [0.34, 0.6, 0.78]) {
        const x = ox + W * fx + (rnd() - 0.5) * 14, top = H * (0.05 + 0.1 * rnd()), hd = H * 0.17;
        both([[x - 1.8, H - 1], [x + 1.8, H - 1], [x + 1.4 + 3, top + hd], [x - 1.4 + 3, top + hd]], '#2f5420');
        const hx = x + 3, hy = top + hd, hw = 5.5;
        both([[hx - hw, hy], [hx + hw, hy], [hx + hw, top + 6], [hx, top], [hx - hw, top + 6]], '#4a2d17');
        both([[hx - hw * 0.45, top + 3], [hx + hw * 0.1, top + 3], [hx + hw * 0.1, hy - 2], [hx - hw * 0.45, hy - 2]], '#5d3a1e');
      }
    }
  }
  const cd = c.getImageData(0, 0, W * 2, H).data, ad = a.getImageData(0, 0, W * 2, H).data, px = new Uint8Array(W * 2 * H * 4);
  for (let i = 0; i < W * 2 * H; i++) { px[i * 4] = cd[i * 4]; px[i * 4 + 1] = cd[i * 4 + 1]; px[i * 4 + 2] = cd[i * 4 + 2]; px[i * 4 + 3] = ad[i * 4]; }
  const tex = new THREE.DataTexture(px, W * 2, H, THREE.RGBAFormat);
  tex.flipY = false; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter; tex.magFilter = THREE.LinearFilter; tex.anisotropy = 4;
  tex.colorSpace = THREE.SRGBColorSpace; tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping; tex.needsUpdate = true;
  return tex;
}

// 3 crossed vertical cards, 1.5 m tall x 1.5 m wide (scaled per instance), base at y = 0. uv.y 0 = top of the texture (flipY false)
function makeGeo() {
  const P = [], U = [], I = [], hw = 0.75, hgt = 1.5;
  for (let k = 0; k < 3; k++) {
    const a = k * Math.PI / 3, cx = Math.cos(a) * hw, cz = Math.sin(a) * hw, o = P.length / 3;
    P.push(-cx, 0, -cz, cx, 0, cz, cx, hgt, cz, -cx, hgt, -cz);
    U.push(0, 1, 1, 1, 1, 0, 0, 0);
    I.push(o, o + 1, o + 2, o, o + 2, o + 3);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  g.setIndex(I);
  return g;
}

function makeMat(tex) {
  return new THREE.ShaderMaterial({
    lights: false, fog: true,
    uniforms: {
      map: { value: tex }, vlS: ctx.VL.vlS, vlG: ctx.VL.vlG, vlC: ctx.VL.vlC, vlD: ctx.VL.vlD,
      uOutS: { value: NEAR_FULL }, uOutE: { value: FAR }, uGain: { value: 1.32 }, uFill: { value: 0.9 },
      toneMappingExposure: { value: 1 }, fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 8000 }, fogDensity: { value: 0 },
    },
    vertexShader: /* glsl */`
      uniform float uOutS, uOutE;
      varying vec2 vUv; varying vec3 vWorldPos; varying float vFade, vVar, vTone;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vec3 o0 = vec3(instanceMatrix[3][0], instanceMatrix[3][1], instanceMatrix[3][2]);
        float hh = fract(sin(dot(o0.xz, vec2(12.9898, 78.233))) * 43758.5453);
        vVar = hh < 0.4 ? 1.0 : 0.0;                 // ~40 % of the clumps carry cattails (right half of the atlas)
        vTone = 0.9 + 0.2 * fract(hh * 7.13);
        vUv = vec2(uv.x * 0.5 + 0.5 * vVar, uv.y);
        vec4 wp = modelMatrix * instanceMatrix * vec4(position, 1.0);
        vWorldPos = wp.xyz;
        float d = distance(o0, cameraPosition);
        vFade = 1.0 - smoothstep(uOutS, uOutE, d);
        vec4 mvPosition = viewMatrix * wp;
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform sampler2D map; uniform vec3 vlS, vlG, vlC, vlD; uniform float uGain, uFill;
      varying vec2 vUv; varying vec3 vWorldPos; varying float vFade, vVar, vTone;
      vec3 toLinear(vec3 c) { bvec3 cut = lessThanEqual(c, vec3(0.04045)); return mix(pow(max(c + vec3(0.055), vec3(0.0)) / 1.055, vec3(2.4)), c / 12.92, vec3(cut)); }
      float worldDither(vec3 p) {
        vec2 f = floor(vec2(p.x, p.z) / 0.32 + p.y * 0.7); int x = int(mod(f.x, 8.0)); int y = int(mod(f.y, 8.0)); int v = 0; int xx = x, yy = y; int bit = 1;
        for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
        return (float(v) + 0.5) / 64.0;
      }
      void main() {
        if (vFade < 0.02) discard;
        if (vFade < 0.999 && vFade < worldDither(vWorldPos)) discard;
        vec4 t = texture2D(map, vUv);
        if (t.a < 0.5) discard;
        vec3 albedo = t.rgb * vTone;                // the texture is already sRGB-decoded by three (colorSpace)
        vec3 up = mix(vlG, vlS, 1.0) + vlC * max(vlD.y, 0.0);
        vec3 lit = albedo * up * 0.3183099 * uGain * uFill;
        gl_FragColor = vec4(lit, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
    side: THREE.DoubleSide, transparent: false, depthWrite: true,
  });
}

function pack() {
  if (!api.ready || !enabled) return;
  ctx.camera.getWorldPosition(_cp);
  const cx = _cp.x, cy = _cp.y, cz = _cp.z, F2 = FAR * FAR, arr = mesh.instanceMatrix.array;
  // gather within FAR, nearest first up to the cap (counting sort by 8 m rings keeps it O(n) with no allocation churn)
  let n = 0;
  const idx = _idx, dd = _dd;
  for (let i = 0; i < X.length; i++) {
    const dx = X[i] - cx, dz = Z[i] - cz; if (dx > FAR || dx < -FAR || dz > FAR || dz < -FAR) continue;
    const dy = Y[i] - cy, d2 = dx * dx + dy * dy + dz * dz; if (d2 >= F2) continue;
    idx[n] = i; dd[n] = d2; n++; if (n >= idx.length) break;
  }
  let take = n;
  if (n > CAP) {   // keep the nearest CAP by partial selection: find the CAP-th smallest distance by a few bisection passes
    let lo = 0, hi = F2; for (let it = 0; it < 14; it++) { const mid = (lo + hi) / 2; let c = 0; for (let k = 0; k < n; k++) if (dd[k] < mid) c++; if (c > CAP) hi = mid; else lo = mid; }
    let w = 0; for (let k = 0; k < n && w < CAP; k++) if (dd[k] < hi) { idx[w++] = idx[k]; } take = w;
  }
  for (let k = 0; k < take; k++) {
    const i = idx[k], cy2 = Math.cos(YAW[i]), sy2 = Math.sin(YAW[i]), o = k * 16;
    arr[o] = cy2 * SX[i]; arr[o + 1] = 0; arr[o + 2] = -sy2 * SX[i]; arr[o + 3] = 0;
    arr[o + 4] = 0; arr[o + 5] = SY[i]; arr[o + 6] = 0; arr[o + 7] = 0;
    arr[o + 8] = sy2 * SX[i]; arr[o + 9] = 0; arr[o + 10] = cy2 * SX[i]; arr[o + 11] = 0;
    arr[o + 12] = X[i]; arr[o + 13] = Y[i]; arr[o + 14] = Z[i]; arr[o + 15] = 1;
  }
  mesh.count = take; mesh.visible = take > 0 && enabled;
  const M = mesh.instanceMatrix; if (M.addUpdateRange) { M.clearUpdateRanges(); M.addUpdateRange(0, Math.max(1, take * 16)); } M.needsUpdate = true;
  api.drawn = take; api.draws = take ? 1 : 0; api.tris = take * 6;
  lastX = cx; lastY = cy; lastZ = cz;
}
let _idx = null, _dd = null;

function tick(dt) {
  if (api.qaTick) api.qaTick(dt);   // QA camera hook (screenshots)
  if (!api.ready || !enabled) return;
  ctx.camera.getWorldPosition(_cp);
  acc += dt || 0;
  const mx = _cp.x - lastX, mz = _cp.z - lastZ, my = _cp.y - lastY;
  if (mx * mx + mz * mz + my * my > 36 || acc > 0.25) { acc = 0; pack(); }
}

export async function init(c) {
  ctx = c; api.ctx = c;
  if (/[?&]reeds=0(?:&|$)/.test((typeof location !== 'undefined' && location.search) || '')) { if (c.bootLog) c.bootLog('reeds: off (?reeds=0)'); return api; }
  const rec = scatter(), n = rec.length;
  X = new Float32Array(n); Y = new Float32Array(n); Z = new Float32Array(n); YAW = new Float32Array(n); SX = new Float32Array(n); SY = new Float32Array(n);
  for (let i = 0; i < n; i++) { const q = rec[i]; X[i] = q.x; Y[i] = q.y; Z[i] = q.z; YAW[i] = q.yaw; SX[i] = q.sx; SY[i] = q.sy; }
  _idx = new Int32Array(Math.min(n, 60000)); _dd = new Float64Array(_idx.length);
  const tex = makeTexture(); mat = makeMat(tex);
  mesh = new THREE.InstancedMesh(makeGeo(), mat, CAP + 8);
  mesh.frustumCulled = false; mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); mesh.count = 0; mesh.visible = false;
  mesh.castShadow = false; mesh.receiveShadow = false; mesh.matrixAutoUpdate = false; mesh.updateMatrix();
  mesh.userData.noCast = true; mesh.userData.noBatch = true; mesh.userData.noHit = true; mesh.name = 'REEDS2D';
  ctx.scene.add(mesh);
  api.n = n; api.ready = true;
  api.setEnabled = on => { enabled = !!on; if (mesh) mesh.visible = enabled && mesh.count > 0; if (on) pack(); };
  pack();
  if (c.bootLog) c.bootLog('reeds2d ready: ' + n + ' clumps, 1 draw / 6 tris each, ' + api.drawn + ' drawn at the start');
  return api;
}
export { api as reeds, tick, pack };
export default api;

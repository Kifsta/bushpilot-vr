// v1.31.118 Synty tree models (Tree models: SYNTY, lazy). Loaded only when the player picks SYNTY in Settings, so
// Classic players never fetch it. Same tree positions / yaw / lean / seed / height as Classic: tree3d.js still owns the
// placements, density, LOD bands and the budget; this module only supplies the models and draws them into the same bands.
//   Synty L0 = Classic band 0 (fixed near ring 68-92 m), L1 = Classic bands 1-2, L2 = bands 3-4, then the far cards (band 5).
// Materials use the game's own VL light (vlS/vlG/vlC/vlD), so night, darker nights, fog, weather and the colour grade act on
// these trees exactly as on Classic. The far cards are baked once at load (unlit albedo + normals, dilated so mips keep leaf
// colour) and lit at draw time with the same formula. No new save key: the choice is GFX.tmod in bp_gfx.
import * as THREE from 'three';

const NYAW = 8, CELLPX = 128;
// Classic species (0 conifer, 1 conifer2, 2 birch, 3 snag) -> two Synty models each (variant picked per tree from its position)
export const SYN_MAP = [
  ['SM_Tree_Pine_Large_01', 'SM_Tree_Pine_01'],     // spruce -> Synty pines
  ['SM_Tree_Pine_02', 'SM_Tree_PolyPine_01'],       // spruce (5-tier) -> Synty pines
  ['SM_Tree_Birch_02', 'SM_Tree_Birch_04'],         // birch -> Synty birches
  ['SM_Tree_Dead_01', 'SM_Tree_Pine_Dead_01'],      // snags -> Synty dead trees
];
const CAP = [192, 800, 1500];                       // instances per model per Synty LOD (Classic: 128 / 640+800 / 1200+1400 per species)
const LOD_OF = [0, 1, 1, 2, 2, 3];                  // Classic LOD 0..4 + card (5) -> Synty LOD 0..2 + card (3)
const OUT_BAND = [0, 2, 4, 5], IN_BAND = [-1, 0, 2, 4];   // which Classic band a Synty LOD fades out over / in over

const DITHER = /* glsl */`
  float worldDither(vec3 p) {
    vec2 f = floor(vec2(p.x, p.z) / 0.12 + p.y * 0.26);
    int xx = int(mod(f.x, 8.0)); int yy = int(mod(f.y, 8.0)); int v = 0; int bit = 1;
    for (int k = 0; k < 3; k++) { v += ((xx & 1) ^ (yy & 1)) * (bit << 1); v += (xx & 1) * bit; xx >>= 1; yy >>= 1; bit <<= 2; }
    return (float(v) + 0.5) / 64.0;
  }`;
// the distance leaf lift approved on the tree bench (set C): leaves go a touch lighter and greener with range so the far canopy reads
// like the Classic trees' (mip-averaged leaf texels would otherwise be dark)
const LIFT = /* glsl */`
  vec3 farLift(vec3 al, float far, float cov) {
    float fol = smoothstep(0.02, 0.10, al.g - al.r) * smoothstep(0.12, 0.45, cov);
    float luma = dot(al, vec3(0.2126, 0.7152, 0.0722));
    vec3 canopy = mix(vec3(luma), vec3(0.42, 0.54, 0.28), 0.68);
    al = mix(al, canopy, far * fol * 0.60);
    return al * (1.0 + 0.40 * far * fol);
  }`;
const LIGHT = /* glsl */`
  const float SYN_ALB = 0.72;   // the Synty leaf atlas is lighter than the Classic vertex colours: this brings a stand to about the Classic brightness under the same light
  vec3 vlLit(vec3 albedo, vec3 n) {
    vec3 nTerm = mix(vlG, vlS, 0.5 + 0.5 * n.y) + vlC * max(dot(n, vlD), 0.0);
    vec3 upTerm = mix(vlG, vlS, 1.0) + vlC * max(vlD.y, 0.0);
    return albedo * SYN_ALB * mix(nTerm, upTerm, uFill) * 0.3183099 * uGain;
  }`;

function commonUniforms(env) {
  const ctx = env.ctx;
  return {
    vlS: ctx.VL.vlS, vlG: ctx.VL.vlG, vlC: ctx.VL.vlC, vlD: ctx.VL.vlD,
    uOutS: { value: 0 }, uOutE: { value: 1 }, uTD: { value: 1 }, uTN: { value: 1 },
    uInS: { value: -2 }, uInE: { value: -1 },
    toneMappingExposure: { value: 1 },
    fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 8000 }, fogDensity: { value: 0 },
    uFill: { value: 0.62 }, uGain: { value: 1.32 },
  };
}

function makeMeshMaterial(env, atlas, a2c) {
  const S = env.ctx.SWAY;
  const u = commonUniforms(env);
  Object.assign(u, { uMap: { value: atlas }, uSwT: S.t, uSwK: S.k, uSwH: { value: 5.5 }, uSwA: { value: 0.05 }, uSwB: { value: 0 }, uSwF: { value: 1.25 } });
  return new THREE.ShaderMaterial({
    lights: false, fog: true, uniforms: u, side: THREE.DoubleSide, transparent: false, depthWrite: true,
    alphaToCoverage: a2c, defines: a2c ? { A2C: 1 } : {},
    vertexShader: /* glsl */`
      attribute vec3 aTint; attribute float aKeep;
      uniform float uTD, uTN, uOutS, uOutE, uInS, uInE;
      uniform float uSwT, uSwK, uSwH, uSwA, uSwB, uSwF;
      varying vec2 vUv; varying vec3 vTint; varying vec3 vWorldPos; varying float vFade; varying float vIn;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vUv = uv; vTint = aTint;
        vec3 pos = position;
        vec3 origin = vec3(0.0);
        vec4 wp = vec4(pos, 1.0);
        #ifdef USE_INSTANCING
          origin = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
          {
            float swW = clamp((position.y - uSwB) / uSwH, 0.0, 1.0); swW *= swW;
            float swT = uSwT * uSwF + origin.x * 0.043 + origin.z * 0.061;
            float swG = 0.55 + 0.45 * sin(uSwT * 0.23 + origin.x * 0.0041 - origin.z * 0.0027);
            pos.xz += vec2(sin(swT) + 0.35 * sin(swT * 2.7 + 1.3), 0.55 * cos(swT * 0.83 + 0.4)) * (uSwA * uSwK * swG * swW);
          }
          wp = instanceMatrix * vec4(pos, 1.0);
        #endif
        wp = modelMatrix * wp;
        vWorldPos = wp.xyz;
        float d = distance(origin, cameraPosition);
        float dT = smoothstep(${env.NEAR_A.toFixed(1)}, ${env.NEAR_B.toFixed(1)}, d);
        ${env.JIT_GLSL}
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vFade *= clamp((mix(uTN, uTD, dT) * 1.08 - aKeep) / 0.08, 0.0, 1.0);
        vIn = smoothstep(uInS, uInE, d);
        vec4 mvPosition = viewMatrix * wp;
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform vec3 vlS, vlG, vlC, vlD; uniform float uFill, uGain; uniform sampler2D uMap;
      varying vec2 vUv; varying vec3 vTint; varying vec3 vWorldPos; varying float vFade; varying float vIn;
      ${DITHER}
      ${LIFT}
      ${LIGHT}
      void main() {
        if (vFade < 0.02) discard;
        if (vFade < 0.999 && vFade < worldDither(vWorldPos)) discard;
        if (vIn < 0.999 && vIn <= 1.0 - worldDither(vWorldPos)) discard;
        vec4 tex = texture2D(uMap, vUv);
        float far = smoothstep(30.0, 160.0, distance(cameraPosition, vWorldPos));
        // keep leaf coverage at range: a mip-averaged alpha would fail a fixed 0.5 test and leave bare branches
        float a = min(1.0, tex.a * mix(1.0, 1.5, far));
        float cov = clamp((a - mix(0.46, 0.16, far)) / max(fwidth(a), 1.0e-3) + 0.5, 0.0, 1.0);
        #ifdef A2C
          if (cov < 0.01) discard;
        #else
          if (cov < 0.5) discard;
        #endif
        vec3 al = tex.rgb;
        float fol = smoothstep(0.02, 0.10, al.g - al.r);
        al *= mix(vec3(1.0), vTint, fol);
        al = farLift(al, far, tex.a);
        vec3 n = normalize(cross(dFdx(vWorldPos), dFdy(vWorldPos)));   // flat facets (the pack has no normals)
        if (dot(n, cameraPosition - vWorldPos) < 0.0) n = -n;
        #ifdef A2C
          gl_FragColor = vec4(vlLit(al, n), cov);
        #else
          gl_FragColor = vec4(vlLit(al, n), 1.0);
        #endif
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
  });
}

function makeCardMaterial(env, albedo, normals, nMod, a2c) {
  const u = commonUniforms(env);
  Object.assign(u, { uMap: { value: albedo }, uNMap: { value: normals }, uNYaw: { value: NYAW }, uNMod: { value: nMod }, uCardK: { value: new THREE.Vector4(1.13, 1.13, 0.975, 1.0) } });   // uCardK: per species (pine, pine, birch, dead) so a far card matches the same tree's L2 mesh (measured within 5 %)
  return new THREE.ShaderMaterial({
    lights: false, fog: true, uniforms: u, side: THREE.DoubleSide, transparent: false, depthWrite: true,
    alphaToCoverage: a2c, defines: a2c ? { A2C: 1 } : {},
    vertexShader: /* glsl */`
      attribute vec3 aTint; attribute float aKeep, aCell, aYaw;
      uniform float uTD, uTN, uOutS, uOutE, uInS, uInE;
      varying vec2 vUv; varying vec3 vTint; varying float vCell, vYaw, vFade, vIn; varying vec3 vW, vBillRight, vBillFwd;
      #include <common>
      #include <fog_pars_vertex>
      void main() {
        vUv = uv; vTint = aTint; vCell = aCell; vYaw = aYaw;
        vec3 instPos = vec3(0.0); float sx = 1.0, sy = 1.0;
        #ifdef USE_INSTANCING
          instPos = (instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
          sx = length(instanceMatrix[0].xyz); sy = length(instanceMatrix[1].xyz);
        #endif
        vW = (modelMatrix * vec4(instPos, 1.0)).xyz;
        vec3 up = vec3(0.0, 1.0, 0.0);
        vec3 toCam = cameraPosition - vW; vec3 xz = vec3(toCam.x, 0.0, toCam.z);
        float L = length(xz);
        vBillRight = (L > 1.0e-5) ? normalize(cross(up, xz)) : vec3(1.0, 0.0, 0.0);
        vBillFwd = (L > 1.0e-5) ? xz / L : vec3(0.0, 0.0, 1.0);
        vec3 wp = vW + position.x * vBillRight * sx + position.y * up * sy;
        float d = distance(vW, cameraPosition);
        float dT = smoothstep(${env.NEAR_A.toFixed(1)}, ${env.NEAR_B.toFixed(1)}, d);
        vFade = (uOutS > 1.0e8) ? 1.0 : (1.0 - smoothstep(uOutS, uOutE, d));
        vFade *= clamp((mix(uTN, uTD, dT) * 1.08 - aKeep) / 0.08, 0.0, 1.0);
        vIn = smoothstep(uInS, uInE, d * (1.0 + ${env.JIT.toFixed(3)} * (2.0 * fract(aKeep * 97.0 + 0.37) - 1.0)));
        vec4 mvPosition = viewMatrix * vec4(wp, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      uniform vec3 vlS, vlG, vlC, vlD; uniform float uFill, uGain, uNYaw, uNMod; uniform vec4 uCardK; uniform sampler2D uMap, uNMap;
      varying vec2 vUv; varying vec3 vTint; varying float vCell, vYaw, vFade, vIn; varying vec3 vW, vBillRight, vBillFwd;
      ${DITHER}
      ${LIFT}
      ${LIGHT}
      void main() {
        if (vFade < 0.02) discard;
        vec3 dp = vW + vec3(vUv - 0.5, 0.0) * 4.0;
        if (vFade < 0.999 && vFade < worldDither(dp)) discard;
        if (vIn < 0.999 && vIn <= 1.0 - worldDither(dp)) discard;
        vec3 dir = cameraPosition - vW;
        float yaw = atan(dir.x, dir.z) - vYaw;
        yaw = mod(yaw + 12.56637061436, 6.28318530718);
        float yf = yaw / 6.28318530718 * uNYaw;
        float y0 = floor(yf), yt = yf - y0;
        float y1 = mod(y0 + 1.0, uNYaw); y0 = mod(y0, uNYaw);
        float inset = 1.5 / ${CELLPX.toFixed(1)};
        vec2 loc = vec2(inset + vUv.x * (1.0 - 2.0 * inset), inset + vUv.y * (1.0 - 2.0 * inset));
        vec2 uvA = vec2((y0 + loc.x) / uNYaw, (vCell + loc.y) / uNMod), uvB = vec2((y1 + loc.x) / uNYaw, (vCell + loc.y) / uNMod);
        vec4 t = mix(texture2D(uMap, uvA), texture2D(uMap, uvB), yt);
        vec3 nv = mix(texture2D(uNMap, uvA).rgb, texture2D(uNMap, uvB).rgb, yt) * 2.0 - 1.0;
        float a = min(1.0, t.a * 1.5);
        float cov = clamp((a - 0.24) / max(fwidth(a), 0.05) + 0.5, 0.0, 1.0);
        #ifdef A2C
          if (cov < 0.01) discard;
        #else
          if (cov < 0.5) discard;
        #endif
        vec3 al = t.rgb;
        float fol = smoothstep(0.02, 0.10, al.g - al.r);
        al *= mix(vec3(1.0), vTint, fol);
        al = farLift(al, 1.0, t.a) * uCardK[int(vCell * 0.5 + 0.25)];
        vec3 n = normalize(nv.x * vBillRight + nv.y * vec3(0.0, 1.0, 0.0) + nv.z * vBillFwd);
        #ifdef A2C
          gl_FragColor = vec4(vlLit(al, n), cov);
        #else
          gl_FragColor = vec4(vlLit(al, n), 1.0);
        #endif
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
  });
}

// Nearest-opaque-texel colour fill into the transparent texels of one atlas cell (two chamfer sweeps), alpha untouched:
// the mip chain then averages leaf colour with leaf colour, not with black.
function dilateCell(data, W, x0, y0, cw, ch, thr) {
  const n = cw * ch, src = new Int32Array(n).fill(-1);
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) if (data[((y0 + y) * W + x0 + x) * 4 + 3] >= thr) src[y * cw + x] = y * cw + x;
  const dist = (p, s) => { const px = p % cw, py = (p / cw) | 0, sx = s % cw, sy = (s / cw) | 0; return (px - sx) * (px - sx) + (py - sy) * (py - sy); };
  const relax = (p, q) => { const s = src[q]; if (s < 0) return; const c = src[p]; if (c < 0 || dist(p, s) < dist(p, c)) src[p] = s; };
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) { const p = y * cw + x; if (x > 0) relax(p, p - 1); if (y > 0) { relax(p, p - cw); if (x > 0) relax(p, p - cw - 1); if (x < cw - 1) relax(p, p - cw + 1); } }
  for (let y = ch - 1; y >= 0; y--) for (let x = cw - 1; x >= 0; x--) { const p = y * cw + x; if (x < cw - 1) relax(p, p + 1); if (y < ch - 1) { relax(p, p + cw); if (x < cw - 1) relax(p, p + cw + 1); if (x > 0) relax(p, p + cw - 1); } }
  for (let p = 0; p < n; p++) {
    const s = src[p]; if (s < 0 || s === p) continue;
    const o = ((y0 + ((p / cw) | 0)) * W + x0 + (p % cw)) * 4, so = ((y0 + ((s / cw) | 0)) * W + x0 + (s % cw)) * 4;
    data[o] = data[so]; data[o + 1] = data[so + 1]; data[o + 2] = data[so + 2];
  }
}

async function loadAtlas(url, renderer) {
  let tex;
  try {
    const blob = await (await fetch(url)).blob();
    const bmp = await createImageBitmap(blob, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' });   // keeps the dilated RGB under alpha 0
    tex = new THREE.Texture(bmp);
  } catch (e) {
    tex = await new Promise((res, rej) => new THREE.TextureLoader().load(url, res, undefined, rej));
  }
  tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.premultiplyAlpha = false;
  tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping; tex.magFilter = THREE.LinearFilter; tex.minFilter = THREE.LinearMipmapLinearFilter;
  tex.generateMipmaps = true; tex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  tex.needsUpdate = true;
  return tex;
}

function parseBin(buf) {
  const jl = new DataView(buf).getUint32(0, true);
  const hdr = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, jl)));
  const base = 4 + jl, models = {};
  for (const [name, m] of Object.entries(hdr.models)) {
    const lods = m.lods.map(L => {
      const pq = new Uint16Array(buf, base + L.o, L.nv * 3), uq = new Uint16Array(buf, base + L.o + L.nv * 6, L.nv * 2), ix = new Uint16Array(buf, base + L.oi, L.ni);
      const pos = new Float32Array(L.nv * 3), uv = new Float32Array(L.nv * 2);
      for (let i = 0; i < L.nv; i++) for (let k = 0; k < 3; k++) pos[i * 3 + k] = L.mn[k] + pq[i * 3 + k] / 65535 * L.sc[k];
      for (let i = 0; i < L.nv * 2; i++) uv[i] = uq[i] / 65535;
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(new THREE.BufferAttribute(Uint16Array.from(ix), 1));
      return { geo: g, tris: L.ni / 3 };
    });
    models[name] = { h: m.h, y0: m.y0, r: m.r, lods };
  }
  return models;
}

// The card view of each model: its own (u, v) frame and size in metres at scale 1
function cardFrame(md) {
  const hh = md.h - md.y0, halfW = md.r * 1.1, halfH = hh * 0.5 * 1.08;
  return { halfW, halfH, midY: md.y0 + hh * 0.5 };
}

function bakeCards(env, atlas, models, order) {
  const R = env.ctx.renderer, nMod = order.length, W = NYAW * CELLPX, H = nMod * CELLPX;
  const wasXR = R.xr.enabled, oldRT = R.getRenderTarget(), oldClear = new THREE.Color(), oldA = R.getClearAlpha(), oldAuto = R.autoClear;
  R.getClearColor(oldClear);
  R.xr.enabled = false;   // render() must not swap in the headset camera for an offscreen bake
  const mat = new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { uMap: { value: atlas }, uMode: { value: 0 } },
    vertexShader: 'varying vec2 vUv; varying vec3 vVP; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position, 1.0); vVP = mv.xyz; gl_Position = projectionMatrix * mv; }',
    fragmentShader: `uniform sampler2D uMap; uniform float uMode; varying vec2 vUv; varying vec3 vVP;
      vec3 oetf(vec3 c) { return mix(pow(max(c, vec3(0.0)), vec3(1.0 / 2.4)) * 1.055 - 0.055, c * 12.92, vec3(lessThanEqual(c, vec3(0.0031308)))); }
      void main() { vec4 t = texture2D(uMap, vUv); if (t.a < 0.5) discard;
        if (uMode < 0.5) gl_FragColor = vec4(oetf(t.rgb), 1.0);
        else { vec3 n = normalize(cross(dFdx(vVP), dFdy(vVP))); if (n.z < 0.0) n = -n; gl_FragColor = vec4(n * 0.5 + 0.5, 1.0); } }`,
  });
  const scn = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 100), out = [];
  const mk = () => new THREE.WebGLRenderTarget(W, H, { type: THREE.UnsignedByteType, format: THREE.RGBAFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: true, generateMipmaps: false });
  try {
    R.setClearColor(0x000000, 0); R.autoClear = false;
    for (let pass = 0; pass < 2; pass++) {
      const rt = mk(); mat.uniforms.uMode.value = pass;
      rt.scissorTest = false; R.setRenderTarget(rt); R.clear(true, true, false);
      rt.scissorTest = true;
      for (let m = 0; m < nMod; m++) {
        const md = models[order[m]], f = cardFrame(md), mesh = new THREE.Mesh(md.lods[0].geo, mat);
        scn.add(mesh);
        cam.left = -f.halfW; cam.right = f.halfW; cam.top = f.halfH; cam.bottom = -f.halfH; cam.updateProjectionMatrix();
        for (let k = 0; k < NYAW; k++) {
          const a = k / NYAW * Math.PI * 2;
          cam.position.set(Math.sin(a) * 50, f.midY, Math.cos(a) * 50); cam.lookAt(0, f.midY, 0); cam.updateMatrixWorld(true);
          rt.viewport.set(k * CELLPX, m * CELLPX, CELLPX, CELLPX); rt.scissor.copy(rt.viewport);
          R.setRenderTarget(rt); R.render(scn, cam);
        }
        scn.remove(mesh);
      }
      const buf = new Uint8Array(W * H * 4); R.readRenderTargetPixels(rt, 0, 0, W, H, buf); rt.dispose();
      for (let m = 0; m < nMod; m++) for (let k = 0; k < NYAW; k++) dilateCell(buf, W, k * CELLPX, m * CELLPX, CELLPX, CELLPX, 128);
      const t = new THREE.DataTexture(buf, W, H, THREE.RGBAFormat, THREE.UnsignedByteType);
      t.colorSpace = pass === 0 ? THREE.SRGBColorSpace : THREE.NoColorSpace;
      t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter;
      t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.anisotropy = 4; t.needsUpdate = true;
      out.push(t);
    }
  } finally {
    R.setRenderTarget(oldRT); R.setClearColor(oldClear, oldA); R.autoClear = oldAuto; R.xr.enabled = wasXR; mat.dispose();
  }
  return { albedo: out[0], normals: out[1], nMod };
}

export async function loadSynty(env) {
  const { ctx, T, meta, SPECIES, hashK, writeTRS, uSet } = env;
  const R = ctx.renderer, scene = ctx.scene, base = new URL('../assets/synty/', import.meta.url).href;
  const [binBuf, atlas] = await Promise.all([fetch(base + 'synty-trees.bin').then(r => { if (!r.ok) throw new Error('synty-trees.bin ' + r.status); return r.arrayBuffer(); }), loadAtlas(base + 'synty-atlas.webp', R)]);
  const models = parseBin(binBuf);
  const order = []; SYN_MAP.forEach(names => names.forEach(n => order.push(n)));   // model index = species * 2 + variant
  for (const n of order) if (!models[n]) throw new Error('missing ' + n);
  const a2c = !!(ctx.GFX && ctx.GFX.msaa);
  const cards = bakeCards(env, atlas, models, order);
  const mats = {};
  for (let l = 0; l < 3; l++) mats['syn' + l] = makeMeshMaterial(env, atlas, a2c);
  mats.sync = makeCardMaterial(env, cards.albedo, cards.normals, cards.nMod, a2c);

  // per-tree constants (same position / yaw / lean as Classic; size = Classic's world height / the model's height)
  const n = T.n, mi = new Uint8Array(n), sc = new Float32Array(n), cy = new Float32Array(n), cw = new Float32Array(n), ch = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const sp = T.sp[i], v = hashK(T.x[i], T.z[i], 8) < 0.5 ? 0 : 1, md = models[SYN_MAP[sp][v]];
    const hc = ((meta.species[SPECIES[sp]] || {}).size_m || [0, 0, 10])[2] * T.scY[i], s = hc / md.h, f = cardFrame(md);
    mi[i] = sp * 2 + v; sc[i] = s; cy[i] = f.midY * s; cw[i] = f.halfW * 2 * s; ch[i] = f.halfH * 2 * s;
  }
  const wrS = new Uint8Array(n);
  const meshes = [], triPer = [], group = new THREE.Group(); group.name = 'TREE3D_SYNTY';
  const mkIM = (geo, mat, cap, name) => {
    const im = new THREE.InstancedMesh(geo, mat, cap);
    im.frustumCulled = false; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.count = 0; im.visible = false;
    im.castShadow = false; im.receiveShadow = false; im.matrixAutoUpdate = false; im.updateMatrix(); im.userData.noCast = true; im.userData.noBatch = true; im.name = name;
    const tn = new THREE.InstancedBufferAttribute(new Float32Array(cap * 3).fill(1), 3); tn.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aTint', tn);
    const kp = new THREE.InstancedBufferAttribute(new Float32Array(cap), 1); kp.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aKeep', kp);
    group.add(im); return im;
  };
  const triSum = [0, 0, 0];
  order.forEach((name, m) => models[name].lods.forEach((L, l) => { meshes[m * 3 + l] = mkIM(L.geo, mats['syn' + l], CAP[l], 'SYNTY_' + name.slice(3) + '_L' + l); triPer[m * 3 + l] = L.tris; triSum[l] += L.tris / order.length; }));
  const nImp = Math.min(n, 40000), quad = new THREE.PlaneGeometry(1, 1);
  const aCell = new THREE.InstancedBufferAttribute(new Float32Array(nImp), 1), aYaw = new THREE.InstancedBufferAttribute(new Float32Array(nImp), 1);
  aCell.setUsage(THREE.DynamicDrawUsage); aYaw.setUsage(THREE.DynamicDrawUsage); quad.setAttribute('aCell', aCell); quad.setAttribute('aYaw', aYaw);
  const card = mkIM(quad, mats.sync, nImp, 'SYNTY_CARDS');
  scene.add(group);
  const count = new Int32Array(25);   // 0..23 mesh slots, 24 = cards

  const writeTint = (attr, slot, i) => {
    const a = attr.array, o = slot * 3;
    if (T.sp[i] === 2 && T.list[i] === 3) { a[o] = 1.26; a[o + 1] = 1.10; a[o + 2] = 0.90; } else { a[o] = 1; a[o + 1] = 1; a[o + 2] = 1; }
  };
  const S = {
    mats, models, meshes, card, group, order, bake: cards,
    triL: triSum.slice(),                 // mean tris per tree at Synty L0 / L1 / L2 (for the budget), card = 2
    map: LOD_OF.slice(0, 5),              // Classic LOD -> Synty LOD
    reset() { count.fill(0); wrS.fill(0); },
    add(i, lod) {   // lod: Classic LOD 0..4, 5 = far card
      const m = LOD_OF[lod];
      if (wrS[i] & (1 << m)) return; wrS[i] |= 1 << m;
      if (m === 3) {
        const slot = count[24]; if (slot >= nImp) return;
        writeTRS(card.instanceMatrix.array, slot, T.x[i], T.y[i] + cy[i], T.z[i], 0, cw[i], ch[i], cw[i]);
        aCell.array[slot] = mi[i]; aYaw.array[slot] = T.yaw[i]; writeTint(card.geometry.attributes.aTint, slot, i); card.geometry.attributes.aKeep.array[slot] = T.keep[i];
        count[24] = slot + 1; return;
      }
      const k = mi[i] * 3 + m, im = meshes[k], slot = count[k]; if (slot >= CAP[m]) return;
      writeTRS(im.instanceMatrix.array, slot, T.x[i], T.y[i], T.z[i], T.yaw[i], sc[i], sc[i], sc[i], T.leanA[i], T.lean[i]);
      writeTint(im.geometry.attributes.aTint, slot, i); im.geometry.attributes.aKeep.array[slot] = T.keep[i]; count[k] = slot + 1;
    },
    finish(bands, snap, TD, TN, forced, packed) {
      let draws = 0, tris = 0;
      const upd = (im, c, withCard) => {
        im.count = c; im.visible = c > 0; if (!c) return;
        const M = im.instanceMatrix; if (M.addUpdateRange) { M.clearUpdateRanges(); M.addUpdateRange(0, c * 16); } M.needsUpdate = true;
        const tn = im.geometry.attributes.aTint; if (tn.addUpdateRange) { tn.clearUpdateRanges(); tn.addUpdateRange(0, c * 3); } tn.needsUpdate = true;
        const kp = im.geometry.attributes.aKeep; if (kp.addUpdateRange) { kp.clearUpdateRanges(); kp.addUpdateRange(0, c); } kp.needsUpdate = true;
        if (withCard) { aCell.needsUpdate = true; aYaw.needsUpdate = true; }
        draws++;
      };
      for (let k = 0; k < 24; k++) { upd(meshes[k], count[k]); tris += count[k] * triPer[k]; packed['syn_' + k] = count[k]; }
      upd(card, count[24], true); tris += count[24] * 2; packed.syn_card = count[24];
      for (let m = 0; m < 4; m++) {
        const U = (m < 3 ? mats['syn' + m] : mats.sync).uniforms, ob = bands[OUT_BAND[m]];
        uSet(U.uTD, TD, snap); uSet(U.uTN, TN, snap); uSet(U.uOutS, ob.outS, snap); uSet(U.uOutE, ob.outE, snap);
        uSet(U.uInS, (m && !forced) ? bands[IN_BAND[m]].outS : -2, snap); uSet(U.uInE, (m && !forced) ? bands[IN_BAND[m]].outE : -1, snap);
      }
      return { draws, tris };
    },
    hide() { for (const im of meshes) { im.count = 0; im.visible = false; } card.count = 0; card.visible = false; },
  };
  return S;
}

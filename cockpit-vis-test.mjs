// v1.31.12 regression: the cockpit's switches / knobs / valves must stay drawn (and the zoom passes must put the world back) whatever graphics setting is changed.
// node cockpit-vis-test.mjs   (ZP_ONLY=1 runs just the zoom-pass check; needs puppeteer-core + Chrome: PUPPETEER_CORE=/path/to/puppeteer-core, CHROME=/usr/bin/google-chrome)
import fs from 'fs'; import http from 'http'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url), here = path.dirname(new URL(import.meta.url).pathname);
const puppeteer = require(process.env.PUPPETEER_CORE || '/workspace/bpt/pp/node_modules/puppeteer-core');
let html = fs.readFileSync(path.join(here, 'index.html'), 'utf8'); const i = html.lastIndexOf('</script>');
html = html.slice(0, i) + '\nwindow.__bp = s => eval(s); window.__ready = true;\n' + html.slice(i);
const MIME = { '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.glb': 'model/gltf-binary', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/' || u === '/index.html') { r.setHeader('content-type', 'text/html'); return r.end(html); }
  const f = path.join(here, u); if (!f.startsWith(here) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', MIME[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: 'new', protocolTimeout: 300000, args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=320,180', '--autoplay-policy=no-user-gesture-required'] });
const pg = await b.newPage(); await pg.setViewport({ width: 320, height: 180 }); const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|404/.test(m.text())) errs.push(m.text()); });
await pg.goto(`http://127.0.0.1:${port}/?nosave&nointro`, { waitUntil: 'load', timeout: 180000 }); await pg.waitForFunction('window.__ready', { timeout: 180000 });
const E = s => pg.evaluate(s => window.__bp(s), s), frames = async n => { for (let k = 0; k < n; k++) await pg.evaluate(() => new Promise(r => requestAnimationFrame(r))); };
let fails = 0; const ok = (c, msg) => { console.log((c ? 'OK   ' : 'FAIL ') + msg); if (!c) fails++; };
await E(`window.INV = () => { const bad = [], inB = new Map(); for (const B of BATCH.list) for (const e of B.mem) inB.set(e.o, B);
  plane.traverse(o => { if (!o.isMesh) return; const m30 = o.layers.mask === (1 << BATCH.LAYER), B = inB.get(o), nm = o.name || o.uuid.slice(0, 6);
    if (m30 && !B) bad.push('orphan30 ' + nm); if (m30 && B && (!B.mesh.visible || !B.mesh.parent || !B.mesh.geometry.attributes.position)) bad.push('batchDead ' + nm);
    if (!m30 && B) bad.push('member-not-30 ' + nm); if (!m30 && o.layers.mask !== 1 && o.layers.mask !== 0) bad.push('oddmask ' + o.layers.mask + ' ' + nm);
    const e = o.matrixWorld.elements; for (let i = 0; i < 16; i++) if (!isFinite(e[i])) { bad.push('nan-matrix ' + nm); break; } });
  for (const k in SW) { const o = SW[k].mesh; if (!(o.layers.mask === 1 || (o.layers.mask === (1 << 30) && inB.has(o)))) bad.push('SW ' + k + ' lost ' + o.layers.mask); let v = true; for (let q = o; q; q = q.parent) if (!q.visible) v = false; if (!v) bad.push('SW ' + k + ' hidden');
    const m = o.material; if (m && (m.visible === false || m.opacity === 0)) bad.push('SW ' + k + ' material off'); }
  for (const B of BATCH.list) if (B.root === plane && B.mem.length >= 2 && !B.mesh.visible) bad.push('plane batch hidden');
  if (scene.matrixWorldAutoUpdate !== true) bad.push('matrixWorldAutoUpdate off'); if (!(renderer.xr.enabled === true)) bad.push('xr.enabled off'); return bad; }; 1`);
await E('toPlane(); 1'); await frames(30);
const nb = JSON.parse(await E('JSON.stringify(Object.keys(SW).length)')); ok(nb >= 5, 'cockpit has ' + nb + ' interactables');
const check = async what => { await frames(3); const bad = JSON.parse(await E('JSON.stringify(INV())')); ok(!bad.length, what + (bad.length ? ' -> ' + bad.slice(0, 4).join('; ') : '')); };
await check('start');
// every graphics option value, one after another, with the cockpit switches in the state they get moved to
await E('ENG.valve = false; ENG.mix = 0; ENG.carb = 1; ENG.master = 1; ENG.mags = 2; 1'); await frames(10);
const opts = JSON.parse(await E(`JSON.stringify(GFX_OPT.filter(o => o[2] && !['msaa', 'hz', 'scale'].includes(o[0])).map(o => [o[0], o[2]]))`));
if (!process.env.ZP_ONLY) for (const [k, vals] of opts) for (const v of vals) { await E(`gfxSet('${k}', ${v}, true); 1`); await check(`gfxSet ${k}=${v}`); }
if (!process.env.ZP_ONLY) for (const p of ['PERFORMANCE', 'BALANCED', 'QUALITY', 'PERFORMANCE']) { await E(`gfxPreset('${p}'); 1`); await check('preset ' + p); }
if (!process.env.ZP_ONLY) for (let s = 0; s <= 5; s++) { await E(`dynSet(${s}, true); 1`); await check('auto-quality step ' + s); } await E('dynSet(0, true); 1');
// a zoom pass that throws must still put the world back (matrices live, head rig shown, XR on)
const z = JSON.parse(await E(`(() => { const out = {}; const rr = renderer.render, head0 = []; const w = () => { throw new Error('forced'); };
  BINO.on = true; renderer.xr.enabled = true; renderer.render = w; try { binoRender(); out.thrown = 0; } catch (e) { out.thrown = 1; } renderer.render = rr;
  out.mwau = scene.matrixWorldAutoUpdate; out.xr = renderer.xr.enabled; out.disk = BINO.disk.visible; out.rt = renderer.getRenderTarget() === null; BINO.on = false; return JSON.stringify(out); })()`));
ok(z.thrown === 1 && z.mwau === true && z.xr === true && z.disk === true && z.rt, 'binoRender restores matrices / XR / target after a throw ' + JSON.stringify(z));
await check('after forced zoom-pass failure'); ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
await b.close(); srv.close(); console.log(fails ? fails + ' FAILED' : 'cockpit-vis-test: all OK'); process.exit(fails ? 1 : 0);

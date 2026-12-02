// v1.31.23 regression: NEW STORY (the in-place restart a headset uses, svInPlace) must be a complete reset of the Cub and of everything a run leaves behind.
// Crash the Cub in several ways (+ dirty the session: truck, weather, jobs, rescue call, carried items, switches), restart, and the state + visuals must equal a fresh boot.
// node story-reset-test.mjs   (needs puppeteer-core + Chrome: PUPPETEER_CORE=/path/to/puppeteer-core, CHROME=/usr/bin/google-chrome; ONLY=gear,fatal picks scenarios)
import fs from 'fs'; import http from 'http'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url), here = path.dirname(new URL(import.meta.url).pathname);
const puppeteer = require(process.env.PUPPETEER_CORE || '/workspace/bpt/pp/node_modules/puppeteer-core');
let html = fs.readFileSync(path.join(here, 'index.html'), 'utf8'); const i = html.lastIndexOf('</script>');
html = html.slice(0, i) + '\nwindow.__bp = s => eval(s); window.__ready = true;\n' + html.slice(i);
const MIME = { '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.glb': 'model/gltf-binary', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/' || u === '/index.html') { r.setHeader('content-type', 'text/html'); return r.end(html); }
  const f = path.join(here, u); if (!f.startsWith(here) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', MIME[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: 'new', protocolTimeout: 600000, args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=320,180', '--autoplay-policy=no-user-gesture-required'] });
let fails = 0; const ok = (c, msg) => { console.log((c ? 'OK   ' : 'FAIL ') + msg); if (!c) fails++; };
async function open(q) { const pg = await b.newPage(); await pg.setViewport({ width: 320, height: 180 }); const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|404/.test(m.text())) errs.push(m.text()); });
  await pg.goto(`http://127.0.0.1:${port}/?${q}`, { waitUntil: 'load', timeout: 180000 }); await pg.waitForFunction('window.__ready', { timeout: 180000 });
  return { pg, errs, E: s => pg.evaluate(s => window.__bp(s), s), frames: async n => { for (let k = 0; k < n; k++) await pg.evaluate(() => new Promise(r => requestAnimationFrame(r))); } }; }
// the curated state: everything a crash or a run can leave behind (timers / noise left out)
const CS = `window.CSNAP = () => { const r = v => Math.round(v * 1000) / 1000, a = x => Array.from(x, r), X = CRX, bp = blade.geometry.attributes.position.array, bb = X.bladeBase; let bd = 0; for (let i = 0; i < bp.length; i++) bd = Math.max(bd, Math.abs(bp[i] - bb[i]));
  return { eco: { hrs: r(ECO.hrs), svc: r(ECO.svc), oil: r(ECO.oil), tyre: r(ECO.tyre), brake: r(ECO.brake), gear: r(ECO.gear), eng: r(ECO.eng), seized: ECO.seized, ldg: ECO.ldg, crashC: ECO.crashC === undefined ? null : ECO.crashC, cr: ECO.cr, wow: ECO.wow },
    crx: { st: X.st, kind: X.kind, dmg: a(X.dmg), eff: a(X.eff), info: X.info, pend: X.pend, n: X.n, ov: X.ov.visible, gun: X.gun.visible, fb: X.fb.visible, fq: X.fq.visible, tq: X.tq.visible, held: !!X.held, a: r(X.a), bladeBend: r(bd), snd: X.snd.n },
    health: r(HEALTH.hp), survHealth: r(SURV.health), ac: { crashed: ac.crashed, why: ac.crashReason, vel: a(ac.vel), w: a(ac.w), pos: a(ac.pos), q: a(ac.q), flap: ac.flap, gdn: ac.gdn, engineOut: ac.engineOut, ctl: Object.values(ac.ctl).map(r) },
    fuel: r(fuel), flapNotch, trim: r(TRIM.v), crashTimer: r(crashTimer), mode,
    eng: { valve: ENG.valve, master: ENG.master, mix: ENG.mix, carb: ENG.carb, mags: ENG.mags, starter: ENG.starter, cranking: ENG.cranking, wet: r(ENG.wet), temp: r(ENG.temp), running: ENG.running },
    upg: { fit: UPG.tank + '' + UPG.tyres + UPG.pod + UPG.light + UPG.radio, own: Object.values(UPG.own).join(''), aux: UPG.aux, kown: Object.keys(UPG.kown).length, gk: UPG.gk },
    dlv: { cash: DLV.cash, paid: DLV.paid, done: DLV.done, items: DLV.items.length, iseq: DLV.iseq, spent: DLV.spent === undefined ? null : DLV.spent, active: DLV_STRIPS.reduce((n, S) => n + (DLV.offers[S.id] || []).filter(j => j.st === 'active').length, 0) },
    emg: { jobs: EMG.jobs.length, call: !!EMG.call, done: EMG.done }, wx: { s: WX.s, P: WX_K.map(k => r(WX.P[k])), E: WX_K.map(k => r(WX.E[k])) },
    trk: { in: TRK.in, v: r(TRK.v), gear: TRK.gear, eng: TRK.eng, li: TRK.li, ign: TRK.ign, odo: r(TRK.odo), thr: r(TRK.thr), brk: r(TRK.brk), wip: TRK.wip, x: r(TRK.x), z: r(TRK.z) },
    story: { on: STORY.on, act: STORY.act, paid: STORY.paid, fee: STORY.fee, ext: STORY.ext, snow: STORY.snow, said: Object.keys(STORY.said).sort().join(), read: Object.keys(STORY.read).join() },
    hunt: { shots: HUNT.shots, hits: HUNT.hits, kills: HUNT.kills }, fish: { creel: FISH.creel.length, own: Object.keys(FISH.own).length }, pk: PK.hk.map(x => x || null), disc: DISC.n }; };
window.DIRTY = () => { fuel = 6; flapNotch = 2; TRIM.v = 0.4; ENG.master = true; ENG.mags = 3; ENG.mix = 1; ENG.valve = true; ENG.temp = 80; ENG.running = true; wxSet('storm', true); DAY.h = 21.5; updateDay(0);
  emgNewCall(); if (EMG.call) emgAccept(null); for (const S of DLV_STRIPS) { const L = DLV.offers[S.id]; if (L && L[0] && L[0].st === 'offer') { L[0].st = 'active'; break; } } DLV.cash = 4321; DLV.done = 5; DLV.paid = 900;
  pkPut('torch', true); pkPut('flare', true); HUNT.shots = 7; HUNT.hits = 3; FISH.creel.push({}); STORY.said.glint = 1; STORY.act = 2; STORY.paid = 500; UPG.own.tank = 1; TRK.v = 12; TRK.gear = 3; TRK.li = true; TRK.odo = 900; return 1; };
1`;
const P = await open('nosave&nointro&story'); await P.E(CS); await P.frames(40);
const fresh = JSON.parse(await P.E('JSON.stringify(CSNAP())'));
ok(fresh.crx.st === 'ok' && fresh.crx.dmg.every(v => v === 0) && fresh.eco.gear === 0 && fresh.health === 100 && fresh.mode === 'foot', 'fresh boot is undamaged, on foot, 100% health');
const diff = (a, b, p, out) => { if (typeof a !== 'object' || a === null || typeof b !== 'object' || b === null) { if (typeof a === 'number' && typeof b === 'number' && Math.abs(a - b) < Math.max(0.02, 0.01 * Math.abs(a))) return; if (JSON.stringify(a) !== JSON.stringify(b)) out.push(p + ': fresh=' + JSON.stringify(a) + ' after=' + JSON.stringify(b)); return; }
  for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) diff(a[k], b[k], p + '.' + k, out); };
const SC = { gear: ['hard landing (1100 fpm)', [0, -5.6, 6], 30], nose: ['prop strike - nose in', [0, -9, 22], 30], water: ['hard landing on the water (1500 fpm)', [0, -7.5, 20], 30], wheelsWater: ['wheels down on the water - it flipped onto its back', [0, -3, 25], 30],
  floats: ['floats crushed', [0, -6, 10], 30], cliff: ['flew into trees / terrain', [0, -12, 40], 25], fatalWake: ['flew into trees / terrain', [0, -12, 40], 320], wing: ['wing strike on the ground', [0, -4, 18], 30] };
for (const sc of (process.env.ONLY || Object.keys(SC).join(',')).split(',')) { const [why, vel, fr] = SC[sc];
  await P.E('toPlane(); 1'); await P.frames(8); await P.E('DIRTY()'); await P.frames(5);
  await P.E(`ac.vel = ${JSON.stringify(vel)}; crash(ac, ${JSON.stringify(why)}); 1`); await P.frames(fr);
  const hurt = JSON.parse(await P.E('JSON.stringify(CSNAP())')); ok(hurt.crx.dmg.some(v => v > 0.1) && hurt.eco.gear > 0 && hurt.health < 100, sc + ': the crash really damaged the Cub (dmg ' + hurt.crx.dmg.map(v => v.toFixed(2)).join('/') + ', gear ' + hurt.eco.gear + ', hp ' + hurt.health + ', ' + hurt.crx.st + ')');
  await P.E('svInPlace(true, true); 1'); await P.frames(40);
  const aft = JSON.parse(await P.E('JSON.stringify(CSNAP())')); const o = []; diff(fresh, aft, '', o);
  ok(!o.filter(x => !/^\.(ac\.ctl|eng\.temp|upg\.aux)/.test(x)).length, sc + ': after NEW STORY the Cub, the pilot and the run state equal a fresh boot' + (o.length ? ' -> ' + o.slice(0, 6).join(' | ') : '')); }
ok(!P.errs.length, 'no page errors ' + P.errs.slice(0, 3).join(' | '));
// the save: a damaged Cub is saved with its damage (existing eco blob: cx / hp); NEW STORY must not write it back, and a reload must be undamaged
const S = await open('nointro&story'); await S.E(CS); await S.frames(30); await S.E('toPlane(); 1'); await S.frames(5); await S.E('ac.vel = [0, -9, 22]; crash(ac, "prop strike - nose in"); 1'); await S.frames(30); await S.E('saveGame("test"); 1');
const sv = JSON.parse(await S.E('localStorage.getItem(SAVE_KEY)')); ok(sv && sv.eco && sv.eco.cx.some(v => v > 0.1) && sv.eco.hp < 100 && sv.eco.gear > 0, 'a crash is saved in the existing eco blob (cx ' + (sv && sv.eco && sv.eco.cx.map(v => v.toFixed(1)).join('/')) + ', hp ' + (sv && sv.eco && sv.eco.hp) + ')');
await S.pg.reload({ waitUntil: 'load' }); await S.pg.waitForFunction('window.__ready'); await S.E(CS); await S.frames(30);
const ld = JSON.parse(await S.E('JSON.stringify(CSNAP())')); ok(ld.crx.dmg.some(v => v > 0.1) && ld.eco.gear > 0 && ld.health < 100, 'an existing damaged save still loads damaged (continue is unchanged)');
await S.E(`localStorage.removeItem(SAVE_KEY); svInPlace(true, true); 1`); await S.frames(30);
const sv2 = JSON.parse(await S.E('localStorage.getItem(SAVE_KEY)')); ok(sv2 && sv2.eco.cx.every(v => v === 0) && sv2.eco.hp === 100 && sv2.eco.gear === 0 && sv2.eco.eng === 0, 'the save NEW STORY writes is undamaged (cx all 0, hp 100)');
await S.pg.reload({ waitUntil: 'load' }); await S.pg.waitForFunction('window.__ready'); await S.E(CS); await S.frames(30);
const rl = JSON.parse(await S.E('JSON.stringify(CSNAP())')); ok(rl.crx.dmg.every(v => v === 0) && rl.eco.gear === 0 && rl.health === 100 && rl.crx.ov === false, 'and a reload after NEW STORY is an undamaged Cub');
// LOAD in place of a saved game with damage puts the saved damage back (not the live one), and of one without damage clears the live one
await S.E('toPlane(); ac.vel = [0, -12, 40]; crash(ac, "flew into trees / terrain"); 1'); await S.frames(20); await S.E('localStorage.setItem(SAVE_KEY, JSON.stringify(Object.assign(JSON.parse(localStorage.getItem(SAVE_KEY)), { eco: Object.assign(ecoSave(), { cx: [0, 0, 0, 0, 0, 0, 0, 0], hp: 100, gear: 0, eng: 0 }) }))); svInPlace(false, true); 1'); await S.frames(30);
const lp = JSON.parse(await S.E('JSON.stringify(CSNAP())')); ok(lp.crx.dmg.every(v => v === 0) && lp.eco.gear === 0 && lp.health === 100 && lp.crx.st === 'ok', 'LOAD in place of a saved undamaged Cub clears the live wreck');
ok(!S.errs.length, 'no page errors (save pages) ' + S.errs.slice(0, 3).join(' | '));
await b.close(); srv.close(); console.log(fails ? fails + ' FAILED' : 'story-reset-test: all OK'); process.exit(fails ? 1 : 0);

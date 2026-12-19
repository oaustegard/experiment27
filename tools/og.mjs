// Renders the 1200x630 link-preview image of each listed page of one experiment: a screenshot
// of the page in a card with its title and blurb, written where tools/check.py expects it
// (`image`, else og.jpg beside the page). Ported from oaustegard/experiments _lib/og_cards.mjs.
//   NODE_PATH=$(npm root -g) node tools/og.mjs <exp-dir> [--force]
//   NODE_PATH=$(npm root -g) node tools/og.mjs --index    the index page's card, tools/index-card.jpg (tools/site.py ships it)
// Per page, an `og` table in [[pages]] tunes it: og = {mode = "text"} skips the screenshot
// (a page that renders blank headless), og = {wait = 6000} waits longer, og = {viewport = [w, h]}.
import {createRequire} from 'node:module';
import {createServer} from 'node:http';
import {execFileSync} from 'node:child_process';
import {readFileSync, writeFileSync, existsSync, statSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname, join, extname, resolve} from 'node:path';
const require = createRequire(import.meta.url);
const {chromium} = require('playwright');
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const expDir = args.find(a => !a.startsWith('--'));
const indexCard = args.includes('--index');
if (!expDir && !indexCard) { console.error('usage: node tools/og.mjs <exp-dir> [--force] | --index'); process.exit(2); }
const force = args.includes('--force') || indexCard;
const pages = indexCard
  ? [{slug: 'index', image_src: 'tools/index-card.jpg', og: {mode: 'text'}, title: 'Experiments 2027',
      blurb: 'Every interactive page from Muninn\'s 2027 experiments, newest first.',
      experiment: 'experiment27.austegard.com'}]
  : JSON.parse(execFileSync('python3', [join(ROOT, 'tools/pages.py'), resolve(expDir)], {encoding: 'utf8'}));
if (!pages.length) { console.log('og: no listed pages'); process.exit(0); }

const MIME = {'.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.css': 'text/css',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.wasm': 'application/wasm', '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.webp': 'image/webp'};
const server = createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
  const f = join(ROOT, p);
  if (!f.startsWith(ROOT) || !existsSync(f) || statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  const t = MIME[extname(f)] || 'application/octet-stream';
  r.writeHead(200, {'content-type': t.startsWith('text/') || t.includes('javascript') || t.includes('json') ? t + '; charset=utf-8' : t}); r.end(readFileSync(f));
}).listen(0);
const base = `http://localhost:${server.address().port}/`;
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));

const FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,650&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono:wght@500&display=swap">';
const CSS = `*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;overflow:hidden;background:#f6f7f4;color:#1d2321;font-family:"IBM Plex Sans",system-ui,sans-serif;position:relative}
.eyebrow{position:absolute;left:56px;top:48px;font:500 18px "IBM Plex Mono",monospace;color:#5d6762}
h1{font:650 56px/1.04 Fraunces,Georgia,serif;margin:0;letter-spacing:-.01em}
.txt{position:absolute;left:56px;top:96px;bottom:84px;display:flex;flex-direction:column;justify-content:center;gap:22px}
p{margin:0;font-size:25px;line-height:1.4;color:#3d4743;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:5;overflow:hidden}
.foot{position:absolute;left:56px;bottom:40px;font:500 18px "IBM Plex Mono",monospace;color:#2f6b5a}
.shot{position:absolute;right:48px;top:48px;width:600px;height:534px;border-radius:14px;border:1px solid #d5dad5;box-shadow:0 12px 36px rgba(20,30,25,.18);background:#fff center top/cover no-repeat}
.bar{position:absolute;left:0;right:0;bottom:0;height:10px;background:#2f6b5a}`;
const card = (e, shotUrl) => `<!doctype html><meta charset="utf-8">${FONTS}<style>${CSS}
.txt{width:${shotUrl ? 440 : 1000}px}h1{font-size:${shotUrl ? 52 : 76}px}p{font-size:${shotUrl ? 24 : 32}px;-webkit-line-clamp:${shotUrl ? 6 : 5}}</style>
<div class="eyebrow">oaustegard/experiment27</div><div class="txt"><h1>${esc(e.title)}</h1><p>${esc(e.blurb || '')}</p></div>
${shotUrl ? `<div class="shot" style="background-image:url(${shotUrl})"></div>` : ''}<div class="foot">${esc(e.experiment)}</div><div class="bar"></div>`;

const browser = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--enable-unsafe-webgpu', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream']});
for (const e of pages) {
  const out = join(ROOT, e.image_src);
  if (!force && existsSync(out)) { console.log(`${e.slug}: kept ${e.image_src}`); continue; }
  const o = e.og || {};
  let shotUrl = null, note = 'text';
  if (o.mode !== 'text') {
    const [w, h] = o.viewport || [800, 712];
    const ctx = await browser.newContext({viewport: {width: w, height: h}, deviceScaleFactor: 1, permissions: ['camera', 'microphone']});
    const pg = await ctx.newPage();
    try {
      await pg.goto(base + e.src, {waitUntil: 'load', timeout: 25000});
      await pg.waitForTimeout(o.wait || 3000);
      shotUrl = 'data:image/jpeg;base64,' + (await pg.screenshot({type: 'jpeg', quality: 85})).toString('base64'); note = 'shot';
    } catch (err) { note = 'text (' + String(err.message).split('\n')[0].slice(0, 60) + ')'; }
    await ctx.close();
  }
  const ctx = await browser.newContext({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
  const pg = await ctx.newPage();
  await pg.setContent(card(e, shotUrl), {waitUntil: 'networkidle'}); await pg.waitForTimeout(400);
  writeFileSync(out, await pg.screenshot({type: 'jpeg', quality: 86}));
  await ctx.close(); console.log(`${e.slug}: ${note} -> ${e.image_src}`);
}
await browser.close(); server.close();

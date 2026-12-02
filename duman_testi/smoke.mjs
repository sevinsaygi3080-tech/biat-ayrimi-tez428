#!/usr/bin/env node
/**
 * smoke.mjs — bagimsiz duman testi (headless Chromium, Xvfb GEREKMEZ)
 *
 *   node smoke.mjs <url> [--shot dosya.png] [--wait ms] [--grep "metin"] [--timeout ms]
 *
 * Cikis kodu: 0 = hepsi gecti, 1 = en az bir test kaldi.
 */
import { chromium } from 'playwright';
import { writeFileSync, mkdirSync } from 'fs';
import { dirname } from 'path';

const args = process.argv.slice(2);
const url = args[0];
if (!url) { console.error('kullanim: node smoke.mjs <url> [--shot x.png]'); process.exit(2); }
const opt = (k, d) => { const i = args.indexOf(k); return i > -1 ? args[i + 1] : d; };
const SHOT  = opt('--shot', 'shots/duman.png');
const WAIT  = parseInt(opt('--wait', '0'), 10);
const GREP  = opt('--grep', null);
const TMO   = parseInt(opt('--timeout', '30000'), 10);

mkdirSync(dirname(SHOT), { recursive: true });
const browser = await chromium.launch({ headless: true });
const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
const page = await ctx.newPage();

const jsErrors = [], reqFailed = [], consoleErr = [];
page.on('pageerror', e => jsErrors.push(e.message));
page.on('requestfailed', r => reqFailed.push(`${r.url()} :: ${r.failure()?.errorText}`));
page.on('console', m => { if (m.type() === 'error') consoleErr.push(m.text()); });

const rows = []; let rc = 0;
const check = async (name, fn) => {
  try { const d = await fn(); rows.push([true, name, String(d ?? '')]); }
  catch (e) { rc = 1; rows.push([false, name, String(e.message).slice(0, 150)]); }
};

await check('HTTP 200', async () => {
  const r = await page.goto(url, { waitUntil: 'networkidle', timeout: TMO });
  if (!r) throw new Error('yanit yok');
  if (r.status() >= 400) throw new Error('status ' + r.status());
  return 'status ' + r.status();
});
await check('sayfa yuklendi', async () => {
  const st = await page.evaluate(() => document.readyState);
  if (st !== 'complete') throw new Error('readyState=' + st);
  return st;
});
await check('baslik var', async () => {
  const t = (await page.title()).trim();
  if (!t) throw new Error('title bos');
  return t;
});
await check('icerik var', async () => {
  const txt = (await page.locator('body').innerText()).trim();
  if (txt.length < 30) throw new Error('cok az icerik: ' + txt.length);
  return txt.length + ' karakter';
});
if (GREP) await check(`metin: "${GREP}"`, async () => {
  const n = await page.getByText(GREP, { exact: false }).count();
  if (n === 0) throw new Error('bulunamadi');
  return n + ' eslesme';
});
await check('JS hatasi yok', async () => {
  if (jsErrors.length) throw new Error(jsErrors.slice(0, 2).join(' | '));
  return '0';
});
await check('konsol hatasi yok', async () => {
  if (consoleErr.length) throw new Error(consoleErr.slice(0, 2).join(' | '));
  return '0';
});
await check('basarisiz istek yok', async () => {
  const ok = reqFailed.filter(u => !/favicon/.test(u));
  if (ok.length) throw new Error(ok.slice(0, 2).join(' | '));
  return '0';
});
await check('yatay tasma yok', async () => {
  const o = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  if (o > 2) throw new Error(o + 'px tasma');
  return '0px';
});
if (WAIT) await page.waitForTimeout(WAIT);
await check('ekran goruntusu', async () => { await page.screenshot({ path: SHOT, fullPage: true }); return SHOT; });

await browser.close();
const w1 = Math.max(...rows.map(r => r[1].length));
for (const [ok, name, d] of rows) console.log(`${ok ? '\x1b[32mGECTI\x1b[0m' : '\x1b[31mKALDI\x1b[0m'} ${name.padEnd(w1)}  ${d}`);
const g = rows.filter(r => r[0]).length;
console.log(`\nSONUC: ${g}/${rows.length} gecti  ·  cikis ${rc}`);
writeFileSync('sonuc.json', JSON.stringify({ url, rc, gecti: g, toplam: rows.length,
  sonuclar: rows.map(([ok, name, detail]) => ({ ok, name, detail })) }, null, 2));
process.exit(rc);

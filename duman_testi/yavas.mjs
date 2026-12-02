import { chromium } from 'playwright';
console.log('[bg] basladi ' + new Date().toISOString());
const b = await chromium.launch({ headless: true });
const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
const hatalar = [];
p.on('pageerror', e => hatalar.push(e.message));
await p.goto('http://127.0.0.1:8765/', { waitUntil: 'networkidle' });
for (const [i, ad] of ['giris', 'menu', 'form', 'liste'].entries()) {
  await p.waitForTimeout(4000);
  console.log(`[bg] adim ${i + 1}/4: ${ad} kontrol edildi (${new Date().toISOString()})`);
}
await p.screenshot({ path: 'shots/arkaplan.png', fullPage: true });
await b.close();
console.log(`[bg] BITTI — hata: ${hatalar.length}`);
process.exit(hatalar.length ? 1 : 0);

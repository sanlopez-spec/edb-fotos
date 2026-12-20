// Captura de una o varias tarjetas, esperando a que cada foto termine de decodificar.
// Uso: node ver_tarjeta.js <url base> <carpeta> <ancho> <id> [id ...]
const { chromium } = require('playwright');
const [base, out, ancho, ...ids] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: +ancho, height: 900 }, deviceScaleFactor: +ancho < 600 ? 2 : 1 });
  const page = await ctx.newPage();
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(500);
  for (const id of ids) {
    await page.locator('#b-' + id).scrollIntoViewIfNeeded();
    const r = await page.evaluate(async id => { const i = document.querySelector('#b-' + id + ' .armada img'); if (!i) return 'sin foto'; i.loading = 'eager'; try { await i.decode(); } catch (e) { return 'error ' + e; } return i.naturalWidth + 'x' + i.naturalHeight + ' visible ' + Math.round(i.getBoundingClientRect().width); }, id);
    await page.waitForTimeout(400);
    await page.locator('#b-' + id + ' .info').screenshot({ path: out + '/tarjeta_' + ancho + '_' + id + '.png' });
    console.log(id, r);
  }
  await browser.close();
})();

// Prueba local de la pagina de propuestas con una base simulada.
// Uso: node probar_pagina.js <url base> <carpeta de capturas>
const { chromium } = require('playwright');
const base = process.argv[2], out = process.argv[3];
const mock = (seed) => `
  window.__docs = ${JSON.stringify(seed || {})}; window.__writes = [];
  (() => { const ls = [];
    const snap = () => ({ docs: Object.keys(window.__docs).map(id => ({ id, exists: true, data: () => window.__docs[id] })), metadata: { fromCache: false } });
    window.claude = { use: async n => n === 'db' ? {
      collection: () => ({ onSnapshot: (cb) => { ls.push(cb); setTimeout(() => cb(snap()), 60); return () => {}; } }),
      doc: p => ({ set: async d => { window.__docs[p.split('/')[1]] = JSON.parse(JSON.stringify(d)); window.__writes.push(p); ls.forEach(cb => cb(snap())); } })
    } : null };
  })();`;
const ok = (c, m) => { console.log((c ? 'OK   ' : 'FALLA ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [];
  // 1. Celular, con base simulada
  let ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(mock({}));
  let page = await ctx.newPage();
  page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok(await page.locator('.box').count() === 10, '10 tarjetas');
  ok((await page.textContent('#nPend')).trim() === '10', 'faltan 10 al abrir');
  ok(/Se guarda solo/.test(await page.textContent('#estado')), 'estado conectado');
  const sw = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(sw <= 0, 'sin scroll horizontal en celular (' + sw + ')');
  const rotas = await page.evaluate(async () => { const im = [...document.images]; await Promise.all(im.map(i => { i.loading = 'eager'; return i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }); })); return im.filter(i => !i.naturalWidth).map(i => i.src); });
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  await page.screenshot({ path: out + '/cel_1_arriba.png' });
  await page.locator('#b-t1-fernet').screenshot({ path: out + '/cel_2_tarjeta.png' });
  // interacciones
  await page.click('#ok-t1-fernet');
  await page.click('#q-t1-fernet-entra-0');
  await page.fill('#c-t1-tennessee', 'Bourbon'); await page.fill('#q-t1-tennessee-alto', '9,5');
  await page.fill('#g-t1-vino', 'Cambiá el vino por el Malbec-Malbec'); await page.click('#q-t1-vino-precio-1');
  await page.click('#no-t1-rubias');
  await page.click('#ok-t1-gin'); await page.fill('#q-t1-gin-caja_medidas', '12 x 25 x 30');
  await page.locator('#g-t1-vino').blur(); await page.waitForTimeout(1600);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t1-fernet'] && d['t1-fernet'].estado === 'ok' && d['t1-fernet'].resp.entra === 'Sí', 'fernet: va + entra Sí');
  ok(d['t1-tennessee'] && d['t1-tennessee'].otro === 'Bourbon' && d['t1-tennessee'].queda === 'Box Bourbon' && d['t1-tennessee'].resp.alto === '9,5', 'tennessee: otro nombre + alto');
  ok(d['t1-vino'] && /Malbec-Malbec/.test(d['t1-vino'].sug) && d['t1-vino'].resp.precio === 'Por el par' && d['t1-vino'].estado === '', 'vino: sugerencia + precio');
  ok(d['t1-rubias'] && d['t1-rubias'].estado === 'no', 'rubias: no va');
  ok(d['t1-gin'] && d['t1-gin'].resp.caja_medidas === '12 x 25 x 30', 'gin: medidas');
  ok((await page.textContent('#h-t1-tennessee')) === 'Box Bourbon', 'titulo cambia al escribir otro nombre');
  const cnt = await page.evaluate(() => ['nOk', 'nNo', 'nSug', 'nPend'].map(i => document.getElementById(i).textContent).join('/'));
  ok(cnt === '2/1/2/5', 'contadores 2/1/2/5 -> ' + cnt);
  console.log('RESUMEN:', (await page.textContent('#rTot')).trim()); console.log(await page.evaluate(() => [...document.querySelectorAll('#rList li')].map(l => l.value + '. ' + l.textContent).join('\n')));
  await page.selectOption('#filtro', 'pend'); ok(await page.locator('.box:not(.hide)').count() === 5, 'filtro Faltan muestra 5');
  await page.selectOption('#filtro', 'sug'); ok(await page.locator('.box:not(.hide)').count() === 2, 'filtro Con sugerencia muestra 2');
  await page.selectOption('#filtro', 'all');
  await page.screenshot({ path: out + '/cel_3_marcada.png', fullPage: true });
  // quitar una marca
  await page.click('#ok-t1-fernet'); await page.waitForTimeout(300);
  ok((await page.evaluate(() => window.__docs['t1-fernet'].estado)) === '', 'se puede desmarcar');
  const seed = await page.evaluate(() => window.__docs);
  await ctx.close();
  // 2. Compu, con lo guardado en la base y sin nada en el dispositivo
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(seed));
  page = await ctx.newPage(); page.on('pageerror', e => errs.push(String(e)));
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await page.inputValue('#c-t1-tennessee')) === 'Bourbon' && (await page.inputValue('#q-t1-tennessee-alto')) === '9,5', 'compu: trae nombre y alto guardados');
  ok((await page.getAttribute('#no-t1-rubias', 'aria-pressed')) === 'true', 'compu: trae el No va');
  ok((await page.getAttribute('#q-t1-vino-precio-1', 'aria-pressed')) === 'true', 'compu: trae la opcion marcada');
  ok((await page.inputValue('#g-t1-vino')).includes('Malbec-Malbec'), 'compu: trae la sugerencia');
  await page.screenshot({ path: out + '/compu_1.png' });
  await page.locator('#b-t1-gin').scrollIntoViewIfNeeded(); await page.locator('#b-t1-gin').screenshot({ path: out + '/compu_2_gin.png' });
  await page.locator('#resumen').scrollIntoViewIfNeeded(); await page.locator('#resumen').screenshot({ path: out + '/compu_3_resumen.png' });
  await ctx.close();
  // 3. Tema oscuro en celular
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'dark' });
  await ctx.addInitScript(mock(seed)); page = await ctx.newPage();
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  await page.locator('#b-t1-chivas').scrollIntoViewIfNeeded(); await page.waitForTimeout(300);
  await page.screenshot({ path: out + '/cel_4_oscuro.png' });
  await ctx.close();
  // 4. Sin base: guarda en el dispositivo y deja copiar el resumen
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  page = await ctx.newPage(); page.on('pageerror', e => errs.push(String(e)));
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(400);
  ok(/Copiar resumen/.test(await page.textContent('#estado')), 'sin base: avisa que queda en el dispositivo');
  await page.click('#ok-t1-chivas'); await page.reload(); await page.waitForSelector('.box'); await page.waitForTimeout(300);
  ok((await page.getAttribute('#ok-t1-chivas', 'aria-pressed')) === 'true', 'sin base: recuerda lo marcado al recargar');
  await page.click('#copiar'); await page.waitForTimeout(200);
  console.log('COPIA:', (await page.textContent('#cpMsg')).trim());
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

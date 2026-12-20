// Prueba local de la pagina de propuestas (version con la foto armada) con una base simulada.
// Uso: node probar_pagina2.js <url base> <carpeta de capturas>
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
const cargar = page => page.evaluate(async () => { const im = [...document.images].filter(i => i.getAttribute('src')); await Promise.all(im.map(i => { i.loading = 'eager'; return i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }); })); return im.filter(i => !i.naturalWidth).map(i => i.src); });
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [];
  const oir = page => { page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g/.test(m.text() + (m.location().url || ''))) errs.push(m.text() + ' [' + (m.location().url || '') + ']'); }); };
  // 1. Celular, con base simulada
  let ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(mock({}));
  let page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok(await page.locator('.box').count() === 7, '7 tarjetas');
  ok(await page.locator('.armada img').count() === 7, '7 fotos armadas');
  ok((await page.textContent('#nPend')).trim() === '7', 'faltan 7 al abrir');
  ok(/Se guarda solo/.test(await page.textContent('#estado')), 'estado conectado');
  ok(await page.locator('.chip').count() === 0, 'sin etiqueta de estado cuando hay foto');
  ok(await page.locator('.grupo').count() === 1, 'un solo grupo (sin suplentes)');
  const rotas = await cargar(page);
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  const tam = await page.evaluate(() => [...document.querySelectorAll('.armada img')].map(i => i.naturalWidth + 'x' + i.naturalHeight + '@' + Math.round(i.getBoundingClientRect().width)));
  ok(tam.every(t => /^1280x1280@/.test(t)), 'fotos armadas de 1280 x 1280: ' + tam[0]);
  const sw = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(sw <= 0, 'sin scroll horizontal en celular (' + sw + ')');
  await page.screenshot({ path: out + '/cel_1_arriba.png' });
  await page.locator('#b-t1-fernet').screenshot({ path: out + '/cel_2_tarjeta.png' });
  await page.locator('#b-t1-rubias').screenshot({ path: out + '/cel_2b_rubias.png' });
  // la foto ampliada
  await page.locator('#b-t1-fernet [data-zoom]').tap(); await page.waitForTimeout(400);
  let z = await page.evaluate(() => { const d = document.getElementById('zoom'), c = document.getElementById('zCaja'), i = document.getElementById('zImg'); return { open: d.open, src: i.getAttribute('src'), alt: i.alt, w: Math.round(i.getBoundingClientRect().width), sl: c.scrollLeft, st: c.scrollTop, maxL: c.scrollWidth - c.clientWidth, maxT: c.scrollHeight - c.clientHeight, cubre: d.getBoundingClientRect().width + 'x' + d.getBoundingClientRect().height }; });
  ok(z.open && z.src === 'fotos/t1-fernet.jpg' && z.w === 1080, 'la foto se amplía a 1080 px: ' + JSON.stringify(z));
  ok(Math.abs(z.sl - z.maxL / 2) < 2 && Math.abs(z.st - z.maxT / 2) < 2, 'abre centrada');
  await page.screenshot({ path: out + '/cel_zoom.png' });
  await page.locator('#zCerrar').tap(); await page.waitForTimeout(200);
  ok(!(await page.evaluate(() => document.getElementById('zoom').open)), 'la ✕ cierra la foto');
  await page.locator('#b-t1-vino [data-zoom]').tap(); await page.waitForTimeout(300);
  ok((await page.evaluate(() => document.getElementById('zImg').getAttribute('src'))) === 'fotos/t1-vino.jpg', 'cada tarjeta amplía su foto');
  await page.locator('#zImg').tap(); await page.waitForTimeout(200);
  ok(!(await page.evaluate(() => document.getElementById('zoom').open)), 'tocar la foto ampliada la cierra');
  ok((await page.textContent('#nPend')).trim() === '7', 'ampliar no marca nada');
  // interacciones
  await page.click('#ok-t1-fernet');
  await page.click('#q-t1-fernet-entra-0');
  await page.fill('#c-t1-tennessee', 'Bourbon'); await page.fill('#q-t1-tennessee-alto', '9,5');
  await page.fill('#g-t1-vino', 'Poné las copas más separadas'); await page.click('#q-t1-vino-precio-1');
  await page.click('#no-t1-rubias');
  await page.click('#ok-t1-vermut'); await page.click('#q-t1-vermut-foto_vaso-1'); await page.fill('#q-t1-vermut-alto', '12');
  await page.locator('#q-t1-vermut-alto').blur(); await page.waitForTimeout(1600);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t1-fernet'] && d['t1-fernet'].estado === 'ok' && d['t1-fernet'].resp.entra === 'Sí', 'fernet: va + entra Sí');
  ok(d['t1-tennessee'] && d['t1-tennessee'].otro === 'Bourbon' && d['t1-tennessee'].queda === 'Box Bourbon' && d['t1-tennessee'].resp.alto === '9,5', 'tennessee: otro nombre + alto');
  ok(d['t1-vino'] && /separadas/.test(d['t1-vino'].sug) && d['t1-vino'].resp.precio === 'Por el par' && d['t1-vino'].estado === '', 'vino: sugerencia + precio');
  ok(d['t1-rubias'] && d['t1-rubias'].estado === 'no', 'rubias: no va');
  ok(d['t1-vermut'] && d['t1-vermut'].estado === 'ok' && d['t1-vermut'].resp.foto_vaso === 'Te mando otra' && d['t1-vermut'].resp.alto === '12', 'vermut: va + te mando otra + alto');
  ok(d['t1-fireball'] === undefined && d['t1-malbec'] === undefined, 'no escribe las que no se tocaron');
  ok((await page.textContent('#h-t1-tennessee')) === 'Box Bourbon', 'titulo cambia al escribir otro nombre');
  const cnt = await page.evaluate(() => ['nOk', 'nNo', 'nSug', 'nPend'].map(i => document.getElementById(i).textContent).join('/'));
  ok(cnt === '2/1/2/2', 'contadores 2/1/2/2 -> ' + cnt);
  console.log('RESUMEN:', (await page.textContent('#rTot')).trim()); console.log(await page.evaluate(() => [...document.querySelectorAll('#rList li')].map(l => l.value + '. ' + l.textContent).join('\n')));
  await page.selectOption('#filtro', 'pend'); ok(await page.locator('.box:not(.hide)').count() === 2, 'filtro Faltan muestra 2');
  await page.selectOption('#filtro', 'sug'); ok(await page.locator('.box:not(.hide)').count() === 2, 'filtro Con sugerencia muestra 2');
  await page.selectOption('#filtro', 'all');
  await page.screenshot({ path: out + '/cel_3_marcada.png', fullPage: true });
  await page.click('#ok-t1-fernet'); await page.waitForTimeout(300);
  ok((await page.evaluate(() => window.__docs['t1-fernet'].estado)) === '', 'se puede desmarcar');
  const seed = await page.evaluate(() => window.__docs);
  await ctx.close();
  // 2. Compu, con lo guardado en la base, mas restos de las boxes que se sacaron
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(Object.assign({ 't1-gin': { estado: 'ok', otro: '', sug: '', resp: {} } }, seed)));
  await ctx.addInitScript(`try { localStorage.setItem('edb-propuestas-boxes', JSON.stringify({ 't1-chivas': { estado: 'ok', otro: '', sug: 'x', resp: {} } })); } catch (e) {}`);
  page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await page.inputValue('#c-t1-tennessee')) === 'Bourbon' && (await page.inputValue('#q-t1-tennessee-alto')) === '9,5', 'compu: trae nombre y alto guardados');
  ok((await page.getAttribute('#no-t1-rubias', 'aria-pressed')) === 'true', 'compu: trae el No va');
  ok((await page.getAttribute('#q-t1-vino-precio-1', 'aria-pressed')) === 'true', 'compu: trae la opcion marcada');
  const cnt2 = await page.evaluate(() => ['nOk', 'nNo', 'nSug', 'nPend'].map(i => document.getElementById(i).textContent).join('/'));
  ok(cnt2 === '1/1/2/3', 'compu: las boxes sacadas no cuentan (1/1/2/3) -> ' + cnt2);
  ok((await cargar(page)).length === 0, 'compu: todas las fotos cargan');
  await page.screenshot({ path: out + '/compu_1.png' });
  await page.locator('#b-t1-vermut').scrollIntoViewIfNeeded(); await page.locator('#b-t1-vermut').screenshot({ path: out + '/compu_2_vermut.png' });
  await page.locator('#b-t1-fireball [data-zoom]').click(); await page.waitForTimeout(300);
  z = await page.evaluate(() => { const d = document.getElementById('zoom'), i = document.getElementById('zImg').getBoundingClientRect(); return { open: d.open, x: Math.round(i.left), w: Math.round(i.width) }; });
  ok(z.open && z.w === 1080 && z.x === Math.round((1280 - 1080) / 2), 'compu: foto ampliada y centrada ' + JSON.stringify(z));
  await page.screenshot({ path: out + '/compu_zoom.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(200);
  ok(!(await page.evaluate(() => document.getElementById('zoom').open)), 'compu: Escape cierra la foto');
  ok((await page.evaluate(() => document.activeElement && document.activeElement.dataset.zoom)) === 'fotos/t1-fireball.jpg', 'compu: el foco vuelve a la foto');
  await page.locator('#resumen').scrollIntoViewIfNeeded(); await page.locator('#resumen').screenshot({ path: out + '/compu_3_resumen.png' });
  await ctx.close();
  // 3. Tema oscuro en celular
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'dark' });
  await ctx.addInitScript(mock(seed)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  await page.locator('#b-t1-malbec').scrollIntoViewIfNeeded(); await cargar(page); await page.waitForTimeout(300);
  await page.locator('#b-t1-malbec').screenshot({ path: out + '/cel_4_oscuro.png' });
  await ctx.close();
  // 4. Sin base: guarda en el dispositivo y deja copiar el resumen
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(400);
  ok(/Copiar resumen/.test(await page.textContent('#estado')), 'sin base: avisa que queda en el dispositivo');
  await page.click('#ok-t1-fireball'); await page.reload(); await page.waitForSelector('.box'); await page.waitForTimeout(300);
  ok((await page.getAttribute('#ok-t1-fireball', 'aria-pressed')) === 'true', 'sin base: recuerda lo marcado al recargar');
  await page.click('#copiar'); await page.waitForTimeout(200);
  console.log('COPIA:', (await page.textContent('#cpMsg')).trim());
  console.log(await page.evaluate(() => document.getElementById('txt').value || '(copiado al portapapeles)'));
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

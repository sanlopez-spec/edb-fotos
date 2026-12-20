// Prueba local de la pagina de propuestas, cuarta vuelta: dos corregidas sin marcar y ocho aprobadas.
// Tambien prueba que un segundo toque en Va no desmarque, y el boton Desmarcar.
// Uso: node probar_pagina5.js <url base> <carpeta de capturas>
const { chromium } = require('playwright');
const base = process.argv[2], out = process.argv[3];
const okd = (n, nombre, total, resp) => ({ estado: 'ok', n, nombre, otro: '', queda: nombre, resp: resp || {}, ronda: 't4', sug: '', total });
const SEMILLA = {
  't3-vino': okd(1, 'Box Vino para dos', 51500), 't3-brindis': okd(2, 'Box Brindis', 67000), 't3-rubias': okd(3, 'Box Rubias belgas', 63100),
  't3-cero': okd(5, 'Box Cero', 70500), 't3-asado': okd(7, 'Box Asado para 4', 212500),
  't2-cordoba': okd(8, 'Box Córdoba', 30500), 't2-vermut': okd(9, 'Box Vermut para dos', 42000), 't1-tennessee': okd(10, 'Box Tennessee', 78500, { entra: 'Sí' }),
  't2-alemana': { estado: '', n: 8, nombre: 'Box Alemana', otro: '', queda: 'Box Alemana', resp: {}, ronda: 't2', sug: 'la copa y la cerveza de un lado', total: 31500 },
};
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
const cnt = page => page.evaluate(() => ['nOk', 'nNo', 'nSug', 'nPend'].map(i => document.getElementById(i).textContent).join('/'));
const ORDEN = ['t4-ginger', 't4-alemana', 't3-vino', 't3-brindis', 't3-rubias', 't3-cero', 't3-asado', 't2-cordoba', 't2-vermut', 't1-tennessee'];
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [];
  const oir = page => { page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g/.test(m.text() + (m.location().url || ''))) errs.push(m.text() + ' [' + (m.location().url || '') + ']'); }); };
  let ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(mock(SEMILLA));
  let page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok(await page.locator('.box').count() === 10 && await page.locator('.armada img').count() === 10, '10 tarjetas, 10 fotos armadas');
  ok(await page.locator('.cambio').count() === 2 && await page.locator('.grupo').count() === 2 && await page.locator('.chip').count() === 0, '2 tarjetas dicen qué cambió; dos grupos');
  ok((await page.textContent('.ronda')).includes('Cuarta vuelta'), 'título de la ronda: Cuarta vuelta');
  ok((await cnt(page)) === '8/0/0/2', 'al abrir: 8 aprobadas y 2 por mirar -> ' + (await cnt(page)));
  const orden = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => b.id.replace('b-', '')).join(','));
  ok(orden === ORDEN.join(','), 'orden de las tarjetas');
  const nums = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => parseInt(b.innerText.trim(), 10)).join(','));
  ok(nums === '4,6,1,2,3,5,7,8,9,10', 'cada box conserva su número -> ' + nums);
  for (const id of ORDEN.slice(2)) ok((await page.getAttribute('#ok-' + id, 'aria-pressed')) === 'true' && !(await page.locator('#dm-' + id).evaluate(e => e.classList.contains('hide'))), id + ' aparece aprobada, con Desmarcar a la vista');
  for (const id of ORDEN.slice(0, 2)) ok((await page.getAttribute('#ok-' + id, 'aria-pressed')) === 'false' && (await page.locator('#dm-' + id).evaluate(e => e.classList.contains('hide'))), id + ' arranca sin marcar, sin Desmarcar');
  const rotas = await cargar(page);
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  ok((await page.evaluate(() => [...document.querySelectorAll('.armada img')].map(i => i.naturalWidth + 'x' + i.naturalHeight))).every(t => t === '1280x1280'), 'fotos armadas de 1280 x 1280');
  ok(await page.locator('#b-t4-alemana .lleva li').count() === 5 && await page.locator('#b-t4-alemana .lleva img').count() === 5, 'Alemana muestra sus 5 renglones, todos con foto');
  ok(/2\s*×\s*La Goulue Tableta/.test(await page.textContent('#b-t4-alemana .lleva')) && /\$44\.100/.test(await page.textContent('#b-t4-alemana .tot')), 'Alemana: 2 tabletas y $44.100');
  ok(await page.locator('#b-t4-ginger .lleva img').count() === 3, 'Ginger Balls: la Ginger Beer ya tiene miniatura');
  ok((await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)) <= 0, 'sin scroll horizontal en celular');
  await page.screenshot({ path: out + '/v4_cel_1_arriba.png' });
  for (const id of ['t4-ginger', 't4-alemana', 't3-vino']) { await page.locator('#b-' + id).scrollIntoViewIfNeeded(); await page.evaluate(async id => { const i = document.querySelector('#b-' + id + ' .armada img'); i.loading = 'eager'; try { await i.decode(); } catch (e) {} }, id); await page.waitForTimeout(250); await page.locator('#b-' + id).screenshot({ path: out + '/v4_cel_' + id + '.png' }); }
  // un segundo toque en Va no desmarca
  const antes = await page.evaluate(() => window.__writes.length);
  await page.click('#ok-t2-cordoba'); await page.waitForTimeout(300);
  ok((await page.getAttribute('#ok-t2-cordoba', 'aria-pressed')) === 'true' && (await page.evaluate(() => window.__docs['t2-cordoba'].estado)) === 'ok' && (await page.evaluate(() => window.__writes.length)) === antes, 'tocar Va en una aprobada la deja aprobada y no escribe nada');
  // Desmarcar, y volver a marcar
  await page.click('#dm-t1-tennessee'); await page.waitForTimeout(400);
  ok((await page.getAttribute('#ok-t1-tennessee', 'aria-pressed')) === 'false' && (await page.evaluate(() => window.__docs['t1-tennessee'].estado)) === '' && (await cnt(page)) === '7/0/0/3', 'Desmarcar la deja sin marcar -> ' + (await cnt(page)));
  await page.click('#ok-t1-tennessee'); await page.waitForTimeout(400);
  ok((await page.evaluate(() => window.__docs['t1-tennessee'].estado)) === 'ok' && (await page.evaluate(() => window.__docs['t1-tennessee'].resp.entra)) === 'Sí', 'y Va la vuelve a aprobar, con su respuesta');
  // pasar de Va a No va sigue andando
  await page.click('#no-t3-cero'); await page.waitForTimeout(300); ok((await page.evaluate(() => window.__docs['t3-cero'].estado)) === 'no', 'de Va a No va, cambia');
  await page.click('#ok-t3-cero'); await page.waitForTimeout(300); ok((await page.evaluate(() => window.__docs['t3-cero'].estado)) === 'ok', 'y de No va a Va, también');
  // las corregidas
  await page.click('#ok-t4-ginger'); await page.click('#q-t4-alemana-entra-0'); await page.fill('#g-t4-alemana', 'Los chocolates eran para la 7');
  await page.locator('#g-t4-alemana').blur(); await page.waitForTimeout(1700);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t4-ginger'].estado === 'ok' && d['t4-ginger'].ronda === 't4' && d['t4-ginger'].n === 4 && d['t4-ginger'].total === 39300, 'Ginger Balls: va, con su número');
  ok(d['t4-alemana'].resp.entra === 'Sí' && /para la 7/.test(d['t4-alemana'].sug) && d['t4-alemana'].n === 6 && d['t4-alemana'].total === 44100, 'Alemana: entra y sugerencia');
  ok(d['t2-alemana'].sug === 'la copa y la cerveza de un lado', 'no pisa las vueltas anteriores');
  ok((await cnt(page)) === '9/0/1/0', 'contadores 9/0/1/0 (una con sugerencia ya no cuenta como faltante) -> ' + (await cnt(page)));
  console.log('RESUMEN:', (await page.textContent('#rTot')).trim()); console.log(await page.evaluate(() => [...document.querySelectorAll('#rList li')].map(l => l.value + '. ' + l.textContent).join('\n')));
  // la foto ampliada
  await page.locator('#b-t4-alemana [data-zoom]').tap(); await page.waitForTimeout(400);
  const z = await page.evaluate(() => { const dd = document.getElementById('zoom'), i = document.getElementById('zImg'); return { open: dd.open, src: i.getAttribute('src') }; });
  ok(z.open && z.src === 'fotos/t4-alemana.jpg', 'la foto se amplía'); await page.locator('#zCerrar').tap(); await page.waitForTimeout(200);
  const seed = await page.evaluate(() => window.__docs);
  await ctx.close();
  // compu
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(seed)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await page.getAttribute('#ok-t4-ginger', 'aria-pressed')) === 'true' && (await page.inputValue('#g-t4-alemana')).includes('para la 7'), 'compu: trae lo guardado');
  ok((await cargar(page)).length === 0, 'compu: todas las fotos cargan');
  await page.locator('#b-t4-alemana').scrollIntoViewIfNeeded(); await page.evaluate(async () => { const i = document.querySelector('#b-t4-alemana .armada img'); try { await i.decode(); } catch (e) {} }); await page.waitForTimeout(250);
  await page.locator('#b-t4-alemana').screenshot({ path: out + '/v4_compu_t4-alemana.png' });
  await ctx.close();
  // oscuro
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'dark' });
  await ctx.addInitScript(mock(SEMILLA)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  await page.locator('#b-t3-vino').scrollIntoViewIfNeeded(); await cargar(page); await page.waitForTimeout(300);
  await page.locator('#b-t3-vino .lado').screenshot({ path: out + '/v4_cel_oscuro_botones.png' });
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

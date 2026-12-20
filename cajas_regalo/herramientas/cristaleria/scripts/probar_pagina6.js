// Prueba local de la pagina de propuestas, quinta vuelta: tres corregidas sin marcar (4, 6 y 7) y siete aprobadas.
// Uso: node probar_pagina6.js <url base> <carpeta de capturas>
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
const cargar = page => page.evaluate(async () => { const im = [...document.images].filter(i => i.getAttribute('src')); await Promise.all(im.map(i => { i.loading = 'eager'; return i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }); })); return im.filter(i => !i.naturalWidth).map(i => i.getAttribute('src')); });
const cnt = page => page.evaluate(() => ['nOk', 'nNo', 'nSug', 'nPend'].map(i => document.getElementById(i).textContent).join('/'));
const ORDEN = ['t4-ginger', 't5-alemana', 't5-asado', 't3-vino', 't3-brindis', 't3-rubias', 't3-cero', 't2-cordoba', 't2-vermut', 't1-tennessee'];
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [];
  const oir = page => { page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g/.test(m.text() + (m.location().url || ''))) errs.push(m.text() + ' [' + (m.location().url || '') + ']'); }); };
  let ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(mock(SEMILLA));
  let page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok(await page.locator('.box').count() === 10 && await page.locator('.armada img').count() === 10, '10 tarjetas, 10 fotos armadas');
  ok(await page.locator('.cambio').count() === 3 && await page.locator('.grupo').count() === 2, '3 tarjetas dicen qué cambió; dos grupos');
  ok((await page.textContent('.ronda')).includes('Quinta vuelta'), 'título de la ronda: Quinta vuelta');
  ok((await cnt(page)) === '7/0/0/3', 'al abrir: 7 aprobadas y 3 por mirar -> ' + (await cnt(page)));
  const orden = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => b.id.replace('b-', '')).join(','));
  ok(orden === ORDEN.join(','), 'orden de las tarjetas -> ' + orden);
  const nums = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => parseInt(b.innerText.trim(), 10)).join(','));
  ok(nums === '4,6,7,1,2,3,5,8,9,10', 'cada box conserva su número -> ' + nums);
  for (const id of ORDEN.slice(3)) ok((await page.getAttribute('#ok-' + id, 'aria-pressed')) === 'true', id + ' aparece aprobada');
  for (const id of ORDEN.slice(0, 3)) ok((await page.getAttribute('#ok-' + id, 'aria-pressed')) === 'false' && (await page.getAttribute('#no-' + id, 'aria-pressed')) === 'false', id + ' arranca sin marcar');
  const rotas = await cargar(page);
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  ok((await page.evaluate(() => [...document.querySelectorAll('.armada img')].map(i => i.naturalWidth + 'x' + i.naturalHeight))).every(t => t === '1280x1280'), 'fotos armadas de 1280 x 1280');
  const al = await page.textContent('#b-t5-alemana'), as = await page.textContent('#b-t5-asado');
  ok(await page.locator('#b-t5-alemana .lleva li').count() === 4 && !/Goulue|Tableta|chocolate con/i.test(await page.textContent('#b-t5-alemana .lleva')) && /\$31\.500/.test(await page.textContent('#b-t5-alemana .tot')), 'Alemana: 4 renglones, sin tabletas, $31.500');
  ok(await page.locator('#b-t5-asado .lleva li').count() === 5 && await page.locator('#b-t5-asado .lleva img').count() === 5 && /2\s*×\s*La Goulue Tableta/.test(await page.textContent('#b-t5-asado .lleva')) && /\$225\.100/.test(await page.textContent('#b-t5-asado .tot')), 'Asado para 4: 5 renglones con foto, 2 tabletas y $225.100');
  ok(/Se arman 3|arman 3|3 boxes|\b3\b/.test(al) && /2 boxes|arman 2|\b2\b/.test(as), 'cuántas se arman: 3 y 2');
  ok((await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)) <= 0, 'sin scroll horizontal en celular');
  for (const id of ['t5-alemana', 't5-asado']) { await page.locator('#b-' + id).scrollIntoViewIfNeeded(); await page.evaluate(async id => { const i = document.querySelector('#b-' + id + ' .armada img'); i.loading = 'eager'; try { await i.decode(); } catch (e) {} }, id); await page.waitForTimeout(250); await page.locator('#b-' + id).screenshot({ path: out + '/v5_cel_' + id + '.png' }); }
  // marcar las corregidas
  await page.click('#ok-t5-asado'); await page.click('#q-t5-asado-entra-0'); await page.click('#no-t5-alemana'); await page.fill('#g-t5-alemana', 'Prueba');
  await page.locator('#g-t5-alemana').blur(); await page.waitForTimeout(1700);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t5-asado'].estado === 'ok' && d['t5-asado'].ronda === 't5' && d['t5-asado'].n === 7 && d['t5-asado'].total === 225100 && d['t5-asado'].resp.entra === 'Sí', 'Asado para 4: va, con su número, su total y la respuesta');
  ok(d['t5-alemana'].estado === 'no' && d['t5-alemana'].n === 6 && d['t5-alemana'].total === 31500 && d['t5-alemana'].sug === 'Prueba', 'Alemana: no va, con sugerencia');
  ok(d['t3-asado'].estado === 'ok' && d['t3-asado'].total === 212500 && d['t2-alemana'].sug === 'la copa y la cerveza de un lado', 'no pisa las vueltas anteriores');
  ok((await cnt(page)) === '8/1/1/1', 'contadores 8/1/1/1 -> ' + (await cnt(page)));
  await page.locator('#b-t5-asado [data-zoom]').tap(); await page.waitForTimeout(400);
  const z = await page.evaluate(() => { const dd = document.getElementById('zoom'), i = document.getElementById('zImg'); return { open: dd.open, src: i.getAttribute('src') }; });
  ok(z.open && z.src === 'fotos/t5-asado.jpg', 'la foto se amplía'); await page.locator('#zCerrar').tap(); await page.waitForTimeout(200);
  await ctx.close();
  // compu
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(SEMILLA)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await cargar(page)).length === 0 && (await cnt(page)) === '7/0/0/3', 'compu: todas las fotos cargan y los contadores dan 7/0/0/3');
  await page.locator('#b-t5-asado').scrollIntoViewIfNeeded(); await page.evaluate(async () => { const i = document.querySelector('#b-t5-asado .armada img'); try { await i.decode(); } catch (e) {} }); await page.waitForTimeout(250);
  await page.locator('#b-t5-asado').screenshot({ path: out + '/v5_compu_t5-asado.png' });
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

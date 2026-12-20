// Prueba local de la pagina de propuestas, tercera vuelta, con una base simulada que ya trae lo que Santiago marco en las dos primeras.
// Uso: node probar_pagina4.js <url base> <carpeta de capturas>
const { chromium } = require('playwright');
const base = process.argv[2], out = process.argv[3];
const SEMILLA = {
  't1-tennessee': { estado: 'ok', n: 2, nombre: 'Box Tennessee', otro: '', queda: 'Box Tennessee', resp: { entra: 'Sí' }, ronda: 't1', sug: '', total: 78500 },
  't2-cordoba': { estado: 'ok', n: 1, nombre: 'Box Córdoba', otro: '', queda: 'Box Córdoba', resp: {}, ronda: 't2', sug: '', total: 30500 },
  't2-vermut': { estado: 'ok', n: 5, nombre: 'Box Vermut para dos', otro: '', queda: 'Box Vermut para dos', resp: {}, ronda: 't2', sug: '', total: 42000 },
  't2-vino': { estado: 'ok', n: 2, nombre: 'Box Vino para dos', otro: '', queda: 'Box Vino para dos', resp: {}, ronda: 't2', sug: 'usamos la anterior', total: 44500 },
  't2-cena': { estado: '', n: 9, nombre: 'Box Cena en familia', otro: 'asado para 4', queda: 'Box asado para 4', resp: { entra: 'Sí' }, ronda: 't2', sug: 'mejora las magenes', total: 212500 },
  't1-fernet': { estado: 'ok', n: 1, nombre: 'Box Fernet', otro: 'Cordoba', queda: 'Box Cordoba', resp: { entra: 'No' }, ronda: 't1', sug: 'CAMBIA EL BRANCA', total: 59500 },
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
const NUEVAS = ['t3-vino', 't3-brindis', 't3-rubias', 't3-ginger', 't3-cero', 't3-alemana', 't3-asado'];
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [];
  const oir = page => { page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g/.test(m.text() + (m.location().url || ''))) errs.push(m.text() + ' [' + (m.location().url || '') + ']'); }); };
  // 1. Celular
  let ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(mock(SEMILLA));
  let page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok(await page.locator('.box').count() === 10, '10 tarjetas');
  ok(await page.locator('.armada img').count() === 10, '10 fotos armadas');
  ok(await page.locator('.cambio').count() === 7, '7 tarjetas dicen qué cambió');
  ok(await page.locator('.chip').count() === 0, 'ninguna tarjeta espera una foto');
  ok(await page.locator('.grupo').count() === 2, 'dos grupos: corregidas y aprobadas');
  ok((await page.textContent('.ronda')).includes('Tercera vuelta'), 'título de la ronda: Tercera vuelta');
  ok((await cnt(page)) === '3/0/0/7', 'al abrir: 3 aprobadas y 7 por mirar -> ' + (await cnt(page)));
  ok((await page.getAttribute('#ok-t1-tennessee', 'aria-pressed')) === 'true' && (await page.getAttribute('#q-t1-tennessee-entra-0', 'aria-pressed')) === 'true', 'Tennessee trae el Va y el Sí');
  ok((await page.getAttribute('#ok-t2-cordoba', 'aria-pressed')) === 'true' && (await page.getAttribute('#ok-t2-vermut', 'aria-pressed')) === 'true', 'Córdoba y Vermut traen el Va de la segunda vuelta');
  for (const id of NUEVAS) ok((await page.getAttribute('#ok-' + id, 'aria-pressed')) === 'false' && (await page.inputValue('#c-' + id)) === '' && (await page.inputValue('#g-' + id)) === '', id + ' arranca sin marcar');
  const orden = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => b.id.replace('b-', '')).join(','));
  ok(orden === NUEVAS.join(',') + ',t2-cordoba,t2-vermut,t1-tennessee', 'orden de las tarjetas');
  ok((await page.textContent('#h-t3-asado')) === 'Box Asado para 4', 'la última corregida se llama Box Asado para 4');
  const rotas = await cargar(page);
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  const tam = await page.evaluate(() => [...document.querySelectorAll('.armada img')].map(i => i.naturalWidth + 'x' + i.naturalHeight));
  ok(tam.every(t => t === '1280x1280'), 'fotos armadas de 1280 x 1280');
  ok(await page.locator('#b-t3-rubias .lleva li').count() === 6 && await page.locator('#b-t3-rubias .lleva img').count() === 6, 'Rubias belgas muestra sus 6 productos, todos con foto');
  ok(await page.locator('#b-t3-ginger .lleva li').count() === 3 && await page.locator('#b-t3-ginger .lleva img').count() === 2, 'Ginger Balls: 3 renglones, la Ginger Beer sin miniatura');
  ok(/se arman\s*0/.test(await page.textContent('#b-t3-ginger .tot')), 'Ginger Balls dice que hoy se arman 0');
  ok(await page.locator('#b-t3-brindis .pq').count() === 1 && await page.locator('#b-t3-vino .pregs').count() === 0, 'Brindis pregunta si entra; Vino para dos no pregunta nada');
  const sw = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(sw <= 0, 'sin scroll horizontal en celular (' + sw + ')');
  await page.screenshot({ path: out + '/v3_cel_1_arriba.png' });
  for (const id of ['t3-vino', 't3-brindis', 't3-ginger', 't3-asado', 't2-cordoba']) { await page.locator('#b-' + id).scrollIntoViewIfNeeded(); await page.evaluate(async id => { const i = document.querySelector('#b-' + id + ' .armada img'); i.loading = 'eager'; try { await i.decode(); } catch (e) {} }, id); await page.waitForTimeout(250); await page.locator('#b-' + id).screenshot({ path: out + '/v3_cel_' + id + '.png' }); }
  // la foto ampliada
  await page.locator('#b-t3-asado [data-zoom]').tap(); await page.waitForTimeout(400);
  let z = await page.evaluate(() => { const d = document.getElementById('zoom'), i = document.getElementById('zImg'); return { open: d.open, src: i.getAttribute('src'), w: Math.round(i.getBoundingClientRect().width) }; });
  ok(z.open && z.src === 'fotos/t3-asado.jpg' && z.w === 1080, 'la foto se amplía: ' + JSON.stringify(z));
  await page.locator('#zCerrar').tap(); await page.waitForTimeout(200);
  ok(!(await page.evaluate(() => document.getElementById('zoom').open)), 'la ✕ cierra la foto');
  // respuestas
  await page.click('#ok-t3-vino');
  await page.click('#q-t3-brindis-entra-0'); await page.click('#ok-t3-brindis');
  await page.click('#q-t3-rubias-entra-1');
  await page.fill('#c-t3-asado', 'Asado para cuatro');
  await page.fill('#g-t3-cero', 'El Beefeater más a la derecha');
  await page.click('#no-t3-ginger');
  await page.locator('#g-t3-cero').blur(); await page.waitForTimeout(1700);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t3-vino'] && d['t3-vino'].estado === 'ok' && d['t3-vino'].queda === 'Box Vino para dos' && d['t3-vino'].ronda === 't3' && d['t3-vino'].total === 51500, 'Vino para dos: va, con el total nuevo');
  ok(d['t3-brindis'] && d['t3-brindis'].resp.entra === 'Sí' && d['t3-brindis'].estado === 'ok', 'Brindis: entra y va');
  ok(d['t3-rubias'] && d['t3-rubias'].resp.entra === 'No' && d['t3-rubias'].estado === '', 'Rubias belgas: no entra, sin marcar');
  ok(d['t3-asado'] && d['t3-asado'].otro === 'Asado para cuatro' && d['t3-asado'].queda === 'Box Asado para cuatro', 'Asado: otro nombre');
  ok(d['t3-cero'] && /derecha/.test(d['t3-cero'].sug), 'Cero: sugerencia');
  ok(d['t3-ginger'] && d['t3-ginger'].estado === 'no', 'Ginger Balls: no va');
  ok(d['t2-vino'].sug === 'usamos la anterior' && d['t2-cena'].otro === 'asado para 4' && d['t1-fernet'].otro === 'Cordoba' && d['t2-cordoba'].estado === 'ok', 'no pisa las respuestas de las vueltas anteriores');
  ok(!d['t3-alemana'], 'no escribe las que no se tocaron');
  ok((await cnt(page)) === '5/1/2/2', 'contadores 5/1/2/2 -> ' + (await cnt(page)));
  console.log('RESUMEN:', (await page.textContent('#rTot')).trim()); console.log(await page.evaluate(() => [...document.querySelectorAll('#rList li')].map(l => l.value + '. ' + l.textContent).join('\n')));
  await page.selectOption('#filtro', 'pend'); ok(await page.locator('.box:not(.hide)').count() === 2, 'filtro Faltan muestra 2');
  await page.selectOption('#filtro', 'ok'); ok(await page.locator('.box:not(.hide)').count() === 5, 'filtro Van muestra 5');
  await page.selectOption('#filtro', 'all');
  await page.screenshot({ path: out + '/v3_cel_marcada.png', fullPage: true });
  const seed = await page.evaluate(() => window.__docs);
  await ctx.close();
  // 2. Compu
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(seed)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await page.inputValue('#c-t3-asado')) === 'Asado para cuatro' && (await page.getAttribute('#q-t3-brindis-entra-0', 'aria-pressed')) === 'true', 'compu: trae lo guardado');
  ok((await page.textContent('#h-t3-asado')) === 'Box Asado para cuatro', 'compu: el título toma el nombre nuevo');
  ok((await cargar(page)).length === 0, 'compu: todas las fotos cargan');
  await page.screenshot({ path: out + '/v3_compu_1.png' });
  for (const id of ['t3-cero', 't3-rubias']) { await page.locator('#b-' + id).scrollIntoViewIfNeeded(); await page.evaluate(async id => { const i = document.querySelector('#b-' + id + ' .armada img'); try { await i.decode(); } catch (e) {} }, id); await page.waitForTimeout(250); await page.locator('#b-' + id).screenshot({ path: out + '/v3_compu_' + id + '.png' }); }
  await ctx.close();
  // 3. Tema oscuro
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'dark' });
  await ctx.addInitScript(mock(SEMILLA)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  await page.locator('#b-t3-alemana').scrollIntoViewIfNeeded(); await cargar(page); await page.waitForTimeout(300);
  await page.locator('#b-t3-alemana').screenshot({ path: out + '/v3_cel_oscuro.png' });
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

// Prueba local de la pagina de propuestas, segunda vuelta, con una base simulada que ya trae las respuestas de la primera.
// Uso: node probar_pagina3.js <url base> <carpeta de capturas>
const { chromium } = require('playwright');
const base = process.argv[2], out = process.argv[3];
const SEMILLA = {
  't1-tennessee': { estado: 'ok', n: 2, nombre: 'Box Tennessee', otro: '', queda: 'Box Tennessee', resp: { entra: 'Sí' }, ronda: 't1', sug: '', total: 78500 },
  't1-fernet': { estado: 'ok', n: 1, nombre: 'Box Fernet', otro: 'Cordoba', queda: 'Box Cordoba', resp: { entra: 'No' }, ronda: 't1', sug: 'CAMBIA EL BRANCA', total: 59500 },
  't1-vino': { estado: '', n: 3, nombre: 'Box Vino para dos', otro: '', queda: 'Box Vino para dos', resp: { entra: 'Sí', precio: 'Por copa' }, ronda: 't1', sug: 'DELANTE', total: 44500 },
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
  ok(await page.locator('.grupo').count() === 3, 'tres grupos: corregidas, nuevas y aprobada');
  ok((await cnt(page)) === '1/0/0/9', 'al abrir: Tennessee aprobada y 9 por mirar -> ' + (await cnt(page)));
  ok((await page.getAttribute('#ok-t1-tennessee', 'aria-pressed')) === 'true' && (await page.getAttribute('#q-t1-tennessee-entra-0', 'aria-pressed')) === 'true', 'Tennessee trae el Va y el Sí de la primera vuelta');
  ok((await page.getAttribute('#ok-t2-cordoba', 'aria-pressed')) === 'false' && (await page.inputValue('#c-t2-cordoba')) === '', 'las corregidas arrancan sin marcar');
  const orden = await page.evaluate(() => [...document.querySelectorAll('.box')].map(b => b.id.replace('b-', '')).join(','));
  ok(orden === 't2-cordoba,t2-vino,t2-brindis,t2-rubias,t2-vermut,t2-ginger,t2-cero,t2-alemana,t2-cena,t1-tennessee', 'orden de las tarjetas');
  const rotas = await cargar(page);
  ok(rotas.length === 0, 'todas las fotos cargan ' + JSON.stringify(rotas));
  const tam = await page.evaluate(() => [...document.querySelectorAll('.armada img')].map(i => i.naturalWidth + 'x' + i.naturalHeight));
  ok(tam.every(t => t === '1280x1280'), 'fotos armadas de 1280 x 1280');
  ok(await page.locator('#b-t2-alemana .lleva li').count() === 4 && await page.locator('#b-t2-alemana .lleva img').count() === 4, 'Alemana muestra sus 4 productos, todos con foto');
  const sw = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(sw <= 0, 'sin scroll horizontal en celular (' + sw + ')');
  await page.screenshot({ path: out + '/v2_cel_1_arriba.png' });
  for (const id of ['t2-cordoba', 't2-brindis', 't2-ginger', 't2-alemana', 't2-cena']) await page.locator('#b-' + id).screenshot({ path: out + '/v2_cel_' + id + '.png' });
  // la foto ampliada
  await page.locator('#b-t2-cena [data-zoom]').tap(); await page.waitForTimeout(400);
  let z = await page.evaluate(() => { const d = document.getElementById('zoom'), i = document.getElementById('zImg'); return { open: d.open, src: i.getAttribute('src'), w: Math.round(i.getBoundingClientRect().width) }; });
  ok(z.open && z.src === 'fotos/t2-cena.jpg' && z.w === 1080, 'la foto se amplía: ' + JSON.stringify(z));
  await page.locator('#zCerrar').tap(); await page.waitForTimeout(200);
  ok(!(await page.evaluate(() => document.getElementById('zoom').open)), 'la ✕ cierra la foto');
  // respuestas
  await page.click('#ok-t2-cordoba');
  await page.click('#q-t2-brindis-cruzat-1'); await page.click('#q-t2-brindis-caja-0');
  await page.click('#q-t2-ginger-ginger-0'); await page.click('#q-t2-ginger-chupitos-1'); await page.click('#q-t2-ginger-entra-0');
  await page.fill('#c-t2-cero', 'Sin alcohol'); await page.click('#q-t2-cero-entra-1');
  await page.fill('#g-t2-alemana', 'Te mando la foto mañana');
  await page.click('#no-t2-cena');
  await page.locator('#g-t2-alemana').blur(); await page.waitForTimeout(1700);
  const d = await page.evaluate(() => window.__docs);
  ok(d['t2-cordoba'] && d['t2-cordoba'].estado === 'ok' && d['t2-cordoba'].queda === 'Box Córdoba' && d['t2-cordoba'].ronda === 't2', 'Córdoba: va');
  ok(d['t2-brindis'] && d['t2-brindis'].resp.cruzat === 'Mejor Finca Las Peñas Rosé' && d['t2-brindis'].resp.caja === 'Va en el Maletín' && d['t2-brindis'].estado === '', 'Brindis: las dos respuestas');
  ok(d['t2-ginger'] && d['t2-ginger'].resp.ginger === 'Sí, con Ginger Ale' && d['t2-ginger'].resp.chupitos === 'Sumá 2 chupitos' && d['t2-ginger'].resp.entra === 'Sí', 'Ginger Balls: las tres respuestas');
  ok(d['t2-cero'] && d['t2-cero'].otro === 'Sin alcohol' && d['t2-cero'].queda === 'Box Sin alcohol' && d['t2-cero'].resp.entra === 'No', 'Cero: otro nombre y no entra');
  ok(d['t2-alemana'] && /mañana/.test(d['t2-alemana'].sug), 'Alemana: sugerencia');
  ok(d['t2-cena'] && d['t2-cena'].estado === 'no', 'Cena en familia: no va');
  ok(d['t1-tennessee'].estado === 'ok' && d['t1-fernet'].otro === 'Cordoba', 'no pisa las respuestas de la primera vuelta');
  ok(!d['t2-vino'] && !d['t2-rubias'] && !d['t2-vermut'], 'no escribe las que no se tocaron');
  ok((await cnt(page)) === '2/1/2/5', 'contadores 2/1/2/5 -> ' + (await cnt(page)));
  console.log('RESUMEN:', (await page.textContent('#rTot')).trim()); console.log(await page.evaluate(() => [...document.querySelectorAll('#rList li')].map(l => l.value + '. ' + l.textContent).join('\n')));
  await page.selectOption('#filtro', 'pend'); ok(await page.locator('.box:not(.hide)').count() === 5, 'filtro Faltan muestra 5');
  await page.selectOption('#filtro', 'ok'); ok(await page.locator('.box:not(.hide)').count() === 2, 'filtro Van muestra 2');
  await page.selectOption('#filtro', 'all');
  await page.screenshot({ path: out + '/v2_cel_marcada.png', fullPage: true });
  const seed = await page.evaluate(() => window.__docs);
  await ctx.close();
  // 2. Compu
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(mock(seed)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  ok((await page.inputValue('#c-t2-cero')) === 'Sin alcohol' && (await page.getAttribute('#q-t2-brindis-cruzat-1', 'aria-pressed')) === 'true', 'compu: trae lo guardado');
  ok((await page.textContent('#h-t2-cero')) === 'Box Sin alcohol', 'compu: el título toma el nombre nuevo');
  ok((await cargar(page)).length === 0, 'compu: todas las fotos cargan');
  await page.screenshot({ path: out + '/v2_compu_1.png' });
  for (const id of ['t2-brindis', 't2-alemana']) { await page.locator('#b-' + id).scrollIntoViewIfNeeded(); await page.locator('#b-' + id).screenshot({ path: out + '/v2_compu_' + id + '.png' }); }
  await ctx.close();
  // 3. Tema oscuro
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'dark' });
  await ctx.addInitScript(mock(SEMILLA)); page = await ctx.newPage(); oir(page);
  await page.goto(base + '/index.html'); await page.waitForSelector('.box'); await page.waitForTimeout(700);
  await page.locator('#b-t2-vino').scrollIntoViewIfNeeded(); await cargar(page); await page.waitForTimeout(300);
  await page.locator('#b-t2-vino').screenshot({ path: out + '/v2_cel_oscuro.png' });
  await ctx.close();
  ok(errs.length === 0, 'sin errores de script ' + JSON.stringify(errs));
  await browser.close();
})();

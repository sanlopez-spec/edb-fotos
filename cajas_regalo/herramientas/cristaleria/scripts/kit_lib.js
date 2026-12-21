// Carga de kits con el panel del navegador ESCONDIDO (21/12/2026).
//
// Con el panel del navegador de la app de Claude escondido, la página no dibuja cuadros: la lista del buscador de
// productos de /admin/kits/new no aparece y kit_paso1.js se queda esperando ("no apareció 1148-V"). Cada captura de
// pantalla (computer screenshot, aunque sea a escala 0.1) fuerza un cuadro. Por eso esta versión parte el trabajo en
// pasos cortos y entre paso y paso se saca una captura chiquita, todo dentro de browser_batch:
//
//   1. navigate /admin/kits/new, wait 5, screenshot, wait 1, screenshot
//      javascript: este archivo entero + `;window.__edb.start({n, nombre, dir, total, comps})`
//      wait 2, screenshot, wait 1, screenshot
//   2. por cada componente i: __edb.buscar(i), wait 3, screenshot, wait 1.5, screenshot, __edb.tildar(i),
//      wait 1, screenshot, wait 1, screenshot, __edb.confirmar(i)
//      después: __edb.agregar(), wait 2, screenshot, wait 1, screenshot, __edb.cantidades(), wait 1.5, screenshot,
//      wait 1.5, screenshot, __edb.verificar()   <- mirar que "ok" sea true y "valor" el precio aprobado
//   3. __edb.siguiente(), wait 2, screenshot, wait 1.5, screenshot, __edb.oculto(), wait 1, screenshot, wait 1,
//      screenshot, __edb.guardar(), wait 4, screenshot, wait 3, screenshot, wait 3, screenshot, __edb.resultado()
//
// comps: [código de Dux, ID de Tiendanube, cantidad] y, si el producto no tiene foto en la tienda, su nombre exacto.
// Si un paso falla, los siguientes no hacen nada y __edb.resultado() dice dónde se cortó. Nada se guarda si
// __edb.verificar() no dio ok. Con el panel a la vista, kit_paso1.js y kit_paso2.js andan igual que siempre.
(() => {
const E = window.__edb = {err: null, K: null, sel: [], r: null};
const setIn = (el, v) => { const d = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value'); el.focus(); d.set.call(el, v); el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); el.blur(); };
const setSel = (el, v) => { const d = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value'); d.set.call(el, v); el.dispatchEvent(new Event('change', {bubbles: true})); };
const ps = () => [...document.querySelectorAll('p')].map(p => p.innerText.trim());
const btn = t => [...document.querySelectorAll('button')].filter(b => b.innerText.trim() === t).pop();
const labDe = (id, nombre) => { const im = document.querySelector(`label[role="menuitemcheckbox"] img[alt$=" - ${id}"]`); if (im) return im.closest('label[role="menuitemcheckbox"]'); if (nombre) { const ls = [...document.querySelectorAll('label[role="menuitemcheckbox"]')]; if (ps().includes('1 producto encontrado') && ls.length === 1 && !ls[0].querySelector('img') && ((ls[0].querySelector('a p') || {}).innerText || '').trim() === nombre) return ls[0]; } return null; };
const fail = m => (E.err = m);
E.start = K => { E.K = K; if (location.pathname !== '/admin/kits/new') return fail('no kits/new ' + location.pathname); const nom = document.querySelector('input[name="name"]'); if (!nom) return fail('sin formulario'); if (document.querySelectorAll('input[aria-label^="Cantidad "]').length) return fail('ya tiene productos'); setIn(nom, K.nombre); setSel(document.querySelector('#kit-visible-price'), 'promotional'); setIn(document.querySelector('input[aria-label="Descuento del kit (%)"]'), '0'); const b = btn('Agregar productos'); if (!b) return fail('sin Agregar productos'); b.click(); return 'ok start'; };
E.buscar = i => { if (E.err) return E.err; const s = document.querySelector('input[type="search"][name="product"]'); if (!s) return fail('sin buscador'); setIn(s, ''); setIn(s, E.K.comps[i][0]); return 'buscando ' + E.K.comps[i][0]; };
E.tildar = i => { if (E.err) return E.err; const [sku, id, cant, nombre] = E.K.comps[i]; const lab = labDe(id, nombre); if (!lab) return 'todavía no ' + sku; const cb = lab.querySelector('input[type="checkbox"]'); if (lab.getAttribute('aria-checked') !== 'true' && !cb.checked) cb.click(); return 'click ' + sku; };
E.confirmar = i => { if (E.err) return E.err; const [sku, id, cant, nombre] = E.K.comps[i]; const lab = labDe(id, nombre); if (!lab || lab.getAttribute('aria-checked') !== 'true') return fail('no quedó tildado ' + sku + ' ' + (lab ? lab.getAttribute('aria-checked') : 'sin fila')); E.sel[i] = {sku, id, cant, nombre: ((lab.querySelector('a p') || {}).innerText || '').trim(), info: lab.innerText.replace(/\s+/g, ' ').trim().slice(0, 80)}; return 'ok ' + sku; };
E.agregar = () => { if (E.err) return E.err; const selec = ps().find(t => /productos seleccionados/.test(t)); if (selec !== E.K.comps.length + '/10 productos seleccionados') return fail('seleccionados: ' + selec); const b = btn('Agregar'); if (!b) return fail('sin Agregar'); b.click(); return 'ok agregar'; };
E.cantidades = () => { if (E.err) return E.err; const n = document.querySelectorAll('input[aria-label^="Cantidad "]').length; if (n !== E.K.comps.length) return fail('filas ' + n); for (const c of E.sel) { const inp = [...document.querySelectorAll('input[aria-label^="Cantidad "]')].find(x => x.getAttribute('aria-label') === 'Cantidad ' + c.nombre); if (!inp) return fail('sin fila ' + c.nombre); if (String(c.cant) !== inp.value) setIn(inp, String(c.cant)); } return 'ok cantidades'; };
E.verificar = () => { if (E.err) return E.err; const filas = [...document.querySelectorAll('input[aria-label^="Cantidad "]')].map(i => [i.getAttribute('aria-label').replace('Cantidad ', ''), i.value]); const tablas = [...document.querySelectorAll('table')]; const comp = [...tablas[tablas.length - 1].querySelectorAll('tbody tr')].map(tr => [...tr.querySelectorAll('td')].map(td => td.innerText.replace(/\s+/g, ' ').trim())); const valor = comp.length === 1 ? Math.round(parseFloat(comp[0][2].replace(/[^0-9.]/g, ''))) : null; const cantOK = E.sel.every(c => filas.some(f => f[0] === c.nombre && f[1] === String(c.cant))); const r = {nombre: document.querySelector('input[name="name"]').value, sobre: document.querySelector('#kit-visible-price').value, descuento: document.querySelector('input[aria-label="Descuento del kit (%)"]').value, filas, disponible: comp[0] && comp[0][1], valor, esperado: E.K.total}; r.ok = r.nombre === E.K.nombre && r.sobre === 'promotional' && r.descuento === '0' && filas.length === E.K.comps.length && cantOK && valor === E.K.total && comp.length === 1; E.r = r; return r; };
E.siguiente = () => { if (E.err) return E.err; if (!E.r || !E.r.ok) return fail('sin control ok'); const b = btn('Siguiente'); if (!b) return fail('sin Siguiente'); b.scrollIntoView({block: 'center'}); b.click(); return 'ok siguiente'; };
E.oculto = () => { if (E.err) return E.err; const rad = document.querySelector('#radio-visibility-hidden'); if (!rad) return fail('no llegó al paso 2'); rad.click(); setIn(document.querySelector('input[name="seoUrl"]'), E.K.dir); return 'ok oculto'; };
E.guardar = () => { if (E.err) return E.err; const n2 = document.querySelector('input[name="name"]').value; const seo = document.querySelector('input[name="seoUrl"]').value; if (!document.querySelector('#radio-visibility-hidden').checked || document.querySelector('#radio-visibility-visible').checked) return fail('no quedó Oculto'); if (seo !== E.K.dir || n2 !== E.K.nombre) return fail('nombre o dirección: ' + n2 + ' / ' + seo); const b = btn('Guardar kit'); if (!b || b.disabled) return fail('sin Guardar kit'); b.click(); E.guardado = Date.now(); return 'ok guardar'; };
E.resultado = () => ({err: E.err, url: location.pathname, id: (location.pathname.match(/kits\/(\d+)/) || [])[1], avisos: [...document.querySelectorAll('[role="alert"], [role="status"]')].map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 4), r: E.r, sel: E.sel.map(c => c && (c.sku + ' x' + c.cant + ' ' + c.info))});
return 'lib';
})()

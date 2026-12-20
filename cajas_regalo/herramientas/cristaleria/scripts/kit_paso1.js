// Carga de un kit en el administrador de Tiendanube, paso 1 de 2: nombre, productos, cantidades y control.
//
// Cómo se usa (navegador de la app de Claude, con la sesión del administrador de Santiago):
//   1. Abrir https://estaciondebebidas.mitiendanube.com/admin/kits/new y esperar 4 segundos.
//   2. Cambiar la línea K por los datos de la box (están en cajas_regalo/carga/cristaleria/carga_cristaleria.json)
//      y ejecutar este archivo entero en la página (javascript_tool).
//   3. Mirar lo que devuelve: "ok" tiene que ser true y "valor" igual al precio aprobado.
//   4. Recién ahí, ejecutar kit_paso2.js en la misma página, sin recargarla.
//
// No guarda nada: solo deja el formulario listo y anota el resultado en window.__edbPaso1.
// Si la compu se corta en el medio, se puede volver a ejecutar: si el buscador quedó abierto, sigue desde ahí.
//
// Cada componente va como [código de Dux, ID de Tiendanube, cantidad] y, si el producto no tiene foto en la
// tienda, un cuarto dato con su nombre exacto (sin foto no se lo puede reconocer por el ID).
// Tarda unos 6 segundos por producto. La llamada se corta a los 79 segundos: una box de 6 productos entra justo.
(async () => {
  const K={n:9,nombre:"Box Vermut para dos",dir:'box-vermut-para-dos',total:42000,comps:[['3222-L','197073515',1],['4591-O','388491451',2,'Vaso de Vermouth La Fuerza'],['4324-O','361305649',1]]};
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  // Los campos son de React: hay que usar el setter nativo y avisar con los eventos input y change.
  const setIn = (el, v) => { const d = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value'); el.focus(); d.set.call(el, v); el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); el.blur(); };
  const setSel = (el, v) => { const d = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value'); d.set.call(el, v); el.dispatchEvent(new Event('change', {bubbles: true})); };
  const espera = async (f, ms = 15000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { const r = f(); if (r) return r; await sleep(300); } return null; };
  const ps = () => [...document.querySelectorAll('p')].map(p => p.innerText.trim());
  window.__edbPaso1 = null;
  if (location.pathname !== '/admin/kits/new') return {err: 'no estoy en kits/new', url: location.href};
  let s = document.querySelector('input[type="search"][name="product"]');
  if (!s) {
    const nom = await espera(() => document.querySelector('input[name="name"]'));
    if (!nom) return {err: 'sin formulario'};
    if (document.querySelectorAll('input[aria-label^="Cantidad "]').length) return {err: 'el formulario ya tiene productos'};
    setIn(nom, K.nombre);
    setSel(document.querySelector('#kit-visible-price'), 'promotional');   // descuento sobre el precio promocional
    setIn(document.querySelector('input[aria-label="Descuento del kit (%)"]'), '0');
    [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Agregar productos').click();
    s = await espera(() => document.querySelector('input[type="search"][name="product"]'));
    if (!s) return {err: 'no abrió el buscador'};
    await sleep(1500);
  }
  // En el buscador, la foto de cada resultado tiene alt "<nombre> - <ID de Tiendanube>": así se tilda el producto exacto.
  const labDe = (id, nombre) => {
    const im = document.querySelector(`label[role="menuitemcheckbox"] img[alt$=" - ${id}"]`);
    if (im) return im.closest('label[role="menuitemcheckbox"]');
    if (nombre) { const ls = [...document.querySelectorAll('label[role="menuitemcheckbox"]')]; if (ps().includes('1 producto encontrado') && ls.length === 1 && !ls[0].querySelector('img') && ((ls[0].querySelector('a p') || {}).innerText || '').trim() === nombre) return ls[0]; }
    return null;
  };
  const sel = [];
  for (const [sku, id, cant, nombre] of K.comps) {
    setIn(s, ''); await sleep(400); setIn(s, sku);
    const l0 = await espera(() => ps().some(t => /encontrado/.test(t)) && labDe(id, nombre), 15000);
    if (!l0) return {err: 'no apareció ' + sku, cuenta: ps().filter(t => /producto/.test(t)).slice(0, 3), sel};
    await sleep(3000);   // la lista se vuelve a dibujar: si se tilda antes, el tilde se pierde
    let lab = labDe(id, nombre); if (!lab) return {err: 'desapareció ' + sku, sel};
    const cb = lab.querySelector('input[type="checkbox"]');
    if (!cb.checked) cb.click();
    await sleep(900);
    lab = labDe(id, nombre);
    if (!lab || lab.getAttribute('aria-checked') !== 'true') return {err: 'no quedó tildado ' + sku, sel};
    sel.push({sku, id, cant, nombre: ((lab.querySelector('a p') || {}).innerText || '').trim(), info: lab.innerText.replace(/\s+/g, ' ').trim().slice(0, 90)});
  }
  const selec = ps().find(t => /productos seleccionados/.test(t));
  if (selec !== K.comps.length + '/10 productos seleccionados') return {err: 'seleccionados: ' + selec, sel};
  [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Agregar').click();
  const okFilas = await espera(() => document.querySelectorAll('input[aria-label^="Cantidad "]').length === K.comps.length, 10000);
  if (!okFilas) return {err: 'filas distintas', filas: [...document.querySelectorAll('input[aria-label^="Cantidad "]')].map(i => i.getAttribute('aria-label')), sel};
  for (const c of sel) {
    const inp = [...document.querySelectorAll('input[aria-label^="Cantidad "]')].find(i => i.getAttribute('aria-label') === 'Cantidad ' + c.nombre);
    if (!inp) return {err: 'sin fila para ' + c.nombre, sel};
    if (String(c.cant) !== inp.value) { setIn(inp, String(c.cant)); await sleep(700); }
  }
  await sleep(2500);
  // Control contra lo aprobado: nombre, descuento, cantidades y "Valor del kit" de la tabla de composición.
  const filas = [...document.querySelectorAll('input[aria-label^="Cantidad "]')].map(i => [i.getAttribute('aria-label').replace('Cantidad ', ''), i.value]);
  const tablas = [...document.querySelectorAll('table')];
  const comp = [...tablas[tablas.length - 1].querySelectorAll('tbody tr')].map(tr => [...tr.querySelectorAll('td')].map(td => td.innerText.replace(/\s+/g, ' ').trim()));
  const valor = comp.length === 1 ? Math.round(parseFloat(comp[0][2].replace(/[^0-9.]/g, ''))) : null;
  const cantOK = sel.every(c => filas.some(f => f[0] === c.nombre && f[1] === String(c.cant)));
  const r = {nombre: document.querySelector('input[name="name"]').value, sobre: document.querySelector('#kit-visible-price').value, descuento: document.querySelector('input[aria-label="Descuento del kit (%)"]').value, filas, disponible: comp[0] && comp[0][1], valor, esperado: K.total, sel: sel.map(c => c.sku + ' ' + c.info)};
  r.ok = r.nombre === K.nombre && r.sobre === 'promotional' && r.descuento === '0' && filas.length === K.comps.length && cantOK && valor === K.total && comp.length === 1;
  window.__edbPaso1 = {nombre: K.nombre, dir: K.dir, total: K.total, ok: r.ok};
  return r;
})()

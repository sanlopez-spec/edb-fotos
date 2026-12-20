// Carga de un kit en el administrador de Tiendanube, paso 2 de 2: visibilidad "Oculto", dirección corta y guardar.
//
// Se ejecuta en la misma página, después de kit_paso1.js y sin recargar. Solo guarda si el paso 1 dio "ok".
// Devuelve el ID del kit nuevo (el de /admin/kits/<ID>). Después van, con el conector de Tiendanube:
//   update_product(product_id=<ID>, description={es: ...}, images=[{src, position: 1, alt: {es_AR: ...}}])
//   assign_categories(product_ids=[<ID>], category_ids=[<tipo de box>])   // suma solo EDB Box y Regalos
// El conector no muestra los kits ocultos (ni con list_products ni con search_products): la foto, la descripción
// y las categorías se controlan abriendo /admin/kits/<ID>.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const setIn = (el, v) => { const d = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value'); el.focus(); d.set.call(el, v); el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); el.blur(); };
  const espera = async (f, ms = 15000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { const r = f(); if (r) return r; await sleep(300); } return null; };
  const avisos = () => [...document.querySelectorAll('[role="alert"], [role="status"]')].map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 4);
  const P = window.__edbPaso1;
  if (!P || !P.ok) return {err: 'paso 1 sin OK', P};
  if (location.pathname !== '/admin/kits/new') return {err: 'no estoy en kits/new', url: location.href};
  const sig = [...document.querySelectorAll('button')].filter(x => x.innerText.trim() === 'Siguiente').pop();
  sig.scrollIntoView({block: 'center'}); sig.click();
  const rad = await espera(() => document.querySelector('#radio-visibility-hidden'), 12000);
  if (!rad) return {err: 'no llegó al paso 2', avisos: avisos()};
  await sleep(900);
  rad.scrollIntoView({block: 'center'}); rad.click(); await sleep(500);          // por defecto viene en "Visible"
  setIn(document.querySelector('input[name="seoUrl"]'), P.dir); await sleep(1000);  // tiene que empezar con box-
  const nombre2 = document.querySelector('input[name="name"]').value;
  if (!document.querySelector('#radio-visibility-hidden').checked || document.querySelector('#radio-visibility-visible').checked) return {err: 'no quedó Oculto'};
  if (document.querySelector('input[name="seoUrl"]').value !== P.dir || nombre2 !== P.nombre) return {err: 'nombre o dirección distintos', nombre2};
  const b = [...document.querySelectorAll('button')].filter(x => x.innerText.trim() === 'Guardar kit').pop();
  if (!b || b.disabled) return {err: 'sin Guardar kit'};
  b.scrollIntoView({block: 'center'}); b.click();
  window.__edbPaso1 = null;
  let al = []; const t0 = Date.now();
  while (Date.now() - t0 < 30000) { await sleep(700); const a = avisos(); if (a.length) al = a; if (/\/admin\/kits\/\d+/.test(location.pathname)) break; }
  await sleep(1200);
  return {nombre: P.nombre, url: location.pathname, id: (location.pathname.match(/kits\/(\d+)/) || [])[1], avisos: al};
})()

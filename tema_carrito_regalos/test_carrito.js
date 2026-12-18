// Prueba del armado de regalos sobre una copia local de la página del carrito de Ipanema.
const { JSDOM, VirtualConsole } = require('/tmp/node_modules/jsdom');
const fs = require('fs');
const BLOQUE = fs.readFileSync('/home/claude/tema/bloque_carrito.html', 'utf8');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function linea({ id, pid, nombre, q, precio, kit }) {
  return `<div class="js-cart-item js-cart-item-shippable cart-item cart-page-item" data-item-id="${id}" data-gift="false" data-confirm-remove="¿Seguro?" data-store="cart-item-${pid}">
  <div class="cart-item-image-container"><a href="#"><img class="lazyload img-fluid cart-item-image" alt="${nombre}" data-srcset="https://cdn.test/${pid}-50.webp 50w, https://cdn.test/${pid}-100.webp 100w, https://cdn.test/${pid}-240.webp 240w"></a></div>
  <div class="cart-item-info-container"><div class="cart-item-product-info"><div class="cart-item-name-container">
    <a href="#" class="cart-item-name">${nombre}</a><span class="cart-item-variant"></span>
    ${kit ? '<button type="button" class="js-modal-open-private btn btn-link cart-item-kit-link">Ver contenido del kit</button>' : ''}
  </div><div class="cart-item-delete d-md-none"><button type="button" class="js-cart-item-remove btn btn-link">Eliminar</button></div></div>
  <div class="cart-item-totals-container"><div class="cart-item-quantity"><div class="js-quantity form-quantity small">
    <span class="js-cart-quantity-minus js-cart-quantity-btn btn">-</span><input type="number" class="js-cart-quantity-input" name="quantity[${id}]" value="${q}" data-item-id="${id}"><span class="js-cart-quantity-plus js-cart-quantity-btn btn">+</span>
  </div></div><div class="cart-item-subtotal"><div class="js-cart-item-subtotal" data-line-item-id="${id}" data-precio="${precio}">$${(precio * q).toLocaleString('es-AR')}</div></div></div>
  <div class="cart-item-delete d-none d-md-block"><button type="button" class="js-cart-item-remove btn btn-link">Eliminar</button></div>
  </div></div>`;
}

// Lo que hace el tema con los botones del carrito: cambia la cantidad o saca la línea un rato después (como el AJAX).
const TEMA = `<script>
document.addEventListener('click', function (e) {
  var it = e.target.closest('.js-cart-item'); if (!it) return;
  var inp = it.querySelector('.js-cart-quantity-input'), v = parseInt(inp.value, 10);
  var sub = it.querySelector('.js-cart-item-subtotal'), p = +sub.getAttribute('data-precio');
  if (e.target.closest('.js-cart-item-remove')) { setTimeout(function () { it.remove(); }, 250); }
  else if (e.target.closest('.js-cart-quantity-minus')) { setTimeout(function () { if (v > 1) { inp.value = v - 1; sub.textContent = '$' + p * (v - 1); } }, 250); }
  else if (e.target.closest('.js-cart-quantity-plus')) { setTimeout(function () { inp.value = v + 1; sub.textContent = '$' + p * (v + 1); }, 250); }
});
</script>`;

function pagina(lineas) {
  return `<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>
<section class="section-main-cart"><div id="shoppingCartPage" data-store="cart-page"><div class="container">
<form action="https://www.estaciondebebidas.com/comprar/" method="post" class="cart-form" data-store="cart-form">
<div class="cart-page-content"><div class="cart-page-products"><div class="js-ajax-cart-list cart-page-items-list">${lineas.map(linea).join('')}</div></div>
<div class="cart-page-fulfillment"></div><div class="cart-page-summary"><input id="go-to-checkout" type="submit" name="go_to_checkout" value="Iniciar compra"></div></div>
</form></div></div></section>
<section class="section-custom-container">${BLOQUE}</section>${TEMA}</body></html>`;
}

const PAG_CAJA = (precio, ok) => `<html><head><meta property="og:image" content="https://cdn.test/caja-${precio}.jpg"></head><body>
<span class="js-price-display product-price-display" id="price_display" data-product-price="${precio}00">$${precio.toLocaleString('es-AR')}</span>
<input type="submit" class="js-addtocart js-prod-submit-form btn btn-primary ${ok ? 'cart' : 'nostock'}" ${ok ? '' : 'disabled'} value="Agregar al carrito"></body></html>`;

function abrir(lineas, guardado, url, x2) {
  const errores = [], recargas = [], posts = [];
  const vc = new VirtualConsole();
  vc.on('jsdomError', (e) => { if (/navigation/i.test(e.message)) recargas.push(1); else errores.push(e.message); });
  vc.on('error', (e) => errores.push(String(e)));
  const dom = new JSDOM(pagina(lineas), {
    url: url || 'https://www.estaciondebebidas.com/comprar/', runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc,
    beforeParse(w) {
      Object.keys(guardado || {}).forEach((k) => w.sessionStorage.setItem(k, guardado[k]));
      w.__x2 = !!x2;
      w.fetch = (u, o) => {
        if (o && o.method === 'POST') { posts.push(o.body); return Promise.resolve({ ok: true, text: () => Promise.resolve('') }); }
        if (/x2-botellas/.test(u)) return Promise.resolve(w.__x2 ? { ok: true, text: () => Promise.resolve(PAG_CAJA(2500, true)) } : { ok: false, status: 404, text: () => Promise.resolve('') });
        if (/box-vinos/.test(u)) return Promise.resolve({ ok: true, text: () => Promise.resolve(PAG_CAJA(3000, true)) });
        if (/box-individual/.test(u)) return Promise.resolve({ ok: true, text: () => Promise.resolve(PAG_CAJA(2000, true)) });
        return Promise.resolve({ ok: false, status: 404, text: () => Promise.resolve('') });
      };
    }
  });
  const w = dom.window, d = w.document;
  const guardar = () => { const o = {}; for (let i = 0; i < w.sessionStorage.length; i++) { const k = w.sessionStorage.key(i); o[k] = w.sessionStorage.getItem(k); } return o; };
  return { w, d, errores, recargas, posts, guardar };
}

const txt = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : '');
function ver(p, titulo) {
  const d = p.d;
  console.log('== ' + titulo);
  const raiz = d.getElementById('edbr');
  console.log('  montado dentro del formulario:', !!raiz.closest('form'), '| oculto:', raiz.hidden);
  [...d.querySelectorAll('#edbr .edbr-card')].forEach((c, i) => {
    const its = [...c.querySelectorAll('.edbr-pi')].map((pi) => {
      const cb = pi.querySelector('input');
      const nombre = pi.querySelector('.edbr-t').childNodes[0].textContent.trim().slice(0, 22);
      return cb ? nombre + (cb.checked ? ' [x]' : ' [ ]') : `${nombre} [${pi.querySelector('.edbr-step b').textContent}]`;
    });
    const ops = [...c.querySelectorAll('.edbr-opt')].map((o) => (o.getAttribute('aria-pressed') === 'true' ? '*' : '') + txt(o) + (o.disabled ? ' (off)' : ''));
    console.log(`  R${i + 1}: ${its.join(', ') || txt(c.querySelector('.edbr-vacio'))} | ${ops.join(' / ')}`);
  });
  const extra = [d.querySelector('#edbr .edbr-more') ? '[+ Armar otro regalo]' : '', ...[...d.querySelectorAll('#edbr .edbr-left, #edbr .edbr-aviso, #edbr .edbr-cargando')].map(txt)].filter(Boolean);
  if (extra.length) console.log('  ' + extra.join(' | '));
  console.log('  carrito:', [...d.querySelectorAll('#shoppingCartPage .js-cart-item')].map((e) => txt(e.querySelector('.cart-item-name')) + ' x' + e.querySelector('.js-cart-quantity-input').value).join(' | '));
  const campos = [...d.querySelectorAll('form[data-store="cart-form"] input[name^="custom["]')].map((i) => i.name + ' = ' + i.value);
  console.log('  campos del pedido:', campos.length ? campos.join(' || ') : '(ninguno)');
}
const click = (p, sel) => { const el = p.d.querySelector(sel); if (!el) throw new Error('no está ' + sel); el.dispatchEvent(new p.w.MouseEvent('click', { bubbles: true })); };
const tildar = (p, g, l, on) => { const el = p.d.querySelector(`#edbr input[data-a="pick"][data-g="${g}"][data-l="${l}"]`); if (!el) throw new Error('no está pick ' + g + ' ' + l); el.checked = on; el.dispatchEvent(new p.w.Event('change', { bubbles: true })); };

(async () => {
  const L = [
    { id: '901', pid: '197031623', nombre: 'Luca Malbec', q: 1, precio: 40000 },
    { id: '902', pid: '37148325', nombre: 'Angelica Zapata Chardonnay', q: 1, precio: 36500 },
    { id: '903', pid: '34993557', nombre: 'Johnnie Walker Black Label 750ml', q: 1, precio: 71000 },
  ];
  let p = abrir(L);
  await sleep(300);
  ver(p, '1. Carrito con 3 botellas, sin regalo');
  click(p, '#edbr [data-a="sw"]'); await sleep(300);
  ver(p, '2. "¿Es para regalo?" activado (la caja con manijas no está a la venta)');
  click(p, '#edbr [data-a="wrap"][data-g="0"][data-v="caja"]'); await sleep(400);
  console.log('  POST al carrito:', p.posts, '| recargó:', p.recargas.length);
  const g1 = p.guardar(); const err1 = p.errores;
  // La tienda suma la caja y la página se recarga.
  p = abrir(L.concat([{ id: '904', pid: '361305650', nombre: 'Caja de carton EDB BOX Vinos', q: 1, precio: 3000 }]), g1);
  await sleep(400);
  ver(p, '3. Después de recargar, con la caja de 3 divisiones en el carrito');
  tildar(p, 0, '903', false); await sleep(200);
  click(p, '#edbr [data-a="add"]'); await sleep(200);
  tildar(p, 1, '903', true); await sleep(200);
  ver(p, '4. El JW pasa a un segundo regalo, en bolsa');
  click(p, '#edbr [data-a="wrap"][data-g="1"][data-v="caja"]'); await sleep(400);
  console.log('  POST al carrito:', p.posts, '| recargó:', p.recargas.length);
  const g2 = p.guardar();
  p = abrir(L.concat([{ id: '904', pid: '361305650', nombre: 'Caja de carton EDB BOX Vinos', q: 1, precio: 3000 }, { id: '905', pid: '361305647', nombre: 'Caja de Carton EDB Box INDIVIDUAL', q: 1, precio: 2000 }]), g2);
  await sleep(400);
  ver(p, '5. Después de recargar: el segundo regalo va en la caja individual');
  click(p, '#edbr [data-a="wrap"][data-g="0"][data-v="bolsa"]'); await sleep(1200);
  ver(p, '6. El primer regalo pasa a bolsa: se saca la caja para 3 botellas');
  click(p, '#shoppingCartPage .js-cart-item[data-item-id="905"] .js-cart-item-remove'); await sleep(900);
  ver(p, '7. El cliente saca la caja del carrito a mano: ese regalo pasa a bolsa');
  click(p, '#edbr [data-a="sw"]'); await sleep(500);
  ver(p, '8. Desactiva el regalo');
  const err2 = p.errores;

  const E = [
    { id: '911', pid: '37148403', nombre: 'Rutini Extra Brut 750ml', q: 2, precio: 34000 },
    { id: '912', pid: '83685898', nombre: 'Alyda Van Salentein Brut Nature 750ml', q: 1, precio: 26000 },
    { id: '913', pid: '999', nombre: 'Box Malbec de todos los días', q: 1, precio: 25000, kit: true },
  ];
  p = abrir(E, {}, 'https://www.estaciondebebidas.com/comprar/?regalo=1');
  await sleep(500);
  ver(p, '9. Llega desde el carrito lateral (?regalo=1), con 3 espumantes y una EDB Box');
  click(p, '#edbr [data-a="wrap"][data-g="0"][data-v="caja"]'); await sleep(400);
  console.log('  POST al carrito:', p.posts, '| recargó:', p.recargas.length);
  click(p, '#edbr [data-a="u"][data-g="0"][data-l="911"][data-d="-1"]'); await sleep(300);
  ver(p, '10. Saca un Extra Brut del regalo');
  const errs = err1.concat(err2, p.errores);
  const casos = [
    ['1 vino', [{ nombre: 'Luca Malbec', q: 1 }], true],
    ['2 vinos', [{ nombre: 'Luca Malbec', q: 2 }], true],
    ['2 vinos, sin la caja x2 a la venta', [{ nombre: 'Luca Malbec', q: 2 }], false],
    ['3 vinos', [{ nombre: 'Luca Malbec', q: 3 }], true],
    ['4 vinos', [{ nombre: 'Luca Malbec', q: 4 }], true],
    ['5 vinos', [{ nombre: 'Luca Malbec', q: 5 }], true],
    ['3 espumantes', [{ nombre: 'Rutini Extra Brut 750ml', q: 2 }, { nombre: 'Alyda Van Salentein Brut Nature 750ml', q: 1 }], true],
    ['whisky y 2 vasos', [{ nombre: 'Johnnie Walker Black Label 750ml', q: 1 }, { nombre: 'Vaso Whisky Mareado', q: 2 }], true],
    ['vino y 2 chocolates', [{ nombre: 'Luca Malbec', q: 1 }, { nombre: 'La Goulue Barra de Chocolate Cab. Sauv.', q: 2 }], true],
    ['6 latas', [{ nombre: 'Trooper Lager Iron Maiden Lata 500ml', q: 6 }], true],
    ['Maletín vacío y 1 vino', [{ nombre: 'Caja de Carton EDB Box Maletin', q: 1, pid: '361305653' }, { nombre: 'Luca Malbec', q: 1 }], true],
  ];
  console.log('== Cajas sugeridas');
  for (const [titulo, prods, x2] of casos) {
    const q = abrir(prods.map((x, i) => ({ id: String(950 + i), pid: x.pid || String(5000 + i), nombre: x.nombre, q: x.q, precio: 1000 })), {}, 'https://www.estaciondebebidas.com/comprar/?regalo=1', x2);
    await sleep(350);
    const op = q.d.querySelector('#edbr .edbr-opt[data-v="caja"]');
    const en = [...q.d.querySelectorAll('#edbr .edbr-pi .edbr-t')].map((e) => e.childNodes[0].textContent.trim().slice(0, 14));
    console.log(`  ${titulo}: ${txt(op)}${op && op.disabled ? ' (off)' : ''} | en el regalo: ${en.join(', ')}`);
    errs.push(...q.errores);
  }
  console.log('errores:', errs.length, errs.slice(0, 4));
})();

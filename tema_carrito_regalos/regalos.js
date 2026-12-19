(function () {
  'use strict';
  /* EDB: armado de regalos en la página del carrito.
     El cliente arma uno o varios regalos con lo que tiene en el carrito y elige caja EDB (con costo, se suma como producto)
     o bolsa de regalo (sin costo). Lo que eligió viaja al pedido como campos personalizados "Regalo N". */
  /* Cajas que ofrece el carrito (Santiago, 18/12): individual (4003-O), x2 botellas (4324-O) y Vinos para 3 botellas (2200-O). */
  var CLAVE = 'edbRegalos2';
  var CAJAS = {
    individual: { id: '361305647', url: '/productos/caja-de-carton-edb-box-individual/', nombre: 'Caja EDB para 1 botella', cap: 1, precio: 2000 },
    x2: { id: '361305649', url: '/productos/caja-de-carton-edb-box-x2-botellas/', nombre: 'Caja EDB para 2 botellas', cap: 2, precio: 2500 },
    vinos: { id: '361305650', url: '/productos/caja-de-carton-edb-box-vinos/', nombre: 'Caja EDB para 3 botellas', cap: 3, precio: 3000, sinEspumantes: true }
  };
  var ORDEN = ['individual', 'x2', 'vinos'];
  var CAJA_DE_ID = {};
  ORDEN.forEach(function (k) { CAJA_DE_ID[CAJAS[k].id] = k; });
  /* Otras cajas vacías que vende la tienda (Maletín, Gin/Cervezas): no se envuelven. */
  var OTRAS_CAJAS = { '361305653': 1, '361305652': 1 };
  var VASO = /\b(vasos?|copas?)\b/i;
  var EXTRA = /\b(destapador(es)?|sacacorchos|chips|pretzel|goulue|chocolates?|tabletas?|barras?|aceites?|aceto|pochoclo|bombones|alfajor(es)?|salsas?|hieleras?|cigarros?|tabaco|filtros|papel|libros?)\b/i;
  var ESPUMANTE = /\b(brut|nature|espumantes?|champagne|champaña|prosecco|cava|extra dry|demi sec|sparkling|frizzante)\b/i;
  var BOLSA_SVG = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2L5 8z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/><path d="M9.5 13.5c1.5-2 3.5-2 5 0M12 12v4"/></svg>';
  var CAJA_SVG = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M3 8h18v4H3zM5 12h14v8H5z"/><path d="M12 8v12M12 8c-1.5-3-5-3-4.5-.5S12 8 12 8zm0 0c1.5-3 5-3 4.5-.5S12 8 12 8z"/></svg>';

  var raiz = document.getElementById('edbr');
  if (!raiz) return;
  raiz.innerHTML = '<div class="edbr-ui"></div><div class="edbr-campos" hidden></div>';
  var ui = raiz.querySelector('.edbr-ui');
  var pagina = document.getElementById('shoppingCartPage');
  if (!pagina) { raiz.hidden = true; return; }

  var S = leerEstado();
  var items = [];
  var disp = null;
  var sincronizando = false;
  var observador = null;

  function leerEstado() {
    var s = null;
    try { s = JSON.parse(sessionStorage.getItem(CLAVE) || 'null'); } catch (e) { s = null; }
    if (!s || typeof s !== 'object') s = {};
    return { on: !!s.on, gifts: Array.isArray(s.gifts) ? s.gifts : [], managed: s.managed || {}, pend: s.pend || null, sinStock: s.sinStock || {}, aviso: s.aviso || '' };
  }
  function guardar() {
    try { sessionStorage.setItem(CLAVE, JSON.stringify(S)); } catch (e) { /* sin almacenamiento: el armado vive en la página */ }
  }
  function esc(t) {
    return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
  }
  function plata(n) { return '$' + Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
  function aNumero(t) {
    t = String(t || '').replace(/[^\d.,]/g, '');
    if (t.indexOf(',') > -1) t = t.split(',')[0];
    t = t.replace(/\./g, '');
    var n = parseInt(t, 10);
    return isNaN(n) ? null : n;
  }
  function miniatura(img) {
    if (!img) return '';
    var set = img.getAttribute('data-srcset') || img.getAttribute('srcset') || '';
    if (set) {
      var mejor = null;
      set.split(',').forEach(function (p) {
        var m = p.trim().split(/\s+/);
        var w = parseInt(m[1], 10) || 0;
        if (m[0] && w >= 100 && (!mejor || w < mejor.w)) mejor = { u: m[0], w: w };
      });
      if (mejor) return mejor.u;
    }
    var src = img.getAttribute('data-src') || img.currentSrc || img.getAttribute('src') || '';
    return src.indexOf('data:') === 0 ? '' : src;
  }
  function tipoDe(nombre) {
    if (/\b(vermouth|vermut|vermú)\b/i.test(nombre)) return 'botella';
    if (VASO.test(nombre)) return 'vaso';
    if (EXTRA.test(nombre)) return 'extra';
    return 'botella';
  }

  /* Lo que hay en el carrito, leído de la página. */
  function leerCarrito() {
    var out = [];
    var lineas = pagina.querySelectorAll('.js-cart-item');
    for (var i = 0; i < lineas.length; i++) {
      var el = lineas[i];
      var linea = el.getAttribute('data-item-id');
      var pid = (el.getAttribute('data-store') || '').replace('cart-item-', '');
      var nEl = el.querySelector('.cart-item-name');
      var vEl = el.querySelector('.cart-item-variant');
      var qEl = el.querySelector('.js-cart-quantity-input');
      var nombre = nEl ? nEl.textContent.replace(/\s+/g, ' ').trim() : '';
      var variante = vEl ? vEl.textContent.replace(/\s+/g, ' ').trim() : '';
      var q = qEl ? parseInt(qEl.value, 10) : 0;
      out.push({
        linea: linea, pid: pid, nombre: nombre + (variante ? ' (' + variante + ')' : ''), q: isNaN(q) ? 0 : q,
        img: miniatura(el.querySelector('img')),
        caja: CAJA_DE_ID[pid] || null,
        kit: !!el.querySelector('.cart-item-kit-link'),
        excluir: !!OTRAS_CAJAS[pid] || /gift ?card/i.test(nombre),
        tipo: tipoDe(nombre), esp: ESPUMANTE.test(nombre)
      });
    }
    return out;
  }
  function regalables() { return items.filter(function (it) { return !it.caja && !it.kit && !it.excluir && it.q > 0; }); }
  function item(linea) { for (var i = 0; i < items.length; i++) if (items[i].linea === linea) return items[i]; return null; }
  function enRegalos(linea, salvo) {
    var t = 0;
    S.gifts.forEach(function (g, i) { if (i !== salvo) t += g.units[linea] || 0; });
    return t;
  }
  function libres(linea) { var it = item(linea); return it ? Math.max(0, it.q - enRegalos(linea, -1)) : 0; }

  /* Ajusta los regalos a lo que hay en el carrito (si sacaron algo, sale de los regalos). */
  function ajustarRegalos() {
    var validas = {};
    regalables().forEach(function (it) { validas[it.linea] = it.q; });
    S.gifts.forEach(function (g) {
      Object.keys(g.units).forEach(function (l) { if (!validas[l]) delete g.units[l]; });
    });
    Object.keys(validas).forEach(function (l) {
      var sobra = enRegalos(l, -1) - validas[l];
      for (var i = S.gifts.length - 1; i >= 0 && sobra > 0; i--) {
        var u = S.gifts[i].units[l] || 0;
        var r = Math.min(u, sobra);
        if (r) { S.gifts[i].units[l] = u - r; if (!S.gifts[i].units[l]) delete S.gifts[i].units[l]; sobra -= r; }
      }
    });
    if (!regalables().length) { S.gifts = []; }
  }

  function cuenta(g) {
    var c = { bot: 0, vasos: 0, extra: 0, esp: false, total: 0, lugares: 0 };
    Object.keys(g.units).forEach(function (l) {
      var it = item(l), q = g.units[l] || 0;
      if (!it || !q) return;
      c.total += q;
      if (it.tipo === 'botella') { c.bot += q; if (it.esp) c.esp = true; } else if (it.tipo === 'vaso') c.vasos += q; else c.extra += q;
    });
    c.lugares = c.bot + (c.vasos ? 1 : 0);
    if (!c.lugares && c.extra) c.lugares = 1;
    return c;
  }
  function hay(k) { return !!(disp && disp[k] && disp[k].ok && !S.sinStock[k]); }
  function precioCaja(k) { return (disp && disp[k] && disp[k].precio) || CAJAS[k].precio; }
  function sugerir(g) {
    var c = cuenta(g);
    if (!c.total) return [];
    var tipos = ORDEN.filter(function (k) { return hay(k) && !(CAJAS[k].sinEspumantes && c.esp); });
    if (!tipos.length) return null;
    var mejor = [{ n: 0, p: 0, cajas: [] }];
    for (var i = 1; i <= c.lugares; i++) {
      var b = null;
      tipos.forEach(function (k) {
        var antes = mejor[Math.max(0, i - CAJAS[k].cap)];
        var cand = { n: antes.n + 1, p: antes.p + precioCaja(k), cajas: antes.cajas.concat([k]) };
        if (!b || cand.n < b.n || (cand.n === b.n && cand.p < b.p)) b = cand;
      });
      mejor[i] = b;
    }
    return mejor[c.lugares].cajas.slice().sort(function (a, b) { return CAJAS[b].cap - CAJAS[a].cap; });
  }
  function textoCajas(lista) {
    var c = {};
    lista.forEach(function (k) { c[k] = (c[k] || 0) + 1; });
    return Object.keys(c).map(function (k) { return (c[k] > 1 ? c[k] + ' × ' : '') + CAJAS[k].nombre; }).join(' + ');
  }
  function contenido(g) {
    return Object.keys(g.units).filter(function (l) { return g.units[l] > 0 && item(l); }).map(function (l) {
      return (g.units[l] > 1 ? g.units[l] + ' × ' : '') + item(l).nombre;
    }).join(', ');
  }
  function necesarias() {
    var c = {};
    ORDEN.forEach(function (k) { c[k] = 0; });
    if (!S.on) return c;
    S.gifts.forEach(function (g) {
      if (g.wrap !== 'caja') return;
      (sugerir(g) || []).forEach(function (k) { c[k]++; });
    });
    return c;
  }
  function enCarrito() {
    var c = {};
    ORDEN.forEach(function (k) { c[k] = { q: 0, linea: null }; });
    items.forEach(function (it) { if (it.caja) { c[it.caja].q += it.q; c[it.caja].linea = it.linea; } });
    return c;
  }

  /* Si el cliente sacó del carrito una caja que puso el armado, ese regalo pasa a bolsa. */
  function respetarCajasSacadas() {
    var tiene = enCarrito();
    ORDEN.forEach(function (k) {
      var m = S.managed[k] || 0;
      if (tiene[k].q >= m) return;
      S.managed[k] = tiene[k].q;
      var nec = necesarias();
      for (var i = S.gifts.length - 1; i >= 0 && nec[k] > tiene[k].q; i--) {
        var g = S.gifts[i];
        if (g.wrap === 'caja' && (sugerir(g) || []).indexOf(k) > -1) { g.wrap = 'bolsa'; nec = necesarias(); }
      }
    });
  }

  function esperar(cond, ms) {
    return new Promise(function (ok) {
      var t0 = Date.now();
      (function vuelta() {
        if (cond() || Date.now() - t0 > ms) { ok(); return; }
        setTimeout(vuelta, 150);
      })();
    });
  }
  function lineaEl(linea) { return pagina.querySelector('.js-cart-item[data-item-id="' + linea + '"]'); }
  function cantidadDe(linea) {
    var el = lineaEl(linea);
    var q = el && el.querySelector('.js-cart-quantity-input');
    return el ? (parseInt(q && q.value, 10) || 0) : 0;
  }
  function tocar(linea, selector) {
    var el = lineaEl(linea);
    var b = el && el.querySelector(selector);
    if (!b) return Promise.resolve(false);
    var antes = cantidadDe(linea);
    b.click();
    return esperar(function () { return !lineaEl(linea) || cantidadDe(linea) !== antes; }, 6000).then(function () { return true; });
  }
  function urlCarrito() {
    var f = pagina.querySelector('form[data-store="cart-form"]') || pagina.querySelector('form');
    return (f && f.getAttribute('action')) || '/comprar/';
  }
  function sumarAlCarrito(k, q) {
    var cuerpo = 'add_to_cart=' + encodeURIComponent(CAJAS[k].id) + '&quantity=' + encodeURIComponent(q);
    return fetch(urlCarrito(), { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: cuerpo })
      .then(function (r) { return r.ok; }, function () { return false; });
  }

  /* Pone en el carrito las cajas que piden los regalos: suma, resta o quita líneas de caja. */
  function sincronizar() {
    if (sincronizando) return;
    var tiene = enCarrito(), nec = necesarias();
    var sumar = [], cambiar = [];
    ORDEN.forEach(function (k) {
      var base = Math.max(0, tiene[k].q - (S.managed[k] || 0));
      var meta = base + nec[k];
      if (meta === tiene[k].q) { S.managed[k] = nec[k]; return; }
      if (!tiene[k].linea) sumar.push({ k: k, q: meta, nec: nec[k] });
      else cambiar.push({ k: k, linea: tiene[k].linea, desde: tiene[k].q, hasta: meta, nec: nec[k] });
    });
    if (!sumar.length && !cambiar.length) { guardar(); return; }
    sincronizando = true;
    pintar();
    var cadena = Promise.resolve();
    cambiar.forEach(function (op) {
      cadena = cadena.then(function () {
        if (op.hasta === 0) return tocar(op.linea, '.js-cart-item-remove');
        var pasos = [], d = op.hasta - op.desde, sel = d > 0 ? '.js-cart-quantity-plus' : '.js-cart-quantity-minus';
        for (var i = 0; i < Math.abs(d); i++) pasos.push(sel);
        return pasos.reduce(function (p, s) { return p.then(function () { return tocar(op.linea, s); }); }, Promise.resolve());
      }).then(function () { S.managed[op.k] = op.nec; });
    });
    if (sumar.length) {
      cadena = cadena.then(function () {
        S.pend = {};
        sumar.forEach(function (op) { S.pend[op.k] = op.q; S.managed[op.k] = op.nec; });
        guardar();
        return sumar.reduce(function (p, op) { return p.then(function () { return sumarAlCarrito(op.k, op.q); }); }, Promise.resolve());
      }).then(function () { location.reload(); });
      return;
    }
    cadena.then(function () {
      sincronizando = false;
      guardar();
      refrescar();
    });
  }

  /* Revisa si la caja que se intentó sumar antes de recargar quedó en el carrito. */
  function revisarPendientes() {
    if (!S.pend) return;
    var tiene = enCarrito();
    Object.keys(S.pend).forEach(function (k) {
      if (tiene[k].q < S.pend[k]) {
        S.sinStock[k] = 1;
        S.managed[k] = tiene[k].q;
        S.aviso = 'No pudimos sumar la ' + CAJAS[k].nombre.replace('Caja', 'caja') + ' al carrito. Te sugerimos otra caja o la bolsa.';
      }
    });
    S.pend = null;
    guardar();
  }

  /* Precio y stock de las cajas: se leen de su página en la tienda. */
  function cargarCajas() {
    if (disp) return Promise.resolve();
    var cache = null;
    try { cache = JSON.parse(sessionStorage.getItem(CLAVE + 'Cajas') || 'null'); } catch (e) { cache = null; }
    if (cache && Date.now() - cache.t < 600000) { disp = cache.d; return Promise.resolve(); }
    var d = {};
    return Promise.all(ORDEN.map(function (k) {
      return fetch(CAJAS[k].url, { credentials: 'same-origin' }).then(function (r) {
        if (!r.ok) { d[k] = { ok: false }; return; }
        return r.text().then(function (html) {
          var doc = new DOMParser().parseFromString(html, 'text/html');
          var boton = doc.querySelector('.js-addtocart');
          var precio = doc.querySelector('#price_display, .js-price-display');
          var img = doc.querySelector('meta[property="og:image"]');
          var ok = !!boton && !boton.disabled && !boton.classList.contains('nostock') && !boton.classList.contains('contact');
          var src = img ? img.getAttribute('content') || '' : '';
          d[k] = { ok: ok, precio: precio ? aNumero(precio.textContent) : null, img: /\/products\//.test(src) ? src : '' };
        });
      }, function () { d[k] = { ok: false }; });
    })).then(function () {
      disp = d;
      try { sessionStorage.setItem(CLAVE + 'Cajas', JSON.stringify({ t: Date.now(), d: d })); } catch (e) { /* nada */ }
    });
  }

  function normalizarCajas() {
    if (!disp) return;
    S.gifts.forEach(function (g) {
      if (g.wrap === 'caja' && cuenta(g).total && sugerir(g) === null) {
        g.wrap = 'bolsa';
        S.aviso = 'Por ahora no tenemos cajas para ese regalo: va en bolsa de regalo.';
      }
    });
  }

  /* Los campos "Regalo N" van dentro del formulario del carrito y llegan al pedido. */
  function camposEnFormulario() {
    var cont = raiz.querySelector('.edbr-campos');
    if (!cont) return;
    var html = '';
    if (S.on) {
      var n = 0;
      S.gifts.forEach(function (g) {
        var c = cuenta(g);
        if (!c.total) return;
        n++;
        var envoltorio = g.wrap === 'caja' ? textoCajas(sugerir(g) || []) : 'Bolsa de regalo';
        html += '<input type="hidden" name="custom[Regalo ' + n + ']" value="' + esc(envoltorio + ': ' + contenido(g)) + '">';
      });
    }
    if (cont.innerHTML !== html) cont.innerHTML = html;
  }

  function pintar() {
    var lista = regalables();
    var hayKits = items.some(function (it) { return it.kit; });
    if (!lista.length) { raiz.hidden = true; ui.innerHTML = ''; camposEnFormulario(); return; }
    raiz.hidden = false;
    var unidades = lista.reduce(function (a, it) { return a + it.q; }, 0);
    var sueltos = lista.map(function (it) { return [it, libres(it.linea)]; }).filter(function (x) { return x[1] > 0; });
    var libresTot = sueltos.reduce(function (a, x) { return a + x[1]; }, 0);
    var hayVacio = S.gifts.some(function (g) { return !cuenta(g).total; });
    var h = '<div class="edbr-hd"><div><h2 class="edbr-h">¿Es para regalo?</h2><p class="edbr-sub">' +
      (S.on ? 'Elegí qué va en cada regalo y cómo lo envolvemos.' : 'Caja EDB o bolsa de regalo sin costo.') + '</p></div>' +
      '<button type="button" class="edbr-sw" role="switch" aria-checked="' + S.on + '" aria-label="Es para regalo" data-a="sw"' + (sincronizando ? ' disabled' : '') + '></button></div>';
    if (S.on) {
      if (S.aviso) h += '<p class="edbr-aviso" role="status">' + esc(S.aviso) + '</p>';
      S.gifts.forEach(function (g, gi) {
        var c = cuenta(g), vacio = !c.total;
        var prods = '';
        lista.forEach(function (it) {
          var q = g.units[it.linea] || 0, libre = libres(it.linea);
          if (!q && !libre) return;
          var foto = it.img ? '<img src="' + esc(it.img) + '" alt="">' : '<span class="edbr-ph"></span>';
          if (it.q === 1) {
            prods += '<label class="edbr-pi">' + foto + '<span class="edbr-t">' + esc(it.nombre) + '</span><input type="checkbox"' + (q ? ' checked' : '') +
              ' data-a="pick" data-g="' + gi + '" data-l="' + esc(it.linea) + '" aria-label="' + esc(it.nombre) + ' en el regalo ' + (gi + 1) + '"></label>';
          } else {
            var nota = q + ' en este regalo' + (libre ? ' · ' + (libre > 1 ? 'quedan ' + libre + ' libres' : 'queda 1 libre') : '');
            prods += '<div class="edbr-pi">' + foto + '<span class="edbr-t">' + esc(it.nombre) + '<small>' + nota + '</small></span><span class="edbr-step">' +
              '<button type="button" aria-label="Sacar uno de este regalo" data-a="u" data-d="-1" data-g="' + gi + '" data-l="' + esc(it.linea) + '"' + (q ? '' : ' disabled') + '>−</button><b>' + q + '</b>' +
              '<button type="button" aria-label="Sumar uno a este regalo" data-a="u" data-d="1" data-g="' + gi + '" data-l="' + esc(it.linea) + '"' + (libre ? '' : ' disabled') + '>+</button></span></div>';
          }
        });
        var cargando = !disp;
        var cajas = vacio || cargando ? [] : sugerir(g);
        /* Ya cargaron y no hay ninguna para este regalo: la opción no se muestra (nunca se muestra algo sin stock). */
        var sinCaja = cajas === null || (!cargando && !ORDEN.some(function (k) { return hay(k); }));
        var precio = (cajas || []).reduce(function (a, k) { return a + precioCaja(k); }, 0);
        var fotoCaja = cajas && cajas.length && disp && disp[cajas[0]] && disp[cajas[0]].img ? '<img src="' + esc(disp[cajas[0]].img) + '" alt="">' : '<span class="edbr-ic">' + CAJA_SVG + '</span>';
        h += '<div class="edbr-card"><div class="edbr-gt"><h3>Regalo ' + (gi + 1) + '</h3>' +
          (S.gifts.length > 1 ? '<button type="button" class="edbr-link" data-a="del" data-g="' + gi + '">Quitar regalo</button>' : '') + '</div>' +
          '<div class="edbr-lbl">Qué va</div>' +
          (prods ? '<div class="edbr-pick">' + prods + '</div>' : '<p class="edbr-vacio">Todo lo del carrito ya está en otros regalos. Para sumar algo acá, destildalo en el regalo donde está.</p>') +
          '<div class="edbr-lbl">Cómo lo envolvemos</div><div class="edbr-opts' + (sinCaja ? ' edbr-una' : '') + '">' +
          (sinCaja ? '' : '<button type="button" class="edbr-opt" aria-pressed="' + (g.wrap === 'caja') + '" data-a="wrap" data-v="caja" data-g="' + gi + '"' + (vacio || cargando || sincronizando ? ' disabled' : '') + '>' + fotoCaja +
          '<span><b>' + (cajas.length ? esc(textoCajas(cajas)) : 'Caja EDB') + '</b><span class="edbr-pr">' + (vacio ? '—' : cargando ? 'Cargando…' : plata(precio)) + '</span></span></button>') +
          '<button type="button" class="edbr-opt" aria-pressed="' + (g.wrap === 'bolsa') + '" data-a="wrap" data-v="bolsa" data-g="' + gi + '"' + (vacio || sincronizando ? ' disabled' : '') + '><span class="edbr-ic">' + BOLSA_SVG + '</span>' +
          '<span><b>Bolsa de regalo</b><span class="edbr-free">Sin costo</span></span></button></div></div>';
      });
      if (libresTot && !hayVacio) h += '<button type="button" class="edbr-more" data-a="add">+ Armar otro regalo</button>';
      if (sueltos.length) h += '<p class="edbr-left">No va para regalo: ' + sueltos.map(function (x) { return (x[1] > 1 ? x[1] + ' × ' : '') + esc(x[0].nombre); }).join(', ') + '</p>';
      if (!libresTot && unidades > S.gifts.length) h += '<p class="edbr-left">¿Querés armar otro regalo? Destildá lo que va aparte.</p>';
      if (hayKits) h += '<p class="edbr-left">Las EDB Box ya vienen en su caja.</p>';
      if (sincronizando) h += '<p class="edbr-cargando" role="status">Actualizando las cajas del carrito…</p>';
    }
    ui.innerHTML = h;
    camposEnFormulario();
  }

  function refrescar() {
    items = leerCarrito();
    ajustarRegalos();
    respetarCajasSacadas();
    normalizarCajas();
    guardar();
    pintar();
  }

  function accion(el) {
    if (sincronizando) return;
    var a = el.getAttribute('data-a'), gi = +el.getAttribute('data-g'), l = el.getAttribute('data-l');
    var cambiaCajas = true;
    S.aviso = '';
    if (a === 'sw') {
      S.on = !S.on;
      if (S.on && !S.gifts.length) {
        var u = {};
        regalables().forEach(function (it) { u[it.linea] = it.q; });
        S.gifts = [{ units: u, wrap: 'bolsa' }];
      }
      if (S.on && !disp) { pintar(); cargarCajas().then(function () { pintar(); }); }
    } else if (a === 'add') {
      S.gifts.push({ units: {}, wrap: 'bolsa' });
      cambiaCajas = false;
    } else if (a === 'del') {
      S.gifts.splice(gi, 1);
    } else if (a === 'wrap') {
      S.gifts[gi].wrap = el.getAttribute('data-v');
    } else if (a === 'u') {
      var g = S.gifts[gi], q = g.units[l] || 0;
      if (+el.getAttribute('data-d') < 0) { if (q > 1) g.units[l] = q - 1; else delete g.units[l]; }
      else if (libres(l) > 0) g.units[l] = q + 1;
    } else if (a === 'pick') {
      if (el.checked && libres(l) > 0) S.gifts[gi].units[l] = 1;
      else if (!el.checked) delete S.gifts[gi].units[l];
    }
    normalizarCajas();
    guardar();
    pintar();
    if (cambiaCajas && (disp || !S.on)) sincronizar();
  }

  raiz.addEventListener('click', function (e) {
    var el = e.target.closest('[data-a]');
    if (!el || el.tagName === 'INPUT' || el.disabled) return;
    e.preventDefault();
    accion(el);
  });
  raiz.addEventListener('change', function (e) {
    if (e.target.matches('input[data-a="pick"]')) accion(e.target);
  });

  function montar() {
    var prods = pagina.querySelector('.cart-page-products');
    if (!prods) { raiz.hidden = true; return false; }
    if (raiz.parentNode !== prods) prods.appendChild(raiz);
    return true;
  }

  function iniciar() {
    if (!montar()) return;
    items = leerCarrito();
    var pedido = /[?&]regalo=1\b/.test(location.search);
    if (pedido && !S.on) {
      S.on = true;
      if (!S.gifts.length) {
        var u = {};
        regalables().forEach(function (it) { u[it.linea] = it.q; });
        S.gifts = [{ units: u, wrap: 'bolsa' }];
      }
    }
    revisarPendientes();
    refrescar();
    if (S.on) {
      cargarCajas().then(function () {
        refrescar();
        sincronizar();
      });
    }
    if (pedido && raiz.scrollIntoView) setTimeout(function () { raiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 300);
    var espera = null;
    observador = new MutationObserver(function (ms) {
      var afuera = false;
      for (var i = 0; i < ms.length; i++) if (!raiz.contains(ms[i].target)) { afuera = true; break; }
      if (!afuera) return;
      clearTimeout(espera);
      espera = setTimeout(function () {
        montar();
        if (!sincronizando) refrescar();
      }, 250);
    });
    observador.observe(pagina, { childList: true, subtree: true, characterData: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();

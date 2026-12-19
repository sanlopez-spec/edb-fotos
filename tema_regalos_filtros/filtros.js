/* Filtro "Tipo de regalo" de la categoría Regalos: EDB Box (con sus tipos), Gift Card y los accesos de la tira de arriba.
   También aparece en los listados a los que se llega desde Regalos (clase edb-gift). */
(function () {
  var D = document, H = D.documentElement, L = location;
  var TQ = new URLSearchParams(L.search).get('theme_installation_id');
  function norm(p) {
    p = (p || '/').toLowerCase();
    var i = p.indexOf('/page/');
    if (i > -1) p = p.slice(0, i + 1);
    return p.charAt(p.length - 1) === '/' ? p : p + '/';
  }
  var P = norm(L.pathname), R = P.indexOf('/regalos/') === 0;
  if (!R && !H.classList.contains('edb-gift')) return;

  var B = '/regalos/edb-box1/';
  /* Tipos de box: nombre que se muestra y final de la dirección de su subcategoría. Para sumar un tipo, agregar una línea. */
  var T = [
    ['Espumantes', 'box-de-espumantes/'],
    ['Vinos', 'box-de-vinos/'],
    ['Spritz y aperitivos', 'box-de-spritz-y-aperitivos/'],
    ['Whisky', 'box-de-whisky/'],
    ['Cervezas', 'box-de-cervezas/'],
    ['Sin alcohol', 'box-sin-alcohol/']
  ];
  var items = [
    { t: 'EDB Box', h: B + '?sort_by=user', b: 1, s: T.map(function (x) { return { t: x[0], h: B + x[1] + '?sort_by=price-ascending' }; }) },
    { t: 'Gift Card', h: '/regalos/gift-card/' }
  ];
  var tp = D.getElementById('edbr-tpl');
  if (tp && tp.content) [].forEach.call(tp.content.querySelectorAll('.edbr-c a'), function (a) {
    items.push({ t: a.textContent.trim(), h: a.getAttribute('href') });
  });

  function ruta(h) { return norm(h.split('#')[0].split('?')[0]); }
  function url(h) {
    if (!TQ) return h;
    var p = h.split('#');
    return p[0] + (p[0].indexOf('?') > -1 ? '&' : '?') + 'theme_installation_id=' + TQ + (p[1] ? '#' + p[1] : '');
  }
  function actual(o) {
    var r = ruta(o.h);
    return r === P || (!R && r.indexOf('estuches') > -1 && P.indexOf('estuches') > -1);
  }
  function li(o) {
    var e = D.createElement('li'), a = D.createElement('a'), on = actual(o);
    e.className = 'category-item' + (o.b ? ' edbrf-b' : '') + (on ? ' edbrf-on' : '');
    a.className = 'font-small';
    a.href = url(o.h);
    a.textContent = o.t;
    if (on) a.setAttribute('aria-current', 'page');
    e.appendChild(a);
    if (o.s && R) {
      var u = D.createElement('ul');
      u.className = 'edbrf-s';
      o.s.forEach(function (x) { u.appendChild(li(x)); });
      e.appendChild(u);
    }
    return e;
  }
  function bloque() {
    var w = D.createElement('div'), h = D.createElement('div'), u = D.createElement('ul');
    w.className = 'filters-categories-container edbrf';
    h.className = 'filters-title';
    h.textContent = 'Tipo de regalo';
    u.className = 'filters-options bottom-line list-unstyled';
    items.forEach(function (o) { u.appendChild(li(o)); });
    w.appendChild(h);
    w.appendChild(u);
    return w;
  }

  var dk = D.querySelector('.filters-desktop-content'), mb = D.querySelector('#modal-filters .modal-body');
  if (R) {
    [].forEach.call(D.querySelectorAll('.filters-desktop-content .filters-categories-container,.filters-desktop-content .category-back,#modal-filters .filters-categories-container'), function (e) {
      e.parentNode.removeChild(e);
    });
    /* Un tipo con una sola box no trae columna de filtros: se arma, para poder pasar a los otros. */
    var tb = D.querySelector('#ns-section-product_list .js-product-table'), col = !dk && tb && tb.parentNode, fila = col && col.parentNode;
    if (fila) {
      var c = D.createElement('div'), t = D.createElement('h2');
      dk = D.createElement('div');
      c.className = 'filters-controls-content';
      t.className = 'filters-desktop-heading';
      t.textContent = 'Filtrar por';
      dk.className = 'filters-desktop-content';
      c.appendChild(t);
      c.appendChild(dk);
      fila.insertBefore(c, col);
      fila.classList.add('grid-md-auto-4');
    }
  }
  if (dk) dk.insertBefore(bloque(), dk.firstChild);
  if (mb) mb.insertBefore(bloque(), mb.firstChild);
})();

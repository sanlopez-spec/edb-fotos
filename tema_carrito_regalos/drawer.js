(function () {
  'use strict';
  /* EDB: en el carrito lateral, un acceso para armar los regalos en la página del carrito. */
  var REGALO = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 8h18v4H3zM5 12h14v8H5z"/><path d="M12 8v12M12 8c-1.5-3-5-3-4.5-.5S12 8 12 8zm0 0c1.5-3 5-3 4.5-.5S12 8 12 8z"/></svg>';
  function enlace(form) {
    var url = (form && form.getAttribute('action')) || '/comprar/';
    var extra = [];
    location.search.replace(/^\?/, '').split('&').forEach(function (p) {
      if (/^(preview|theme)[^=]*=/i.test(p)) extra.push(p);
    });
    extra.push('regalo=1');
    return url + (url.indexOf('?') > -1 ? '&' : '?') + extra.join('&');
  }
  function poner() {
    var boton = document.getElementById('ajax-cart-submit-div');
    if (!boton || !boton.parentNode) return;
    var antes = boton.previousElementSibling;
    if (antes && antes.classList.contains('edbr-dw')) return;
    var a = document.createElement('a');
    a.className = 'edbr-dw';
    a.href = enlace(boton.closest('form'));
    a.innerHTML = REGALO + '<span><b>¿Es para regalo?</b>Armá tus regalos y elegí caja EDB o bolsa sin costo.</span><span class="edbr-dw-ar" aria-hidden="true">›</span>';
    boton.parentNode.insertBefore(a, boton);
  }
  function iniciar() {
    poner();
    var t = null;
    new MutationObserver(function () {
      clearTimeout(t);
      t = setTimeout(poner, 200);
    }).observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();

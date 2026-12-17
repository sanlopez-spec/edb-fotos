const { JSDOM } = require('/tmp/node_modules/jsdom');
const fs = require('fs');
const B = fs.readFileSync('/home/claude/tema/bloque_drawer.html', 'utf8');
const panel = '<div class="js-visible-on-cart-filled"><div class="js-ajax-cart-submit" id="ajax-cart-submit-div"><input type="submit" name="go_to_checkout" value="Iniciar compra"></div></div>';
const html = `<!DOCTYPE html><html><body>${B}<div id="modal-cart"><form action="https://www.estaciondebebidas.com/comprar/" data-store="cart-form"><div class="cart-row">${panel}</div></form></div></body></html>`;
const dom = new JSDOM(html, { url: 'https://www.estaciondebebidas.com/vinos/?sort_by=user&theme_installation_id=15140679', runScripts: 'dangerously' });
const d = dom.window.document;
setTimeout(() => {
  const a = d.querySelector('.edbr-dw');
  console.log('enlace:', a && a.href, '| antes del botón:', a && a.nextElementSibling.id);
  d.querySelector('.cart-row').innerHTML = panel; // el carrito lateral se vuelve a dibujar
  setTimeout(() => {
    console.log('después de redibujar:', d.querySelectorAll('.edbr-dw').length, 'enlace(s)');
  }, 400);
}, 100);

// Orden manual de una categoría en Productos > Organizar > Ordenar (/admin/products/organize), 21/12/2026.
//
// Con "Orden manual", la lista es un componente de arrastrar (dnd-kit). Con el panel del navegador de la app
// escondido no se puede arrastrar, así que se llama a la función onChange de la lista, que es la que usa el
// componente al soltar: recibe el arreglo de productos con UN solo elemento movido y registra ese movimiento.
// Nada queda guardado hasta tocar "Guardar".
//
// Uso, con javascript_tool en la pestaña del administrador:
//   1. Pestaña "Ordenar"; elegir la categoría en #categoryId y "Orden manual" (valor "user") en #sortBy
//      (con el setter nativo del select y un evento change).
//   2. Pegar este archivo (define window.__ord).
//   3. await window.__ord.mover(OBJETIVO, 0, OBJETIVO.length), con OBJETIVO = IDs de producto (texto) en el orden
//      buscado. Los que no están en OBJETIVO quedan después, en el orden que tenían (en Regalos, las 64 ocultas).
//   4. Controlar que window.__ord.ids().slice(0, OBJETIVO.length) sea igual a OBJETIVO y tocar el último "Guardar".
//   5. Recargar la página y volver a mirar la categoría: "Orden manual" y el mismo orden.
// En Regalos (105 productos) los 41 movimientos tardaron 5 segundos. La tienda tarda unos minutos en mostrarlo.

window.__ord = {
  props() {
    const lis = document.querySelectorAll('li.stratus--sortable-item');
    if (!lis.length) return null;
    const fk = Object.keys(lis[0]).find(k => k.startsWith('__reactFiber'));
    let f = lis[0][fk];
    for (let k = 0; k < 30 && f; k++) {
      const p = f.memoizedProps || {};
      if (Array.isArray(p.items) && typeof p.onChange === 'function' && p.renderItem) return p;
      f = f.return;
    }
    return null;
  },
  ids() { const p = this.props(); return p ? p.items.map(x => String(x.id)) : null; },
  async mover(obj, desde, hasta) {
    const log = [];
    for (let k = desde; k < Math.min(hasta, obj.length); k++) {
      const p = this.props(); const ids = p.items.map(x => String(x.id));
      const from = ids.indexOf(obj[k]);
      if (from < 0) return {err: 'falta ' + obj[k], k, log};
      if (from === k) { log.push([k, 'ya']); continue; }
      const nuevo = p.items.slice(); const [it] = nuevo.splice(from, 1); nuevo.splice(k, 0, it);
      p.onChange(nuevo);
      let ok = false;
      for (let t = 0; t < 40; t++) {
        await new Promise(r => setTimeout(r, 50));
        const i2 = this.ids();
        if (i2 && i2[k] === obj[k] && i2.length === ids.length) { ok = true; break; }
      }
      log.push([k, from, ok]);
      if (!ok) return {err: 'no se actualizó', k, log};
    }
    return {ok: true, log};
  }
};

// Orden del 21/12 (Gift Card; espumantes, vinos, Spritz, whisky, cervezas y sin alcohol; de menor a mayor precio).
// En EDB Box es el mismo, sin la Gift Card.
window.__ordenRegalos = ["388135367", "389364651", "389364679", "389728025", "389364769", "389364708", "389364750",
  "389323036", "389363875", "389739686", "389364358", "389364316", "389364207", "389364462", "389364517", "389364805",
  "389364551", "389364588", "389364847", "389739187", "389364622", "389530212", "389365240", "389740136", "389365265",
  "389365292", "389738220", "389365162", "389530102", "389365193", "389365215", "389738660", "389364880", "389364916",
  "389364963", "389736856", "389365062", "389365147", "389365324", "389365348", "389737653"];

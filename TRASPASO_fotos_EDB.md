# Traspaso — Fotos y descripciones de la tienda online EDB

Tienda: estaciondebebidas.com (Tiendanube, store 972269). Responsable: Santiago López Couselo. Todo en español.

---

## 1. Reglas de trabajo (obligatorias)

**Modo de trabajo**
- **Automatizar siempre**: Claude hace todo de punta a punta y Santiago aprueba.

**Fotos**
- **Toda foto nueva va con fondo blanco, en la posición 1.** Si el producto ya tiene fotos, se sube igual la nueva: queda primera y la anterior pasa a segundo lugar. (Regla vigente desde el 24/11/2026; reemplaza a la anterior de "evitar fotos extra".)
- **No se sube ninguna foto que no esté 100% revisada.** Hay que verla a tamaño completo y con cero errores.
- **Buena luz y nitidez.** Se rechazan las fotos:
  - oscuras, blandas o desenfocadas
  - arrugadas o deformadas
  - recortadas
  - con marcas de agua, sellos o logos de otras tiendas
  - generadas por IA (texto de etiqueta deformado)
- **Vinos: borrar siempre el año de cosecha visible en la etiqueta antes de subir.**
- En tabaquería se usa la versión argentina del producto (advertencias sanitarias en español), no la importada de Brasil o Alemania.
- **Si no se encuentra una foto que cumpla:** se arma una lista y Santiago la busca a mano. Santiago manda sus fotos por el chat y van a `fuentes/<codigo>.png`.

**Descripciones**
- **Todo producto que se sube lleva descripción.**
- **Vinos y bebidas** — formato aprobado, el del Saint Felicien Cabernet Franc, en HTML `<p><strong>TÍTULO</strong><br>texto</p>` con estas secciones:
  - CORTE
  - LUGAR DE ELABORACIÓN
  - (ELABORACIÓN)
  - CRIANZA
  - NOTAS DE CATA
  - HISTORIA
  - ENÓLOGO
- **Añadas específicas**: agregar la sección "LA AÑADA XXXX". Debe ser técnica (clima del año, diferencias con otras añadas) y estar contada como la contaría el enólogo.
- **Tabaquería** — formato adaptado, con estas secciones:
  - DESCRIPCIÓN
  - ORIGEN o ELABORACIÓN
  - NOTAS o CARACTERÍSTICAS
  - HISTORIA (solo si hay datos ciertos)
- **NUNCA** se pone "precio de lista" ni ningún precio.
- No se inventa historia. Si no hay datos, se usa una redacción neutra.

---

## 2. Herramientas y procedimiento

### Tiendanube (conector)
- `list_products`: el campo `image_count` dice cuántas fotos tiene cada producto.
- `update_product`: carga la foto y la descripción. Ejemplo:
  - `images=[{src, position:1, alt:{es_AR}}]` pone la foto nueva en la posición 1 y las anteriores se corren.
  - `description={"es": html}`.
- El conector **no puede borrar fotos**. Las que haya que borrar se anotan en Trello y Santiago las borra a mano o con Claude in Chrome.

### Repo `sanlopez-spec/edb-fotos` (local: /home/claude/edb-fotos)
1. **Buscar candidatos**: crear `busquedas/<lote>.csv` con las columnas `codigo,consulta` y hacer push.
   - El workflow "Buscar fotos" (`scripts/buscar.py`) busca en Bing Imágenes, porque Mercado Libre bloquea a GitHub.
   - Genera `busquedas/<lote>/_candidatos.csv` y `_hoja_N.jpg`, que son hojas de contacto con hasta 8 candidatos por producto.
2. **Elegir**: revisar las hojas y elegir el número de candidato por código.
3. **Procesar**: crear `pedidos/<lote>.csv` con las columnas `codigo,url,lote` y hacer push.
   - El workflow "Procesar fotos" genera `<lote>/<codigo>.jpg` (1280x1280, fondo blanco), `_informe.csv` y `_vista_previa.jpg`.
   - En la URL se acepta `pagina:<url>` (toma el og:image de esa página) y alternativas separadas con `|`.
4. **Revisar a tamaño completo**: ver los JPG grandes y medir nitidez con la varianza del Laplaciano (cv2). Si queda bajo, revisar a ojo.
5. **Subir** fijando el commit: `https://raw.githubusercontent.com/sanlopez-spec/edb-fotos/<commit>/<lote>/<codigo>.jpg`. El commit se obtiene con `git log -1 --format=%H -- <lote>/<codigo>.jpg`.
6. **Verificar** con `list_products(product_ids=[...], fields_needed=["id","name","image_count"])`.

- **Vinos sin añada**: el año se ubica con OCR (`/tmp/buscar_anio.py`, tesseract) o con recortes ampliados. Se borra con OpenCV: máscara de los píxeles distintos a la mediana, dilatación y `cv2.inpaint(TELEA)`. El resultado va a `sinanada/<codigo>.jpg`.
- **Comandos útiles**:
  - Push: `git -c push.negotiate=true push -q origin main`
  - Seguir el workflow: `gh run list -L1 --workflow <archivo>.yml --json databaseId -q '.[0].databaseId'` y después `gh run watch <id>`.
- **Pie de cada commit**:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_011y6x1hmzfiT8UrnGeW4a9C
  ```

### Trello (tablero "Tienda Online")
- Tarjeta de fotos a borrar: `ari:cloud:trello::card/workspace/5ee3b428fb8ecd86fa475ab5/6b0044d355bce0cb975b2a08`
- Lista "Por hacer": `ari:cloud:trello::list/workspace/5ee3b428fb8ecd86fa475ab5/6afe78872321da959ef9f639`
- Tarjetas por proveedor, en orden:

| Orden | Proveedor | Productos | ID de tarjeta |
|---|---|---|---|
| 1 | Catena | 54 | 6afe77421f36dcc552f30ece |
| 2 | Seba Tabaquería | 50 | 6afe7743dbe933da01d753ef |
| 3 | Salentein | 44 | 6afe7743bf1d5d049b850f3e |
| 4 | Peñas | 37 | — |
| 5 | 3 Blasones | 30 | — |
| 6 | Cepas | 27 | — |
| 7 | Frutapac | 27 | — |
| 8 | Merle | 25 | — |

- Cada vez que una foto nueva desplaza a una vieja, se comenta en la tarjeta qué foto vieja hay que borrar.

---

## 3. Estado al 24/11/2026

### Catena — terminado (falta poco)
- Fotos subidas, todas sin añada, y 26 descripciones en el formato aprobado.
- Pendiente:
  - Foto del **Estuche de Madera Catena Zapata x2** (361305607).
  - Confirmar con Santiago si el estuche se vende sin los vinos (así quedó en la descripción).
  - Opcional: sección "LA AÑADA 2017" para Estiba Reservada 2017 y Angélica Malbec Añada 17.
  - Cerrar la tarjeta de Trello con un comentario.
- Notas de cata escritas sin ficha oficial: Nebbiolo, Birth of Cabernet, L'Esploratore Cafayate, Nicasia Grand Blend y Nicasia Rosé Blend.
- También se subieron fotos de lotes de Santiago: Jim Beam Honey, Averna Mini (etiqueta en alemán, ya avisado), Borghetti Mini, Chilangos Blanco, Flor de Caña 4 Blanco, Libro Oro en los Viñedos, Semillon Doux y Estiba Reservada.

### Seba Tabaquería (categoría 8888386, 54 productos publicados) — en curso

**Subidos con foto y descripción (lote seba1, commit 8fc905f1ff9f57acbecbf5082d6e8a8f3bbebf33):**

| Código | Producto | ID |
|---|---|---|
| 1325-O | Papel RAW Black x50 | 206647163 |
| 2570-O | Gizeh Filtros Slim Carbón | 361306217 |
| 3188-O | Sedas OCB Bamboo | 361306212 |
| 4415-O | Sedas OCB X-Pert | 361306209 |
| 4416-O | Sedas OCB Virgin | 361306218 |
| 4419-O | Flandria Virginia | 361306211 |
| 4441-O | Flandria Green | 361306227 |
| 4423-O | Van Häasen Nativo | 361306207 |
| 4428-O | Cerrito Brown | 361306235 |
| 4429-O | Sayri Original | 361306194 |
| 4434-O | Café Crème Blue | 361306226 |
| 4437-O | Café Crème Red | 361306232 |
| 4438-O | Café Crème Original | 361306233 |
| 0781-O | Stanley Orange | 361306243 |

**Sin foto válida — lista para búsqueda manual de Santiago:**

| Código | Producto | ID | Motivo |
|---|---|---|---|
| 2569-O | Cohiba Mini x Unidad | 205532439 | La foto candidata no se pudo descargar; probar otra |
| 4063-O | Cigarrito Handelsgold | 361306191 | Variante desconocida |
| 1183-O | Gizeh Slim Filters (rojo) | 361306193 | Candidato recortado |
| 4425-O | Van Häasen Vainilla 30g | 361306196 | Arrugada, con marca de agua |
| 4430-O | Pueblo Amarillo 30g | 361306202 | Sin versión argentina |
| 4424-O | Van Häasen Original Blend 30g | 361306204 | Oscura |
| 0824-O | Armador OCB Metal | 361306214 | Desenfocada |
| 2539-O | Van Kiff Nativo | 361306219 | — |
| 2349-O | Picador Metálico Mediano | 361306220 | Genérico |
| 4439-O | Van Häasen Middle Blend 30g | 361306223 | Blanda |
| 1479-O | Cigarrera Blunt Rey | 361306224 | Muchos diseños |
| 4433-O | Saints Vainilla | 361306229 | Deformada |
| 2162-O | Picador Lion Acrílico | 361306234 | Muchos diseños |
| 1484-O | Cigarrera Grande Blunt Rey | 361306236 | Muchos diseños |

**PENDIENTE por la regla nueva** — estos productos ya tenían fotos y hay que subirles la foto nueva con fondo blanco en la posición 1 y la descripción:
- Principes Corona, Mac Baren, Mecha Zippo
- Blunt Rey Celulosa, Blunt Rey Filtros, Blunt Rey King, Blunt Wrap
- Clipper Grande, Picador Acrílico
- OCB Filtros, OCB Blue, OCB Regular, OCB Orgánico, OCB Extra Slim
- Phillies
- Romeo y Julieta Tubo 1/2/3
- Sauver
- Cigarrera Gizeh, Gizeh Extra Slim
- Guantanamera
- Lion Celulosa, Lion 420
- Saints 30g
- Raw Black Magnetic

Para sacar los IDs: `list_products(category_id=8888386, fields_needed=["id","name","image_count","description"])`. Comentar en Trello cada foto vieja que quede en la posición 2 para borrarla.

### Próximos proveedores
Salentein → Peñas → 3 Blasones → Cepas → Frutapac → Merle. Se trabajan todos los productos, tengan o no foto, aplicando la regla de la posición 1.

---

## 4. Otros pendientes
- **Corrección de descripciones**: hay un prompt para Claude Code, ya entregado, que hace dos cosas:
  - limpia los bloques "PRECIO DE LISTA" de todas las descripciones;
  - agrega descripciones con los parámetros establecidos a los productos que no tienen.
  - Falta confirmar que se haya ejecutado.
- **Trello**: Pernod, faltantes de Baliquors, etc.
- **Fotos viejas a borrar**: ver la tarjeta de Trello correspondiente.

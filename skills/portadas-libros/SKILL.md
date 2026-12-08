---
name: portadas-libros
description: Usar al diseñar o revisar la portada o tapa de un libro (ebook o impreso), su miniatura o el lomo y la tapa completa para imprenta. NO aplica a afiches, láminas ni páginas interiores.
---

# Portadas de libros

Una portada se juzga casi siempre en miniatura: en una tienda, en la grilla de una biblioteca o en
un chat se ve de 44 a 180 px de ancho, y a ese tamaño tiene que decir qué libro es y de qué tipo.
Esta skill reúne el criterio en que coinciden los diseñadores de portadas y una revisión que lo
mide. Adaptada de `book-cover-design` (inference-sh/skills) y de las reglas de Amazon KDP, sin su
generador de imágenes de pago.

## 1. Qué manda

- Si el proyecto ya tiene una plantilla de portada definida (marco, tipografía, paleta de una
  colección), manda la plantilla; de acá se usan la revisión (sección 4) y el lomo para impresos.
- En cualquier otro libro rigen todas las secciones.

## 2. Criterio

- **Una idea visual.** Una imagen o un motivo, con el centro despejado; el detalle fino se vuelve
  barro en miniatura. La señal del género la dan el color y la composición antes que el texto:
  un clásico o un libro espiritual se reconoce por el cuadro y la serif clásica; un ensayo, por
  una portada tipográfica limpia; una novela, por una escena.
- **El título manda.** Jerarquía título, autor, subtítulo, en ese orden de tamaño. El título debe
  leerse a 80 px de ancho; si es largo, se parte en líneas equilibradas sin terminar una línea en
  palabra funcional («de», «la», «y»). El subtítulo puede no leerse en miniatura; el título no.
- **Tipografía.** Una o dos familias, la segunda claramente distinta. Para libros clásicos,
  una serif de tradición como Garamond. Sin mayúsculas sostenidas en textos largos y sin
  palabras sueltas en otro color o en cursiva para «destacar»: son rasgos de plantilla.
- **El texto se compone, nunca se genera.** Un modelo de imágenes escribe letras deformes. La
  imagen va sola; título y autor se dibujan encima, con un SVG rasterizado en un navegador o con
  una librería de imágenes (por ejemplo PIL).
- **La imagen.** Dominio público (pintor muerto hace más de 70 años) o propia, con su crédito en
  la contratapa o en la página de créditos. Cuidar que el recorte no corte la escena principal.
- **Sirve sin color.** Si en grises el título se confunde con el fondo, tampoco se leerá impreso
  en blanco y negro ni para quien no distingue rojo de verde.

## 3. Formatos

| Uso | Tamaño | Proporción |
|---|---|---|
| Ebook y EPUB general | 1600 x 2400 px o más | 2:3 |
| Kindle (KDP) | 1600 x 2560 px ideal | 5:8 (`--proporcion 5:8`) |
| Apple Books | 1400 x 1873 px mínimo | ~3:4 |
| Impreso | corte (6x9", 5,5x8,5", 5x8") a 300 dpi, más 3,2 mm de sangrado por lado | la del corte |

En un impreso, el texto queda a 6 mm o más del corte, y la tapa completa (contratapa, lomo y
portada en una sola imagen) se mide con `--lomo`. El grosor real del papel lo da la imprenta: el
número del script es para diseñar, no para mandar a imprimir sin confirmar.

## 4. Revisión (cada portada, antes de entregarla)

El script `scripts/revisar_portada.py` (en esta carpeta; requiere Python y Pillow) revisa y calcula:

```bash
python scripts/revisar_portada.py "<portada>" --uso ebook|sitio|imprenta
python scripts/revisar_portada.py --lomo <páginas> --papel crema --corte 6x9
```

1. Corregir cada `FALLA` (proporción, tamaño mínimo, contraste en grises). El umbral de contraste
   (0,16 de desviación de luminancia en la miniatura de 80 px) se calibró con unas 200 portadas
   reales de una colección clásica: la más baja dio 0,22.
2. Mirar la hoja de contacto que deja el script (con `Read`): portada entera, a 180, 80 y 44 px
   sobre fondo claro y oscuro, en grises y desenfocada. Se pasa si a 80 px se lee el título y se
   adivina el tipo de libro, y si desenfocada se distingue la forma del bloque del título. Los
   números solo avisan; la hoja decide.
3. Si la portada va dentro de un EPUB o PDF, mirar también el archivo armado: renderizarlo a PNG
   (skill mirar-office, comando `ver`) y mirarlo con Read.

## Listo cuando

- el script no da `FALLA` y la hoja se miró a 80 px y en grises;
- el crédito de la imagen está escrito donde corresponde;
- en un impreso, las medidas de la tapa completa salen del script y se dijo que falta confirmar el
  papel con la imprenta.

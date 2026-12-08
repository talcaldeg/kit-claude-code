---
name: buscar-libros
description: Usar cuando pidan buscar o conseguir un libro en PDF o EPUB de forma legal, preguntar si está en dominio público, alojarlo o redistribuirlo en un sitio o biblioteca propia, traducir una obra ajena o pedir permiso a su titular. NO aplica a comprar un libro ni a leer un PDF ya descargado (usar pdf-epub).
---

# Buscar libros y permisos

Regla: **un libro se aloja solo si se probó que se puede**; si no, va como enlace a una
descarga legal o para comprar. "Está en internet", "archive.org lo deja bajar" o "el sitio
dice gratis" no prueban nada. La memoria del modelo ubica; la fecha de muerte, la edición y
la licencia se leen en la fuente.

## 1. Primer paso: el buscador

El script `buscar_libro.py` (en esta carpeta; requiere Python 3 y acceso a internet, sin claves):

```bash
python buscar_libro.py "<título>" --autor "<autor>" --publicado <año de la 1.ª edición>
```

Consulta en paralelo Gutenberg (con respaldo OPDS si Gutendex cae), Internet Archive, Open
Library, Wikisource (es, en, fr) y Wikidata, y calcula el plazo en Chile, la UE, España, EE.UU. y
México. `--idioma es` filtra; `--muerte <año>` sin título da solo el cálculo. Sin resultados:
título original, sin artículo, un término solo, solo el apellido, otro idioma.

Cómo leer la salida:
- **Gutenberg y Wikisource**: texto revisado por voluntarios para EE.UU.; casi siempre sirve.
- **Internet Archive "descarga abierta"**: lo subió cualquiera. Un escaneo de 1922 sí; una
  traducción de 2001 subida por un usuario es piratería aunque baje. "Préstamo controlado" =
  no se redistribuye nunca, y tampoco sirve como fuente para traducir: copiar el libro prestado
  (páginas o texto) va contra las condiciones del préstamo, y una herramienta de IA puede negarse a
  hacerlo. Para traducir, una edición comprada o una en descarga abierta.
- **Wikidata**: confirmar que es la persona (descripción, fechas); los homónimos son frecuentes
  (por ejemplo, clérigos con el mismo nombre y apellido).

## 2. Fuentes, por tipo

| Qué | Dónde | Ojo |
|---|---|---|
| Clásicos en inglés, EPUB cuidado | Project Gutenberg, **Standard Ebooks** (EPUB de mejor diseño, CC0) | licencia Gutenberg: si se quita el encabezado, quitar también la marca "Project Gutenberg" |
| Textos en cualquier idioma, EPUB/PDF exportable | Wikisource (es, fr, la, en) | |
| Escaneos de ediciones antiguas | Internet Archive, HathiTrust (vista completa), Google Books (vista completa), Gallica (BnF, francés), Biblioteca Digital Hispánica (BNE), Biblioteca Virtual Miguel de Cervantes, Memoria Chilena, Europeana | HathiTrust y Google muestran "full view" según EE.UU.; fuera de EE.UU. a veces lo bloquean |
| Libros "gratis" de fundaciones, editoriales o instituciones | Sitios de congregaciones, universidades, organismos públicos | gratis para leer ≠ licencia para redistribuir: leer el aviso legal y, si no lo dice, escribir |
| Canadá y Australia | Faded Page, Gutenberg Canada, Gutenberg Australia | aplican vida + 50 (Canadá hasta 1971): legal allá, **no** en países con vida + 70; nunca alojar desde ahí sin calcular |
| Ejemplo opcional: catálogo temático (clásicos cristianos y textos de la Iglesia) | CCEL (ccel.org), New Advent (Padres, Summa en inglés), Corpus Thomisticum (latín), Documenta Catholica Omnia, vatican.va | traducciones modernas dentro de estos sitios pueden tener derechos: mirar la ficha. Los textos del Vaticano son © Libreria Editrice Vaticana: se enlazan, no se alojan |

Si el sitio de origen ofrece descarga y también lectura en línea, preferir enlazar la descarga.
Libros comprables (ebook pagado, usado, ISBN): se compran o se cotizan aparte.

## 3. ¿Se puede alojar? El dictamen

Antes de dictaminar, fijar el **territorio**: dónde están los servidores del sitio (un hosting
estático gratuito suele estar en EE.UU.) y dónde está el público que lo lee. Criterio
conservador por defecto: libre en ambos. Un proyecto puede asumir un riesgo distinto (por
ejemplo, alojar un libro en español libre en el país del público aunque siga protegido en
EE.UU., porque nadie de allá lo lee en ese idioma), pero esa decisión la toma y la deja escrita
quien responde por el sitio, no la herramienta. Con el criterio conservador:
- libro en el idioma del público local: libre en ese país y en el del servidor;
- libro en inglés u otro idioma: libre **en el país del público y en EE.UU.** a la vez.

El riesgo de equivocarse es un aviso de retiro (por ejemplo DMCA) al proveedor, que baja el
archivo y, si se repite, puede suspender la cuenta. Si llega uno, se baja el libro y se deja como
enlace, sin discutir. Lo demás es enlace.

1. **Autor**: año de muerte, de una fuente seria (Wikidata con referencia, autoridad de la
   biblioteca nacional de España, Francia o EE.UU., necrología de su orden o institución). Para
   el cálculo vale el año, desde el 1 de enero siguiente.
2. **Plazos** (los calcula el script):
   - Chile: vida + 70 (Ley 17.336, art. 10, plazo ampliado en 2003). No se confirmó si la
     ampliación revivió obras ya libres: se toma vida + 70 siempre, que es lo conservador.
     Obra de persona jurídica o anónima: 70 años desde la publicación.
   - UE, Reino Unido, Argentina, Perú: vida + 70. Colombia: vida + 80. México: vida + 100.
   - España: vida + 80 si el autor murió antes del 7-dic-1987; si no, vida + 70.
   - Francia: vida + 70; las prórrogas de guerra quedaron absorbidas por los 70 años (Cour de
     cassation, 2007), salvo los 30 años extra si el autor fue "mort pour la France".
   - EE.UU. (obras publicadas antes de 1978): 95 años desde la publicación; hoy libre lo
     publicado hasta 1930 (cada 1 de enero entra un año más). Obras de EE.UU. de 1931 a 1963
     no renovadas son libres (Stanford Copyright Renewal Database, Catalog of Copyright
     Entries en onlinebooks.library.upenn.edu/cce). **Obras extranjeras**: la URAA (1996)
     restauró las que seguían protegidas en su país, así que la falta de renovación no sirve.
   - Otro país: buscar su ley y su plazo; el script no lo calcula.
3. **La edición, no solo la obra**. Cada capa tiene su propio plazo:
   - traducción: el traductor es autor; una obra de 1923 en traducción de 1960 está protegida
     por el traductor. Buscar traducciones viejas o traducir uno mismo del original libre;
   - introducción, notas, aparato crítico de una edición moderna: se sacan o se usa otra
     edición;
   - el escaneo o la transcripción fiel de una obra libre no crea derechos nuevos (UE,
     directiva 2019/790, art. 14; EE.UU., Bridgeman v. Corel); el diseño y la portada de la
     editorial sí: se usa el texto, no el PDF maquetado moderno;
   - imprimatur y nihil obstat (y sellos equivalentes) no tienen que ver con los derechos.
4. **Licencias abiertas**: CC0, CC BY, CC BY-SA permiten alojar con atribución; CC BY-NC sirve
   si el sitio no es comercial; **ND** permite alojar, pero no traducir ni cambiar portada.
5. Dictamen en una línea, con su fuente: "Libre en Chile y EE.UU. (autor murió en 1923, edición
   de 1922): se aloja" / "En español, libre en Chile (autor murió en 1944; protegido en EE.UU.
   hasta 2038): se aloja solo si el proyecto asumió ese riesgo, si no, enlace" / "Protegido en
   Chile hasta el 31-dic-2028: enlace para comprar".

Si la duda no se resuelve con fuentes, va como enlace: un enlace nunca infringe.

## 4. Libro con derechos: conseguir el permiso

1. **Quién es el titular** (en este orden):
   - página de derechos (©) de la edición más reciente; la editorial vigente sabe a quién
     pertenecen aunque no los tenga;
   - herederos o albacea; en autores religiosos, casi siempre **su orden o congregación**
     (provincia donde murió o a la que pertenecía, y su archivo); la necrología de la orden
     da la provincia;
   - instituciones que administran los derechos de una obra o de un autor (una fundación, la
     editorial de un organismo, la Santa Sede para el magisterio pontificio);
   - sociedades de gestión de derechos reprográficos: SADEL (Chile), CEDRO (España), CFC
     (Francia), Copyright Clearance Center (EE.UU.); el WATCH File (Harry Ransom Center) para
     herederos de escritores en inglés;
   - obra huérfana (titular imposible de hallar): Chile no tiene régimen de obras huérfanas;
     la base de la EUIPO solo cubre instituciones europeas. Sin titular no hay permiso: enlace.
2. **Qué pedir**, todo en el mismo correo para que el sí sea fácil:
   - obra y edición exactas (título, año, traductor);
   - uso: difusión gratuita, sin fines de lucro, en <sitio>, con crédito y enlace a la
     edición comercial; formatos (EPUB, PDF); traducción a <idioma> si aplica;
   - territorio (mundial, por estar en internet) y plazo (indefinido, revocable por ellos);
   - pedir la respuesta por escrito y, si dicen que sí, la frase de crédito que quieren.
3. **Antes de enviar**: el correo sale a un tercero, así que lo envía la persona responsable del
   proyecto o se envía solo con su visto bueno; en el idioma del titular, con tono cordial y
   directo. Agendar el seguimiento si no hay respuesta.
4. **Al recibir el permiso**: guardar el correo (PDF) junto al libro en el repositorio o carpeta
   del sitio y anotar el permiso y su alcance en la ficha del libro.

## 5. Entrega

- Por libro: dónde está (enlace directo al EPUB o PDF), qué edición, dictamen y su fuente, y
  si se aloja, se enlaza o se compra. El archivo descargado se guarda en la carpeta del proyecto
  (no en la de descargas del navegador) y se revisa con la skill `pdf-epub`: abrirlo, no confiar
  en el peso ni en un código 200.
- **Antes de subir un libro a una biblioteca propia, revisar que no esté ya**: buscarlo por
  título y autor en el catálogo (también en otro idioma o traducción). Una obra es una sola
  ficha: otra traducción o idioma va como versión de la ficha existente, nunca como ficha nueva.
- Un libro que solo se lee en línea: buscar antes si se descarga en EPUB o PDF en otro sitio
  legal (del mismo titular u otro) y preferir esa descarga.

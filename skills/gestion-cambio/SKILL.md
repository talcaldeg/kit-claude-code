---
name: gestion-cambio
description: Usar al cambiar algo que otra persona ya usa (migrar un panel de Data Studio, Looker o Power BI a HTML, rediseñar una hoja o planilla, ajustar un panel publicado y su aviso «qué cambió», cambiar un proceso), o si piden que sea "fácil", "intuitivo", "que no se pierdan" o cómo lanzar o retirar algo. NO aplica a algo que nadie usa aún ni a cambios invisibles para el usuario.
---

# Gestión del cambio

**Principio:** la gente no se resiste al cambio, se resiste a perder lo que ya domina. Un cambio
es fácil cuando la persona reconoce su herramienta en la nueva, encuentra lo de siempre donde
siempre y descubre lo nuevo sin buscarlo. Lo que no se nota no se adopta; lo que desorienta se
abandona y se vuelve a lo viejo.

Marcos de los que sale el criterio: ADKAR de Prosci (conciencia, deseo, conocimiento,
habilidad, refuerzo), las transiciones de Bridges (todo cambio parte por un final: decir qué
se deja), Kotter (victorias tempranas visibles), difusión de Rogers (ventaja relativa,
compatibilidad, simplicidad, posibilidad de probar, observabilidad), la ley de Jakob (la gente
espera que lo nuevo funcione como lo que ya conoce) y las heurísticas de Nielsen
(consistencia, reconocer antes que recordar).

## 1. Antes de cambiar: inventario de lo que se usa

Se mira lo viejo **tal como lo ve el usuario** (render o captura, no el código ni la
definición) y se anota, pieza por pieza:

| Qué | Viejo | Nuevo | ¿Se mantiene? |
|---|---|---|---|
| Nombre de la herramienta, de cada sección y de cada cifra | | | |
| Orden y posición (qué está arriba a la izquierda, qué viene después) | | | |
| Color de cada serie o categoría | | | |
| Filtros y su valor por defecto (qué rango muestra al abrir) | | | |
| Qué responde a cada filtro y qué no | | | |
| Etiquetas de ejes y formatos (fechas, semanas, montos) | | | |
| Gestos: ordenar, paginar, pasar el mouse, descargar, navegar entre hojas | | | |
| Cada cifra de verdad: mismo valor para el mismo período | | | |
| Cómo se llega (enlace, favorito, índice, acceso o login) | | | |

Cada diferencia se clasifica:

- **Pérdida** (algo que podía hacer y ya no puede): se repone antes de lanzar. Es lo que más
  frustra y lo que hace volver a lo viejo.
- **Cambio sin ganancia** (otro nombre, otro orden, otro color, otro formato): se revierte a lo
  de antes. Cambiar por gusto cuesta reaprendizaje y no compra nada.
- **Cambio con ganancia** (corrige un error, se lee mejor, es más preciso): se mantiene **y se
  explica** en el aviso de qué cambió.
- **Novedad** (lo que motivó el cambio): se marca como nueva y se pone donde se ve, sin
  desplazar lo conocido; va al final de una fila o como pieza adicional, no en el lugar de algo
  que ya estaba.

## 2. Anclas de reconocimiento

Lo que hace que la persona sienta "es lo mismo, mejorado". Se conservan aunque el diseño nuevo
sugiera otra cosa:

1. **Los mismos nombres**, textuales, para secciones, tarjetas y métricas. Un nombre nuevo es
   una pieza que el usuario cree que desapareció.
2. **El mismo orden** de lectura (tarjetas, gráficos, tabla). Lo primero que miraban sigue
   arriba a la izquierda.
3. **El color sigue a la categoría**: si en lo viejo consultas era verde, en lo nuevo también.
   Si la paleta vieja no sirve (accesibilidad, modo oscuro), se conserva al menos el tono de las
   series principales y se cambia lo mínimo.
4. **El mismo estado al abrir**: el mismo período por defecto y los mismos filtros.
5. **Las mismas cifras**: se cuadra contra lo viejo antes de lanzar. Si una cifra difiere por
   una definición mejor, se dice en el aviso; una diferencia sin explicar mata la confianza en
   todo lo nuevo.
6. **Los mismos gestos**: si en lo viejo se ordenaba con clic en el título de la columna, en lo
   nuevo también.

## 3. El aviso de "qué cambió"

Toda versión nueva de algo que ya se usa lleva, en el lugar donde se abre, un aviso corto y
plegable ("¿Viene de <lo viejo>? Esto es lo que cambió"):

- Parte con **lo que se mantiene** (tranquiliza) y sigue con **lo nuevo**.
- Después, **dónde quedó** lo que se movió y **por qué** difiere lo que difiere.
- Cinco a siete líneas, en el lenguaje del usuario, sin jerga técnica.
- Se retira cuando lo viejo se apaga y pasa un tiempo prudente (un mes de uso normal).

**Cambios posteriores sobre el mismo aviso.** Cada ajuste que se publica después no se suma
como una línea más: el aviso que solo crece deja de leerse (un caso típico: un panel cuyo aviso
llegó a 11 ítems, con lo nuevo arriba y «lo mismo de siempre» en el quinto lugar). Al tocarlo:

1. Se reescribe entero, no se anexa: «lo que se mantiene» sigue primero y el tope de siete
   ítems se respeta.
2. Lo publicado en el último mes va con su fecha («Nuevo el 15-12: ...»). Pasado el mes,
   sale: si cambió cómo se lee una cifra, se funde en el ítem permanente que describe cómo es hoy
   (sin fecha ni historia); si era una pieza nueva, ya se ve sola y deja de anunciarse.
3. Se queda siempre, aunque sea vieja, la explicación de por qué una cifra difiere de lo viejo
   mientras lo viejo siga abierto: es lo que evita que se pierda la confianza.

Lo nuevo dentro de la herramienta se marca con una etiqueta discreta ("Nuevo") que sale al mes,
con la misma regla.

## 4. Convivencia y retiro

1. **Probar sin perder nada**: lo nuevo convive con lo viejo un período corto, con los dos
   enlaces en el mismo lugar y una línea que diga cuál reemplaza a cuál.
2. **Una fecha de retiro** acordada con quien decide. Sin fecha, la convivencia se eterniza y se
   mantienen dos versiones.
3. **Aviso en lo viejo**: antes de apagarlo, una línea arriba en lo viejo que lleve a lo nuevo.
4. **Al retirar**: el enlace viejo redirige a lo nuevo o muestra dónde está; nunca un error.
5. **Victoria temprana**: se anuncia con lo que resuelve para quien lo usa (la pregunta que antes
   no podía contestar), no con lo técnico.

## 5. Medir la adopción

- ¿Quién lo abrió y cuántas veces? (registros de acceso, si los hay).
- ¿Siguen abriendo lo viejo? Es la señal de que algo falta en lo nuevo: se pregunta qué.
- Las preguntas que llegan después del cambio son el inventario de lo que no quedó intuitivo:
  cada una se corrige en la herramienta, no solo se responde.

## 6. Prueba final, antes de publicar

Se abre lo nuevo como lo abriría el usuario (su pantalla, su celular, claro y oscuro) y se
responde con un sí:

- ¿Reconoce su herramienta en los primeros cinco segundos?
- ¿Encuentra lo de siempre sin leer el aviso?
- ¿Ve qué es nuevo sin buscarlo?
- ¿Todas las cifras que conoce dan lo mismo, o el aviso explica por qué no?
- ¿Puede hacer todo lo que hacía antes?

En la entrega se informa, en una tabla corta, cada diferencia que queda y su clasificación
(pérdida repuesta, cambio revertido, cambio con ganancia explicado, novedad).

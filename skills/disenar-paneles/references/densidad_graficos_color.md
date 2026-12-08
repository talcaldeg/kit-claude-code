# Densidad, gráfico según la pregunta y color

Detalle de las secciones 3 a 5 del SKILL.md de disenar-paneles. Se lee al construir o auditar los
visuales; el resumen que no se negocia queda en el SKILL.md.

## 1. Densidad: mucha información en poco espacio

La densidad se logra con **contexto por KPI**, no amontonando gráficos.

### Tarjeta KPI (anatomía)

```
Ventas netas · MUSD · sep-2026            <- rótulo corto + unidad + período
518                                       <- valor: lo más grande, abreviado
▼ 8 % vs meta (-45)  ▲ 3 % vs año ant.    <- brecha: color + flecha + signo
▁▂▃▅▄▆▅▇                                  <- sparkline 12 períodos, sin ejes
```

- La jerarquía por tamaño es valor, luego brecha y luego tendencia.
- **El color va en la brecha, nunca en el valor.** Siempre se acompaña de flecha o signo, porque
  el estado no puede depender solo del color.
- El fondo de la tarjeta se tiñe solo en estado de alerta.
- No van métricas de vanidad (las que solo suben), cifras sin meta ni base, ni decimales que no
  cambian una decisión. Si un cambio de 20 % no movería ninguna decisión, el KPI sobra.

### Micrográficos (de más a menos usado)

| Recurso | Cuándo | Reglas |
|---|---|---|
| **Bullet graph** (reemplaza al gauge) | Real contra meta, varios KPI apilados | Barra principal oscura de 1/3 del alto; meta como línea perpendicular; 2 a 5 rangos de fondo en un solo tono (por ejemplo, 40, 25 y 10 % de gris, el más oscuro para lo malo); se invierte si menos es mejor. Una fila de 20 a 30 px por KPI, así que caben 8 a 12 en el espacio de un gauge. |
| **Sparkline** | Tendencia junto al número | Alto igual al del texto vecino. **Misma escala mínima y máxima si se comparan filas** (si no, un 5 % y un 50 % se ven iguales). Marcar solo el último punto, y opcionalmente el máximo y el mínimo. Solo en las filas que importan. |
| **Small multiples** | Comparar la misma métrica entre centros, regiones o productos | Mismos ejes y escala en todos, como condición de validez. Se ordenan por el valor que importa, no alfabéticamente. Reemplazan al gráfico de 8 líneas enredadas. |
| **Tabla con formato condicional** | El número exacto sigue siendo lo principal | El color va en una sola columna con sentido (la brecha). Escala secuencial para magnitud y divergente solo si hay un punto medio real (cero o meta). |
| **Data bars en tabla** | Magnitud relativa actual | Un solo esquema por tabla: barras **o** íconos, no ambos. |
| **Waterfall (puente) de varianza** | Explicar de dónde sale la brecha | Base, contribuciones ordenadas y total. El mayor contribuyente alimenta el título de acción. |
| **Dot plot / slope chart** | Muchas categorías parecidas, o antes contra después | El dot plot no necesita partir en cero, a diferencia de la barra. |

### Notación IBCS (barata y potente)

- **Escenarios por relleno, no por color:** sólido oscuro es real (AC), gris claro es período
  anterior (PY), contorno sin relleno es plan o presupuesto (PL/BU) y rayado es pronóstico (FC).
- **Rojo y verde se reservan para varianzas**, y "favorable" depende de la medida (más costo es
  rojo aunque el número sea positivo).
- La varianza absoluta va en barras y la relativa en "pins" (línea con punto), en niveles bajo el gráfico de valores.
- El tiempo va en el eje horizontal; las comparaciones estructurales (centros, productos), en barras horizontales.
- Las medidas iguales llevan la misma escala en toda la página.

### Texto y números

- **El título dice la conclusión**, no el nombre de la tabla. Las anotaciones explican el porqué
  en el punto ("cierre de planta en marzo").
- Narrativa automática por plantilla: "{medida} {x} % {sobre/bajo} meta, principalmente por
  {mayor contribuyente}". El contribuyente sale de la misma tabla de varianzas.
- **Precisión justa:** 3,8 M y no 3.848.305,93. Los decimales van según si cambian una decisión,
  siempre los mismos dentro de una columna.
- Números alineados a la derecha, con cifras tabulares. La unidad va en el título o el
  encabezado, no en cada celda.
- **Etiquetado directo** (al final de la línea, junto a la barra) en vez de leyenda. Si los
  valores están sobre las barras, se quita el eje Y; también se quitan las grillas pesadas y los
  bordes (razón datos-tinta).
- Sin siglas ni jerga en los títulos ("Ventas año actual USD", no "CY Totals"), salvo la notación IBCS ya explicada.

## 2. Gráfico según la pregunta

| Pregunta | Gráfico |
|---|---|
| Comparar categorías | Barras horizontales ordenadas, desde cero |
| Real contra meta | Bullet graph |
| Tendencia | Línea (columnas si son pocos períodos); sparkline en tablas |
| Varianza contra plan | Barras o pins de diferencia (expresar la diferencia directamente, no obligar a restar) |
| Composición | Barra apilada con pocas partes o barras ordenadas; torta solo con 2 o 3 partes |
| Distribución | Histograma, box plot o strip plot, nunca el promedio solo |
| Relación | Dispersión |
| Valores exactos | Tabla |

**Evitar:** gauges y velocímetros, 3D, tortas con más de 3 partes, doble eje (mejor índice base
100 o dos gráficos apilados con el mismo eje de tiempo), barras con eje truncado, colores
distintos por barra sin significado, variedad de tipos de gráfico por variedad, semáforos de
fantasía y decoración que imita un tablero de auto.

## 3. Color

- **Gris por defecto y un color de acento** para lo que exige acción. Si todo resalta, nada resalta.
- Color distinto solo cuando hay diferencia de significado. Para valores ordenados, un solo tono
  que varía en intensidad.
- Tres usos legítimos: resaltar, agrupar y codificar un valor.
- **Daltonismo** (10 % de los hombres): rojo y verde nunca solos; mejor azul y naranja, y siempre
  con redundancia de signo, flecha, ícono o posición. Hay que evitar juntas las combinaciones
  verde-rojo, verde-café, azul-morado y verde-gris.
- Contraste de texto de 4,5:1 o más, en modo claro y en oscuro (una paleta propia, no invertida).
- Conviene validar la paleta con una herramienta de contraste y de simulación de daltonismo antes
  de publicar; los colores de marca se usan como acento, no como paleta de datos.

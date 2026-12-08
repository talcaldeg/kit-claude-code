# Excel, Looker Studio y HTML

Etiquetas: [doc] documentación oficial leída; [blog] fuente de terceros, orientativa; [criterio] oficio sin fuente puntual. Investigación del 6-oct-2026.

## 5. Excel

Fuentes:
- https://support.microsoft.com/en-us/office/create-and-share-a-dashboard-with-excel-and-microsoft-groups-ad92a34d-38d0-4fdd-b8b1-58379aae746e **[doc]**
- https://support.microsoft.com/en-us/office/use-slicers-to-filter-data-249f966b-a9d5-4b0f-b31a-12651785d29d **[doc]**
- https://support.microsoft.com/en-us/office/create-a-pivottable-timeline-to-filter-dates-d3956083-01be-408c-906d-6fc99d9fadfa **[doc]**
- https://www.wickedsmartdata.com/articles/master-sparklines-slicers-and-timelines-for-interactive-excel-reports **[blog]**
- https://www.theknowledgeacademy.com/blog/how-to-create-a-dashboard-in-excel/ **[blog]**

### Estructura
- Tres hojas: Datos (tabla Excel o consulta Power Query, sin formato decorativo), Cálculos (tablas dinámicas o fórmulas) y Panel (solo presentación). Panel sin celdas con datos crudos.
- Datos como Tabla de Excel (Ctrl+T) con nombre; las tablas dinámicas y fórmulas se actualizan al crecer. Mejor aún, Power Query para la carga y el modelo de datos para varias tablas.
- Una tabla dinámica maestra copiada para las demás, con la misma fuente de datos.

### Segmentadores y escala de tiempo
- **[doc]** Un segmentador solo queda conectado a la tabla dinámica con la que se creó: en cada segmentador, Informe de conexiones y marcar todas las tablas dinámicas del panel. Lo mismo para una escala de tiempo (requiere la misma fuente de datos).
- **[blog]** Entre 3 y 5 segmentadores; con 12 el usuario se paraliza. Poner un botón o instrucción de "borrar filtros" visible. Alinear y dimensionar los segmentadores por columnas.
- Mostrar el filtro activo en el título (fórmula que lee el segmentador) para que una captura de pantalla no engañe.

### Sparklines y formato condicional
- **[blog]** Error frecuente: dejar la escala del eje independiente por cada sparkline; hacer el comparativo sin sentido. Fijar mínimo y máximo iguales para todo el grupo. Marcar primer, último, máximo y mínimo con moderación.
- **[blog]** Formato condicional para excepciones, no para decorar: un solo esquema de colores (barras de datos o conjunto de iconos, no ambos), reglas con referencia a celdas de umbral (no números pegados en la regla), colores aptos para daltónicos, y rango de aplicación limitado (no columnas completas).
- Gráficos compactos: barras horizontales ordenadas para rankings, líneas para tendencia, sin 3D, sin leyenda si hay una sola serie, sin líneas de cuadrícula densas, con rótulos directos. Un gráfico por mensaje.
- Ocultar encabezados de fila y columna, líneas de cuadrícula y la cinta en la hoja Panel; proteger la hoja y bloquear las celdas de cálculo; definir el área de impresión (una página).

### Errores comunes
- Demasiado detalle y gráficos que dicen poco: circulares para tendencia, efectos 3D, números crudos sin contexto (sin meta, sin período anterior), formato inconsistente.
- Valores pegados a mano ("hardcode") en fórmulas o reglas; referencias a otros libros que se rompen; tablas dinámicas sin actualizar al abrir (activar "Actualizar al abrir el archivo").
- Cálculos entre hojas sin documentar; nadie sabe de dónde viene un número.
- Fecha de actualización ausente.
- Distribución por correo de copias: versiones paralelas. Preferir un único archivo en OneDrive o SharePoint, o una conexión Analizar en Excel al modelo de Power BI (PivotTables conectadas a un modelo único, con medidas explícitas).

## 6. Looker Studio

Fuentes:
- https://docs.cloud.google.com/looker/docs/studio/improve-looker-studio-performance **[doc]**
- https://support.google.com/looker-studio/answer/9019969 (extraer datos para mayor velocidad) **[doc, vía resumen de búsqueda]**
- https://lookercourses.com/looker-studio-best-practices-checklis/ **[blog]**
- https://brights.io/blog/looker-studio-dashboard-tips **[blog]**
- https://www.6thman.digital/articles/faster-looker-studio-dashboards **[blog]**

### Rendimiento
- **[doc]** Usar fuentes de datos extraídas (instantánea estática; límite de 100 MB y 750.000 filas) para informes que no requieren datos en tiempo real, con actualización programada; elegir solo los campos necesarios y aplicar filtros y rango de fechas al extraer.
- **[doc]** Ajustar la "frescura de datos" (caché) según la necesidad real. Cada gráfico lanza una consulta a la fuente: el rendimiento depende de ella.
- **[doc]** Con BigQuery: activar BI Engine, particionar y agrupar (clustering) las tablas, reemplazar vistas complejas por vistas materializadas o consultas programadas, monitorear cuota y uso de slots.
- **[blog]** Preferir conectores nativos (BigQuery, GA, Ads); minimizar combinaciones de datos (blends) y campos calculados complejos; no más de unos 4 resultados combinados por tablero; llevar los cálculos a la fuente (SQL, vista).
- **[doc]** Filtros: a nivel de gráfico, control, página o informe; los de informe solo aplican a componentes con la fuente de datos por defecto (los de otra fuente necesitan su propio filtro).

### Diseño
- **[blog]** 6 a 8 componentes por pantalla; más de unos 15 gráficos por página ralentizan notablemente. Detalle adicional, en otra página o con drill-down.
- Marco de página fijo (tamaño de lienzo), cuadrícula, tema propio de colores y fuentes; controles (filtros de fecha y dimensión) arriba y consistentes; título con la pregunta.
- Nombres de campos y formatos limpios en la fuente (Looker Studio hereda lo que viene mal).
- Definir quién ve el informe (visor o editor) y credenciales de la fuente: de propietario o de espectador; con credencial del propietario la caché se comparte y es más rápida, pero cuidar los datos sensibles.
- **[blog]** Revisar uso con los análisis incorporados y cerrar con prueba de usuario.

### Errores
- Fuente en vivo contra una hoja de cálculo grande; muchos blends; filtros por defecto ausentes (todo el histórico); gráficos de tabla sin límite de filas; fecha de actualización no visible.

## 7. Paneles HTML propios

Fuentes:
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Realizing_common_layouts_using_grids **[doc]**
- https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme **[doc]**
- Buenas prácticas propias: favicon incrustado, modo oscuro propio y una guardia (script de revisión) que valide el archivo generado.

### Layout y responsive
- **[doc]** Rejilla auto-ajustable sin media queries: `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px;` para tarjetas de KPI. Para páginas con zonas fijas, `grid-template-areas` (encabezado, filtros, KPIs, gráficos, detalle) y redefinir las áreas en una media query.
- **[doc]** `grid-auto-flow: dense` rellena huecos con tarjetas de tamaños distintos, pero reordena visualmente sin cambiar el DOM: problema de accesibilidad (orden de tabulación y lectores). Evitarlo o probar con teclado.
- **[doc]** Móvil primero: una columna (`grid-column: 1 / -1`) y subir a 2 o 3 columnas con `@media (width >= 700px)`.
- **[criterio]** Tablas anchas dentro de un contenedor con `overflow-x: auto` (no scroll de página). Gutter de 16 px. Meta viewport. Sin tamaños fijos en px para el contenedor principal. Gráficos SVG con `viewBox` y ancho 100 %.
- **[criterio]** Imprimir: hoja `@media print` con una columna, sin sombras y fondo claro.

### Modo oscuro
- **[doc]** `:root { color-scheme: light dark; }` y paleta por variables CSS; `@media (prefers-color-scheme: dark)` redefine las variables. Función `light-dark(claro, oscuro)` para forma compacta. `<meta name="color-scheme" content="light dark">` evita destello al cargar.
- **[criterio]** Paleta propia de la marca para cada modo (no invertir): en oscuro bajar saturación, evitar blanco puro (usar gris muy claro sobre fondo gris muy oscuro), mantener contraste 4,5:1 y revisar semáforos en ambos modos. Probar en oscuro y claro antes de entregar.

### Densidad y jerarquía
- **[criterio]** Cifras en tipografía tabular (`font-variant-numeric: tabular-nums`), alineadas a la derecha, con unidad en el encabezado y no en cada celda; KPI grande con variación y meta pequeñas al lado; máximo 5 a 7 tarjetas de KPI; tablas con encabezado fijo (`position: sticky`), filas de altura constante y "zebra" suave.
- **[criterio]** Filtros arriba, visibles, con estado activo claro y botón "Limpiar"; recordar el último filtro (localStorage con try/catch); mostrar "Datos al: fecha y hora" y la fuente en el pie.
- **[criterio]** Accesibilidad: HTML semántico (`header`, `main`, `section`, `table` con `caption`), `aria-label` en gráficos, foco visible, no depender solo del color.
- **[criterio]** Datos: generar el HTML con un script que lea del origen y estampe fecha; evitar números escritos a mano en el HTML. Favicon incrustado y un script de revisión del archivo generado al terminar.

## 8. Errores frecuentes en paneles corporativos

Síntesis de las fuentes de las secciones anteriores y de resultados de búsqueda (https://maqsoftware.com/insights/power-bi-best-practices/ y https://www.numerro.io/guides/the-complete-guide-to-designing-power-bi-reports, ambos **[blog]**, no leídos completos):

1. Querer responder todas las preguntas en una sola página (sobrecarga y lentitud).
2. Mostrar datos sin contexto: sin meta, sin período anterior, sin umbral, sin unidad.
3. Elegir mal el gráfico (circulares para tendencia, 3D, doble eje, demasiadas categorías).
4. Color sin significado, o color como único canal (daltonismo, impresión en blanco y negro).
5. Tablas enormes sin filtro por defecto ni Top N.
6. KPI con definiciones distintas según quién los calcule; sin diccionario.
7. Sin dueño, sin contacto, sin fecha de actualización: nadie sabe si confiar.
8. Modelo plano o duplicado por informe (muchos modelos, pocos informes).
9. Medidas escritas en cada visual o columnas calculadas pesadas en vez de medidas en el modelo.
10. Filtros y slicers inconsistentes entre páginas; interacciones cruzadas no revisadas.
11. Información esencial escondida en tooltips o marcadores (no accesible por teclado ni lector de pantalla).
12. No probar con el usuario real ni en el dispositivo real (móvil, proyector de sala).
13. No medir uso: paneles zombis que siguen refrescándose.
14. Copias por correo (versiones paralelas de la verdad).

## 9. Checklist de revisión antes de publicar

Úselo como lista de verificación; cada punto debe poder responderse con sí o no.

### Propósito y contenido
- [ ] Está escrita la decisión que apoya el panel, quién la toma y cada cuánto.
- [ ] Cada página responde una sola pregunta y su título lo dice.
- [ ] Cada KPI tiene definición, fórmula, fuente, unidad, meta o umbral y responsable (diccionario enlazado).
- [ ] Cada número tiene contexto (meta, período anterior o tendencia).
- [ ] Se validaron las cifras contra la fuente de verdad (misma cifra que el sistema, no que un correo).
- [ ] Se probó con al menos 3 a 5 usuarios reales con una tarea concreta.

### Diseño
- [ ] Tamaño de lienzo único y cuadrícula; lo importante arriba a la izquierda.
- [ ] Tema corporativo aplicado (sin colores sueltos); fuentes y tamaños consistentes.
- [ ] Máximo razonable de visuales por página; detalle movido a drill-through o tooltip.
- [ ] Tipo de gráfico adecuado al mensaje; sin 3D; ejes con inicio honesto.
- [ ] Slicers en la misma posición en todas las páginas; botón de limpiar filtros.
- [ ] Vista móvil o de proyector revisada si corresponde.

### Rendimiento
- [ ] Analizador de rendimiento revisado; ningún visual con tiempo atípico.
- [ ] Modelo en estrella, tabla de fechas, medidas explícitas; sin columnas innecesarias.
- [ ] Tablas con Top N o filtro por defecto; sin tabla con todo el histórico.
- [ ] Looker Studio: fuentes extraídas o con caché ajustada; sin blends innecesarios.
- [ ] Excel: libro sin vínculos externos rotos; actualización al abrir.

### Accesibilidad
- [ ] Texto alternativo en visuales no decorativos; formas decorativas fuera de la tabulación.
- [ ] Orden de tabulación coherente con la lectura.
- [ ] Contraste de texto 4,5:1 o más; no se usa solo el color (iconos, texto o marcadores).
- [ ] Prueba con teclado de la navegación (marcadores, botones).
- [ ] Nada esencial vive solo en un tooltip.

### Gobernanza
- [ ] Pie con dueño y contacto; fecha y hora de última actualización visible.
- [ ] Área de trabajo y permisos definidos; RLS probado si aplica.
- [ ] Modelo compartido o certificado cuando corresponda; sin copia local paralela.
- [ ] Registro de cambios y plan de revisión (por ejemplo, a los 30 días con métricas de uso y trimestral después).
- [ ] Plan de traspaso si el dueño cambia.

### Paneles HTML (adicional)
- [ ] Favicon de la marca incrustado.
- [ ] Modo oscuro propio probado en oscuro y en claro.
- [ ] Toda sección «Detalle» o tabla de detalle con su botón «Descargar en Excel», que baja lo que está a la vista (mismo rango, filtros y orden) como `.xlsx` real, con fechas y montos como números.
- [ ] Sin scroll horizontal de página en móvil; 16 px de margen lateral.
- [ ] Revisión automática (ortografía, favicon, modo oscuro) pasada sobre el archivo generado.

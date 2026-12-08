# Power BI

Etiquetas: [doc] documentación oficial leída; [blog] fuente de terceros, orientativa; [criterio] oficio sin fuente puntual. Investigación del 6-oct-2026.

## 1. Power BI: diseño del informe

Fuentes:
- https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-report-display-settings
- https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes
- https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports
- https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization

### Lienzo y layout
- **[doc]** El lienzo por defecto es 16:9. Tamaños disponibles: 1280x720 (HD), 1920x1080, 2560x1440, 3840x2160; también 4:3, Carta, Tooltip y personalizado. En versiones recientes, las páginas nuevas parten en 1920x1080 y la primera página conserva 1280x720. Fijar un tamaño único para todas las páginas y no mezclar.
- **[doc]** "Vista de página": Ajustar a página (defecto), ajustar a ancho, tamaño real. Para diseñar tooltips, usar siempre tamaño real.
- **[doc]** Activar cuadrícula y "Ajustar a cuadrícula"; bloquear objetos cuando el diseño esté cerrado. El panel Selección lista y oculta objetos.
- **[doc]** El tamaño de página por defecto de páginas nuevas se puede fijar en el tema JSON.
- **[criterio]** Regla de lectura: lo más importante arriba a la izquierda (lectura en Z/F); KPIs arriba, tendencia al medio, detalle abajo; una pregunta de negocio por página. Margen y espaciado constantes (múltiplos de 8 px).
- **[blog]** Heurística de 6 a 10 visuales por página; más de eso aumenta la carga y dispersa la atención.

### Temas JSON
- **[doc]** Un tema personalizado se apila sobre el tema base y define colores de datos, fondo, texto, estilos por tipo de visual, bordes, relleno, tipografía de títulos y tamaño de página por defecto. Se exporta con "Descargar tema" y se reimporta en otros informes.
- **[doc]** Elegir siempre colores del tema (no "más colores"): al cambiar el tema los visuales se actualizan solos. "Restablecer a predeterminado" devuelve el visual al tema, pero también borra formato condicional y elementos ligados a datos: usarlo con cuidado.
- **[doc]** Importar o aplicar un tema integrado borra personalizaciones previas del informe. Probar en copia.
- **[doc]** Los colores se asignan por orden de aparición en la serie: el mismo valor puede tener colores distintos entre visuales si el orden cambia. Fijar el color de miembros críticos (p. ej. un centro, un cliente) en el visual.
- **[doc]** Hay temas Oscuro y Oscuro suave; Microsoft recomienda volver al tema claro antes de publicar (decisión de marca: el modo claro es el estándar corporativo).
- **[doc]** Los nombres de color del tema (`good`, `bad`, `neutral`) se pueden devolver desde una medida DAX para formato condicional por "valor de campo": el semáforo cambia solo con el tema.
- Plantilla de partida: repositorio comunitario de temas https://github.com/mattrudy/PowerBI-ThemeTemplates

### Interacción: tooltips, drill-through, marcadores
- **Tooltips de página** (https://learn.microsoft.com/en-us/power-bi/guidance/report-page-tooltips y https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-tooltips)
  - **[doc]** Tamaño pequeño (plantilla Tooltip: 320x240 px). Siempre ocultar la página. Mismo estilo que el informe. Quitar los filtros de prueba antes de publicar.
  - **[doc]** No son interactivos (sin slicers, sin scroll, sin botones). Si el usuario debe interactuar, usar drill-through.
  - **[doc]** Los lectores de pantalla no leen el contenido del tooltip: no poner ahí información esencial. No funcionan en dashboards ni con Python/R.
  - **[doc]** Úselos para "otra perspectiva", "más detalle" o "ayuda" (icono de encabezado con definiciones de KPI).
- **Drill-through** (https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-drillthrough)
  - **[doc]** Página de detalle por entidad (cliente, centro, OP) con el campo en el pozo de drill-through; Power BI agrega el botón Atrás. Nombre de página descriptivo. El campo no debe estar agregado en el visual de origen.
  - **[doc]** Se puede poner un botón de drill-through con formato condicional (visible solo con contexto). Cross-report requiere mismo workspace, mismos nombres y tipos de campo, y activarlo en el informe destino.
  - **[doc]** Los parámetros de campo no sirven como campo vinculado de drill-through ni de tooltip: usar los campos individuales.
- **Marcadores** (https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks)
  - **[doc]** Guardan página, filtros, slicers, selección, orden, nivel de drill y visibilidad de objetos. Opciones Datos / Pantalla / Página actual / Visuales seleccionados.
  - **[doc]** Para alternar vistas (p. ej. tabla/gráfico), desmarcar "Datos" para no reiniciar los filtros del usuario. Si se cambia la visibilidad en Selección, hay que "Actualizar" el marcador. Agregar un slicer a una página con marcadores lo limpia.
  - **[doc]** Un marcador no restituye la posición de los visuales, solo su estado. Se pueden agrupar y usar un navegador de marcadores.
  - **[doc]** Accesibilidad: si la navegación usa marcadores, probarla solo con teclado.

### Visuales específicos
- **KPI** (https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-kpi): requiere medida base, objetivo y umbral; hay que ordenar el eje de tendencia antes de convertir a KPI (después no hay opción de orden); definir "alto es bueno" o "bajo es bueno" (dirección). Sin metas en el modelo, agregar una tabla de metas.
- **Segmentación en múltiplos pequeños** (https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-small-multiples): barras, columnas, líneas y áreas; ejes sincronizados; cuadrícula hasta 6x6; no admite zoom ni líneas de tendencia. Reemplaza varios gráficos casi idénticos por uno.
- **Narrativa inteligente** (https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-smart-narrative): modo personalizado con valores dinámicos (hasta 4 resúmenes por visual y 16 por página); se actualiza con el filtrado cruzado; no funciona con tablas, matrices ni visuales personalizados; no se puede anclar a dashboards. El icono de "narrativa" en el encabezado ayuda a accesibilidad.
- **Parámetros de campo** (https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters): el usuario cambia medida o dimensión desde un slicer. Un solo visual reemplaza varios. Límites: requiere medidas explícitas, no soporta Q&A ni visuales de IA, y seleccionar nada equivale a seleccionar todo.
- **Formato condicional** (https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-conditional-table-formatting): escala de color, reglas, valor de campo, barras de datos, iconos. Con porcentajes, escribir reglas como decimales (0,25) con formato Número, no Porcentaje. Usar DIVIDE() para evitar NaN que rompen gradientes. El texto no se colorea por valor directamente: crear una medida de color. Para imprimir, activar "gráficos de fondo".
- **Diseño móvil** (https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-create-mobile-optimized-report-mobile-layout-view): solo se ve en la app móvil (no en navegador). "Autocrear" lee de izquierda a derecha y de arriba hacia abajo; funciona mal con barras de navegación verticales, imágenes de fondo y muchas capas. Las selecciones de slicer del diseño móvil no se conservan al cambiar de diseño.

### Reglas accionables (Power BI diseño)
1. Una página = una decisión. Título de página en forma de pregunta o conclusión, no de tabla fuente.
2. Fijar tema corporativo JSON desde el día 1; prohibido colorear "a mano" fuera de la paleta.
3. Mismo tamaño de fuente en todos los títulos de visual, etiquetas y ejes; slicers en la misma posición en todas las páginas.
4. Detalle al drill-through o tooltip, no a la página principal.
5. Sin gráficos 3D, sin circulares con más de 5 categorías, sin doble eje salvo causa fuerte **[criterio]**.
6. Mostrar fecha de última actualización visible en cada página (ver sección de gobernanza).

## 2. Power BI: rendimiento y modelo

Fuentes:
- https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization
- https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer
- https://www.sqlbi.com/articles/optimizing-nested-iterators-in-dax/
- https://www.sqlbi.com/articles/optimizing-duplicated-dax-expressions-using-variables/
- https://www.sqlbi.com/articles/optimizing-if-and-switch-expressions-using-variables/
- https://www.sqlbi.com/articles/power-bi-star-schema-or-single-table/
- https://www.sqlbi.com/articles/the-importance-of-star-schemas-in-power-bi/

### Modelo
- **[doc]** Esquema en estrella: tablas de dimensión (filtrar y agrupar) y tablas de hechos (resumir). Relaciones uno a muchos; no mezclar tipos de tabla (excepción: dimensión degenerada, como el número de orden en el hecho). Granularidad consistente en cada tabla de hechos.
- **[doc]** Preferir una tabla de dimensión denormalizada (copo de nieve aplanado) a varias tablas encadenadas: menos tablas, filtros más cortos, jerarquías posibles.
- **[doc]** Dimensiones con rol (fecha de pedido, de embarque, de entrega): una relación activa y el resto inactivas con USERELATIONSHIP, o una tabla de fecha por rol (más simple para el usuario; renombrar columnas: "Año Embarque").
- **[doc]** Muchos a muchos entre dimensiones: tabla puente (hecho sin medidas).
- **[doc]** Crear medidas explícitas (también para sumas simples) cuando se use Analizar en Excel (MDX), informes paginados o se quiera impedir agregaciones sin sentido (p. ej. sumar precio unitario). Ocultar la columna origen.
- **[doc]** Nombres descriptivos, descripciones, formatos, jerarquías y ocultar claves de relación; esto es "UX del modelo" y evita errores de otros autores.
- **[doc]** Transformaciones pesadas en Power Query o, mejor, en el almacén de datos aguas arriba (por ejemplo, vistas SQL), no en DAX.
- **[blog/SQLBI]** SQLBI: la estrella es siempre la mejor opción; una tabla plana gana solo en consultas triviales y se vuelve mucho más lenta y unas 3 veces más grande al crecer la complejidad. DAX está optimizado para estrellas.

### Informe
- **[doc]** Aplicar los filtros más restrictivos posibles; una tabla sin filtrar de más de 100 millones de filas es el error clásico. Usar filtro "N superiores" con un tope holgado (p. ej. 10.000) para no cambiar la experiencia y bajar memoria.
- **[doc]** Limitar visuales por página a lo necesario. Detalle adicional, a drill-through y tooltips de página. Evaluar rendimiento de visuales personalizados uno por uno.
- **[doc]** Dashboards (del servicio) usan caché de mosaicos: buena "primera línea" para consulta rápida. Con RLS dinámico, la caché es por usuario (más costo).
- **[doc]** Monitoreo: Analizador de rendimiento (Optimizar > Analizador de rendimiento). Mide por visual: consulta DAX, DirectQuery, visualización y "otros". Copiar la consulta y correrla en la vista de consultas DAX. Exportar el JSON. Probar con "actualizar visuales" y cambiando slicers.
- **[blog]** Heurística de 8 a 10 visuales por página; una sola tabla grande por página.

### DAX (SQLBI)
- Usar variables (VAR) para no evaluar dos veces la misma expresión; dentro de IF/SWITCH, declarar la variable dentro de la rama para conservar la evaluación perezosa.
- Evitar iteradores anidados cuya cardinalidad combinada sea grande; solo el iterador más interno se delega al motor de almacenamiento. Reducir la cardinalidad de los iteradores que invocan medidas.
- Medidas simples y reutilizables (medidas base, luego derivadas); tabla de fechas marcada; evitar columnas calculadas pesadas.
- Verificar con el Analizador de rendimiento antes y después de cada cambio.

### Reglas accionables (rendimiento)
1. Medir antes de optimizar: grabar en el Analizador y anotar los ms de cada visual.
2. Modo Import por defecto; DirectQuery solo si hay requisito real de frescura.
3. Estrella + tabla de fechas + medidas explícitas con descripción.
4. Máximo una tabla o matriz grande por página, con Top N y filtros por defecto (mes actual, no todo el histórico).
5. Quitar columnas no usadas del modelo; cardinalidad alta (IDs, timestamps) fuera si no se usa.

## 3. Power BI: accesibilidad

Fuente: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports **[doc]**

- Texto alternativo en todo objeto no decorativo (límite de 250 caracteres); describir el hallazgo o función, no repetir título y tipo (el lector de pantalla ya los lee). Se puede hacer dinámico con formato condicional y una medida DAX.
- Orden de tabulación: Vista > Selección > Orden de tabulación; que siga el orden visual de lectura. Quitar de la tabulación las formas e imágenes decorativas.
- Contraste de texto contra fondo de al menos 4,5:1 (WCAG 2.1, 1.4.3). Herramientas: Color Contrast Analyzer, WebAIM, Coblis (simulador de daltonismo).
- No usar solo el color para transmitir información: marcadores con forma distinta en líneas y dispersión, texto o iconos de apoyo.
- Combinaciones a evitar juntas: verde-rojo, verde-café, azul-morado, verde-azul, verde claro-amarillo, azul-gris, verde-gris, verde-negro. Esto importa para semáforos: acompañar con icono o texto.
- Títulos sin siglas ni jerga ("Ventas año actual USD", no "CY Totals").
- Ordenar cada visual a propósito: la tabla "Mostrar datos" accesible respeta ese orden.
- Prueba del entrecerrar los ojos (squint test): si lo que más llama la atención son las etiquetas y no los datos, apagarlas.
- No usar video ni audio con autoplay; el Play Axis no debe correr solo.
- Consistencia: misma fuente, colores y posición de slicers entre páginas.

## 4. Procesos de diseño y gobernanza (aplica a todas las herramientas)

Fuentes:
- https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports (sección "Understand what your audience wants") **[doc]**
- https://learn.microsoft.com/en-us/power-bi/guidance/fabric-adoption-roadmap-content-ownership-and-management **[doc]**
- https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-modern-usage-metrics **[doc]**
- https://balsamiq.com/learn/articles/usability-testing-wireframes/ y https://blog.uxtweak.com/wireframe-testing/ **[blog]**

### Proceso (adaptado; los pasos 1, 3 y 6 tienen respaldo oficial en Microsoft; el resto es práctica de UX y criterio)
1. **Entrevista con los usuarios** antes de colocar un solo visual. Microsoft lo pide explícitamente: hablar con consumidores para saber qué información quieren y cómo la quieren ver. Preguntas:
   - ¿Qué decisión toma con este número? ¿Cada cuánto (diaria, semanal, mensual)?
   - ¿Qué hace si el número sale mal? (define umbrales y alertas)
   - ¿Qué número usa hoy y de dónde sale? (planilla, correo, sistema)
   - ¿Quién más lo mira? ¿Desde qué dispositivo?
   - ¿Qué pregunta le gustaría poder responder y hoy no puede?
   - ¿Qué dejaría de mirar si existiera este panel?
2. **Definir la lista de KPI** con nombre, fórmula, fuente, unidad, periodicidad, responsable y umbral. Sin esto no se dibuja nada **[criterio]**.
3. **Boceto en papel o wireframe** (baja fidelidad): se prueban con usuarios antes de construir; encontrar el problema en papel es mucho más barato. Con unas 5 personas se detectan los problemas mayores (Nielsen, citado en las fuentes de wireframe testing) y es mejor repartir más usuarios en varias rondas cortas que en una sola larga **[blog]**.
4. **Prototipo** con datos reales (aunque sea una muestra) y el tema corporativo.
5. **Prueba con usuario**: darle una tarea ("encuentre qué OP está atrasada") y observar sin ayudar; medir tiempo y errores.
6. **Iterar** y volver a probar. Microsoft: mostrar un borrador a un consumidor y recoger comentarios evita "una avalancha de solicitudes de cambio" después.
7. **Publicar y medir uso**: métricas de uso del informe (ver abajo) a los 30 días.
8. **Mantener**: revisión trimestral; retirar páginas que nadie abre.

### Métricas de uso (Power BI Service)
- Para ver las métricas hay que tener permiso de edición del informe (rol Colaborador o superior) y que el administrador las haya habilitado; requiere licencia Pro o PPU para ejecutarlas.
- Miden: vistas del informe, vistas de página, espectadores únicos, tendencia, ranking dentro de la organización, método de distribución, plataforma (web, móvil, incrustado), y tiempo de apertura típico (percentil 50).
- Limitaciones relevantes: solo 30 días de historia (exportar si se quiere más), actualización diaria con hasta 24 horas de desfase, las vistas de página dependen de telemetría del cliente (puede subcontar), las suscripciones por correo generan "vistas", no hay métricas de rendimiento para informes paginados, no funciona en "Mi área de trabajo".
- Uso: informe sin vistas en 30 a 60 días es candidato a retiro; páginas que nadie visita se eliminan; el tiempo de apertura alto motiva la optimización.
- Para uso histórico: conectar al modelo "Usage Metrics Report" desde Desktop o Analizar en Excel y guardar los datos en otro almacén.

### Gobernanza y propiedad
- **[doc]** Definir con claridad quién es dueño (técnico), quién es experto del negocio (SME), quién es steward de datos y quién es dueño del dominio. La claridad de propiedad define a quién preguntar, quién recibe feedback y soporte.
- **[doc]** Usar la lista de contactos del área de trabajo y de cada elemento; mantener entre 2 y 4 administradores del área de trabajo y auditarlos un par de veces al año.
- **[doc]** Incluir un pie de página uniforme en cada informe: quién lo produce y a quién contactar (imagen pequeña o texto). Ayuda también cuando se exporta. Una plantilla .pbit estandariza esto.
- **[doc]** Certificación para modelos y contenido empresarial (calidad validada, gestión de cambios, soporte formal, documentación completa); "promovido" para contenido de autoservicio.
- **[doc]** Separar modelo e informe (modelo compartido con conexión en vivo), y separar áreas de trabajo de datos y de informes. Alto cociente modelos/informes = señal de duplicación y desconfianza.
- **[doc]** Procedimiento de traspaso de propiedad documentado (cuando el dueño cambia de cargo o se va); una solución "de equipo" que se vuelve crítica debe pasar a un equipo con procesos.
- **[criterio]** Un dueño por panel, nombrado en el pie. Definiciones de KPI documentadas en un solo lugar (diccionario) y enlazadas desde el panel. Fecha y hora de última actualización visible. Registro de cambios (versión, fecha, qué cambió).

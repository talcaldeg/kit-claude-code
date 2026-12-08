---
name: disenar-paneles
description: Usar al diseñar, construir, rediseñar o auditar un panel (dashboard, tablero, Power BI, Excel, Looker Studio o HTML), o ante "¿qué KPI pongo?" o "¿está bien este panel?": qué mostrar, jerarquía, KPI, IBCS. NO aplica a un gráfico suelto ni a reportes Excel tabulares sin panel.
---

# Diseño de paneles

Síntesis de Few, Tufte, IBCS, Knaflic, Wexler, Shneiderman, NN/g y la documentación oficial de
Microsoft, Google y MDN. Las fuentes están en `references/fuentes.md`.

**Qué es un panel (Few):** la información más importante para lograr uno o más objetivos,
consolidada en **una sola pantalla** para monitorearla de un vistazo. No pretende ser
exhaustivo: avisa cuándo hay que actuar y sirve de puerta al detalle. Si la pregunta se responde
una sola vez, no corresponde un panel: basta un análisis o una lámina (Wexler).

## 1. Antes de dibujar: cinco preguntas

Sin estas respuestas no se pone un solo visual. Si no se tienen, se le preguntan a la persona
usuaria o se infieren del pedido y se declaran como supuesto.

1. **¿Qué decisión se toma con esto, quién la toma y cada cuánto?** Esto define el tipo de panel.
2. **¿Qué hace si el número sale mal?** De ahí salen los umbrales, las alertas y la meta.
3. **¿Qué número usa hoy y de dónde sale?** Es la fuente de verdad y la cifra contra la que se valida.
4. **¿Desde dónde lo mira?** Escritorio, proyector en reunión, celular, PDF por correo o pantalla fija en planta.
5. **¿Qué dejaría de mirar si existiera?** Si la respuesta es "nada", el panel compite en vez de reemplazar.

Después, el **diccionario de KPI**: nombre, fórmula, fuente, unidad, periodicidad, dirección
(alto es bueno o bajo es bueno), meta o umbral y responsable. Dos personas que calculan distinto
el mismo KPI matan la confianza en el panel.

### Tipo de panel

| Tipo | Audiencia y frecuencia | Diseño |
|---|---|---|
| Estratégico | Directorio, gerencia; mensual o trimestral | Pocos KPI contra meta y año anterior, tendencias largas, estático, una pantalla. Pasa la prueba de 5 segundos. |
| Operacional | Jefaturas, planta, comercial; diario o en tiempo real | Excepciones y alertas destacadas, sparklines y bullets, casi sin filtros. Si es pantalla fija, sin interacción. |
| Analítico | Analistas; exploración | Más densidad, filtros, drill-down, distribución y relación. |

Un panel tiene un tipo y una audiencia. El que mezcla vista gerencial con exploración no sirve a
nadie. Si piden ambos, son dos páginas.

## 2. Estructura de la pantalla

**Mantra de Shneiderman:** primero el panorama, luego zoom y filtro, y el detalle a pedido. El
esfuerzo de diseño va a la vista general, que es la que se ve casi siempre.

Esqueleto por defecto, de arriba hacia abajo:

1. **Título de acción**, que dice la conclusión ("Ventas 8 % bajo meta, arrastradas por Asia"),
   y bajo él el **rótulo técnico IBCS**: sujeto, medida, unidad y período ("Empresa X, ventas
   netas, MUSD, sep-2026"). Fecha de corte de los datos a la vista.
2. **Franja de 3 a 5 tarjetas KPI**, ordenadas por importancia, y la más importante arriba a la izquierda.
3. **Cuerpo:** el porqué de la brecha. Puede ser una tabla compacta con micrográficos, un
   waterfall de varianza o small multiples por centro o región.
4. **Detalle**, que va a tooltip, drill-through o pestaña y no a la pantalla principal.
5. **Pie:** dueño, contacto, fuente y "datos al <fecha y hora>".

Reglas:
- **Una pantalla sin scroll** para lo crítico, diseñada para la resolución más baja de los usuarios.
- Lo que se compara va lado a lado y con la misma escala, y lo relacionado va adyacente. No se
  fragmenta con un selector algo que hay que comparar (ver centros "de a uno" impide compararlos).
- **Grilla:** columnas y alturas consistentes, espaciado en múltiplos de 8 px. El espacio en
  blanco separa mejor que bordes o fondos (Gestalt, proximidad).
- **Cantidad:** entre 6 y 9 visuales por página en total. Es una heurística, no un límite: la
  cuenta que importa es la de densidad por KPI (Few muestra 7 KPI completos en una franja).
- **Ley de Hick:** pocos filtros (3 a 5), con valores por defecto sensatos (mes actual y no todo
  el histórico) y en la misma posición en todas las páginas, con botón visible para limpiarlos.
  El filtro activo se muestra en el título, para que una captura no engañe.
- Logo, navegación y adornos van chicos y atenuados. No ocupan el ángulo superior izquierdo.

**Prueba de 5 segundos:** se muestra el panel 5 segundos, se tapa y se pregunta "¿vamos bien?,
¿qué está mal?". Si no lo saben, falla la jerarquía. La **prueba de entrecerrar los ojos**
complementa: si lo que más resalta son rótulos, bordes o el logo y no los datos, se atenúan.

## 3. Densidad, gráfico y color (lo mínimo)

La densidad se logra con **contexto por KPI**, no amontonando gráficos. El detalle (anatomía de
la tarjeta, tabla de micrográficos, IBCS completo, gráfico según la pregunta y reglas de color)
está en `references/densidad_graficos_color.md`: se lee al construir o auditar los visuales.

- **Tarjeta KPI:** rótulo con unidad y período, valor grande y abreviado, brecha contra meta y
  año anterior, sparkline de 12 períodos. **El color va en la brecha, nunca en el valor**, y
  siempre con flecha o signo.
- **Real contra meta** en bullet graph, nunca en gauge. Comparar centros o regiones en small
  multiples, y sparklines comparables, siempre con la misma escala.
- **IBCS:** escenarios por relleno (real sólido, año anterior gris, plan en contorno, pronóstico
  rayado); rojo y verde solo para varianzas, según si la medida es favorable.
- **Texto:** el título dice la conclusión; precisión justa (3,8 M); números a la derecha;
  etiquetado directo en vez de leyenda.
- **Evitar:** gauges, 3D, tortas de más de 3 partes, doble eje y barras con eje truncado.
- **Color:** gris por defecto y un acento para lo que exige acción; nunca rojo y verde solos;
  contraste de 4,5:1 en claro y en oscuro.

## 4. Interacción y capas

- **Tooltip:** número exacto, definición del KPI u otra perspectiva. Nada esencial para decidir
  vive solo ahí (ni teclado ni lector de pantalla lo alcanzan).
- **Drill-through:** página de detalle por entidad (centro, cliente, pedido), con botón Atrás.
- **Pestañas o páginas:** separan preguntas distintas (resumen, por centro, detalle), nunca partes de la misma pregunta.
- Mostrar la definición del KPI con un ícono de ayuda, no con un párrafo en pantalla.

## 5. Confianza y gobernanza

Un panel en el que no se confía se deja de usar.

- Cifras validadas contra la fuente de verdad (el sistema, no un correo) antes de entregar.
- En el pie: dueño, contacto, fuente y **fecha y hora de actualización**.
- Diccionario de KPI en un solo lugar, enlazado desde el panel.
- Medir uso a los 30 días: la página que nadie abre se retira, y el panel sin vistas en 30 a 60
  días pasa a candidato a retiro (con las métricas de uso del servicio donde esté publicado).
- Un solo archivo publicado, no copias por correo (versiones paralelas de la verdad).

## 6. Proceso de trabajo

1. Cinco preguntas, tipo de panel y diccionario de KPI.
2. **Boceto de baja fidelidad** (ASCII, wireframe o papel) para validar la jerarquía antes de construir. Es donde corregir sale más barato.
3. Prototipo con datos reales y el tema de la marca.
4. Prueba con un usuario real: una tarea concreta ("encuentre qué centro está bajo meta"), observar sin ayudar. Unas 5 personas encuentran los problemas mayores, mejor en rondas cortas.
5. Iterar, publicar y medir uso a los 30 días; revisión trimestral.

## 7. Checklist de auditoría

Se usa al construir y al revisar un panel ajeno. Cada punto se responde con sí o no, y el informe
lista solo los "no", cada uno con su arreglo.

1. ¿Está escrita la decisión que apoya, quién la toma y cada cuánto? ¿Un tipo y una audiencia?
2. ¿Pasa la prueba de 5 segundos? ¿Lo principal está arriba a la izquierda y cabe en una pantalla?
3. ¿Cada KPI trae contexto (meta, año anterior, tendencia) y expresa la medida directamente?
4. ¿Los títulos dicen la conclusión? ¿Unidad, período y fecha de corte a la vista?
5. ¿Gris más un acento, con un estado que no depende solo del color y contraste de 4,5:1?
6. ¿Barras desde cero; sin gauges, 3D, tortas grandes ni doble eje?
7. ¿El mismo gráfico para lo mismo y la misma escala para lo comparable (sparklines incluidos)?
8. ¿Precisión justa, números abreviados y alineados a la derecha, etiquetado directo?
9. ¿Notación unificada (AC, PY, PL, FC) y rojo/verde solo para varianza?
10. ¿Se borró la tinta que no es dato?
11. ¿El detalle va detrás de un clic, con pocos filtros y defaults sensatos?
12. ¿Cifras validadas contra la fuente de verdad; dueño, fuente y fecha de actualización en el pie?
13. ¿Accesible (texto alternativo, orden de tabulación, nada esencial solo en tooltip)?
14. Lo de la herramienta: ver la referencia que corresponda.
15. Si el panel tiene una sección de detalle o una tabla de detalle: ¿ofrece un botón «Descargar
    en Excel» (o CSV) que baje lo que está a la vista? En HTML, ¿tiene modo oscuro propio probado
    en claro y oscuro y favicon incrustado? (Si el proyecto tiene reglas propias de entrega,
    se suman a este punto.)

## Referencias (leer solo la que aplica)

- `references/densidad_graficos_color.md`: anatomía de la tarjeta KPI, micrográficos (bullet,
  sparkline, small multiples, waterfall), notación IBCS, texto y números, gráfico según la
  pregunta y color.
- `references/power_bi.md`: lienzo, temas JSON, tooltips de página, drill-through, marcadores,
  KPI, small multiples, narrativa, parámetros de campo, formato condicional, móvil, rendimiento
  (estrella, DAX, Analizador) y accesibilidad.
- `references/excel_looker_html.md`: paneles en Excel (estructura de 3 hojas, segmentadores,
  sparklines), Looker Studio (extractos, caché, blends) y paneles HTML (grid, modo oscuro,
  densidad, reglas prácticas).
- `references/fuentes.md`: fuentes por tema y grado de confianza, para citar ante un tercero.

## Cuidado al citar

Las cifras de "5 a 9 KPI", "6 a 10 visuales" y los patrones de lectura F y Z son heurísticas de
blogs de UX, sin base experimental (NN/g advierte que el patrón F no es universal). Sirven para
diseñar; no se presentan a un tercero como norma. Lo que sí está respaldado en fuente primaria
son los 13 errores y el bullet graph de Few, la notación de escenarios IBCS y la documentación de
Microsoft.

---
name: escribir-como-humano
description: Usar cuando pidan o se vaya a entregar un documento largo (Word, PPT, PDF, informe, propuesta, minuta, traspaso, hoja de ruta, política) y deba sonar escrito por una persona y no por una IA; pasada final antes de dar por terminado un entregable de más de un par de párrafos. NO aplica a código, SQL, configuración ni mensajes cortos de chat.
---

# Escribir como humano

Objetivo: que el documento se lea como si lo hubiera escrito una persona, no un modelo. No es
sobre "engañar" un detector; es sobre que el texto tenga la textura irregular, específica y
con opiniones de alguien que conoce el tema, en vez del barniz genérico y parejo que por
defecto produce un LLM.

Aplicar este checklist **como pasada final**, después de tener el contenido correcto. Nunca
antes: primero se resuelve qué decir, después cómo suena.

## Los "tells" más delatores (revisar en este orden)

Cada tell trae un antes y después. Los ejemplos muestran la corrección, no un texto para
copiar: el arreglo real depende de los datos que tenga el documento.

1. **Ritmo demasiado parejo.** Si todos los párrafos miden 3-4 líneas y todas las oraciones
   miden 15-20 palabras, se nota. Mezclar una oración de 4 palabras con una larga. Un párrafo
   de una sola línea después de uno largo es humano; la uniformidad es la señal.
   - Antes: "El proceso actual requiere ingresar los datos en tres planillas distintas. Esta
     situación genera demoras en la consolidación semanal. Además, aumenta la probabilidad de
     errores de digitación."
   - Después: "Hoy los mismos datos se ingresan en tres planillas. Eso atrasa el cierre de
     cada semana y, cuando una de las tres no cuadra, nadie sabe cuál es la buena."
2. **Listas de tres perfectamente simétricas.** "Esto permite X, mejora Y y facilita Z" con
   los tres ítems de largo parecido y la misma estructura gramatical es el patrón más
   reconocible de todos. Romper la simetría: dos ítems y uno más largo con matiz, o fundir la
   lista en prosa.
   - Antes: "La nueva vista permite reducir tiempos, mejorar la trazabilidad y facilitar la
     toma de decisiones."
   - Después: "La nueva vista ahorra el cruce manual de los lunes. También deja rastro de
     quién cambió cada pedido, que hoy se pierde cuando alguien corrige la planilla."
3. **Listas con viñetas donde no corresponde.** Un LLM convierte cualquier cosa en lista para
   verse "organizado". Una persona que redacta un informe o una minuta escribe la mayoría en
   prosa corrida y reserva la lista para cuando de verdad hay pasos o ítems paralelos.
   - Antes: "Contexto: • La planilla se actualiza a mano. • Se usa en la reunión del lunes.
     • Tiene errores frecuentes."
   - Después: "La planilla se actualiza a mano antes de la reunión del lunes, y casi todas las
     semanas llega con algún error."
4. **Frases puente genéricas.** "Es importante destacar que...", "Cabe mencionar que...",
   "En este sentido...", "Por otro lado...", "En conclusión...", "Vale la pena señalar...".
   Casi nunca aportan información: se borran y la oración mejora. Si hace falta conectar, usar
   la conexión real ("por eso", "aun así", "y ahí está el problema").
   - Antes: "Cabe mencionar que, en este sentido, el informe no considera los despachos de
     septiembre."
   - Después: "El informe no incluye los despachos de septiembre."
5. **Raya larga o media como acotación.** Es una de las marcas más reconocibles de un texto
   generado. Usar guion corto, y la acotación con coma, paréntesis o punto y aparte. Si el
   proyecto tiene una guardia ortográfica, que también las marque. (El ejemplo de abajo pone la
   raya como `[raya]` para no reproducirla.)
   - Antes: "El panel [raya] que hoy nadie abre [raya] se puede retirar."
   - Después: "El panel se puede retirar; hoy nadie lo abre."
6. **Balance forzado ("por un lado... por otro...").** Los documentos reales casi nunca son
   simétricos: alguien tiene una opinión, un dato pesa más que otro, hay una recomendación. Si
   el texto presenta dos caras con el mismo peso sin inclinarse, revisar si eso refleja lo que
   la persona piensa o es solo el reflejo neutro por defecto.
   - Antes: "Por un lado, Power BI ofrece mayor integración; por otro, el HTML es más
     flexible. Ambas alternativas presentan ventajas."
   - Después: "Recomiendo el HTML: se publica sin licencia y se cambia en una tarde. Power BI
     integra mejor, pero eso hoy no lo usa nadie."
7. **Cierres que resumen lo que ya se dijo.** "En resumen, este documento abordó..." al final
   de un informe corto sobra: el lector lo acaba de leer. Se corta, salvo que el documento sea
   largo (más de 3-4 páginas) y el resumen aporte navegación real. Si algo va al final, que
   sea el siguiente paso.
   - Antes: "En resumen, este informe revisó el estado de las planillas, sus problemas y las
     alternativas de mejora."
   - Después: "Para seguir, falta que Finanzas confirme qué planilla queda como oficial."
8. **Vocabulario "elevado" por defecto.** "Robusto", "fundamental", "clave", "crucial",
   "sinérgico", "holístico", "aprovechar" (leverage), "potenciar" cuando la palabra simple
   ("importante", "usar", "mejorar") dice lo mismo. Reservar la palabra grande para cuando
   pesa.
   - Antes: "Es fundamental potenciar una solución robusta que permita aprovechar los datos."
   - Después: "Conviene que los datos salgan de un solo lugar."
9. **Especificidad ausente.** Los tells anteriores se notan más cuando el contenido es
   genérico. Un dato concreto (una cifra real, un nombre, una fecha, una excepción conocida)
   hace más por sonar humano que cualquier ajuste de forma. La cifra tiene que venir de la
   fuente; si no hay, se deja la frase general antes que inventar.
   - Antes: "Esto mejora la eficiencia del proceso."
   - Después: "El cierre semanal pasa de medio día a una hora." (solo si esa medición existe)
10. **Transiciones mecánicas entre secciones.** Ninguna sección necesita una oración que
    anuncie de qué va a hablar. Un título ya cumple esa función; la prosa entra directo.
    - Antes: "## Riesgos / A continuación se presentan los principales riesgos identificados."
    - Después: "## Riesgos / El mayor es que la vista dependa de un usuario que se va en
      diciembre."
11. **Exceso de cobertura.** Un LLM menciona todos los ángulos "por si acaso". Una persona que
    conoce el tema prioriza y deja cosas fuera a propósito. Si un párrafo no cambia la decisión
    del lector, se corta.
    - Antes: un párrafo sobre seguridad, otro sobre escalabilidad y otro sobre capacitación,
      en una propuesta cuyo lector solo tiene que decidir si aprueba el piloto.
    - Después: el costo, el plazo y qué se mide en el piloto; lo demás, una línea o nada.

## Qué SÍ preservar

- Precisión técnica y cifras: este checklist es de forma, nunca de exactitud. No sacrificar un
  dato correcto por sonar más "natural".
- El registro que ya haya definido la persona o el proyecto (español formal con usted, sin
  anglicismos evitables, sin emojis salvo que se pidan).
- La estructura que el tipo de documento exige (una minuta necesita fecha, participantes y
  acuerdos; una propuesta, alcance, plazo y precio). El checklist ajusta la prosa, no elimina
  las partes obligatorias.

## Cómo aplicarlo en la práctica

- En un documento corto (menos de una página), una pasada sobre el texto completo.
- En un documento largo (informe, propuesta, hoja de ruta de varias páginas), sección por
  sección: la uniformidad se vuelve a colar después de corregirla una vez, sobre todo si se
  generó todo en una sola pasada.
- Si la persona ya dio una muestra de su propia escritura para ese documento o ese tipo de
  documento, esa muestra manda sobre el checklist genérico: imitar su ritmo real, no el
  promedio de este checklist.

## Criterio de salida

La pasada termina cuando se cumple todo esto sobre el archivo generado, no sobre el borrador:

1. **Cero** frases puente de la lista del tell 4, cero rayas y cero cierres-resumen en
   documentos de menos de 4 páginas.
2. **Ninguna** lista de tres ítems simétricos sin un motivo real, y ninguna lista de viñetas
   que se lea igual como una oración.
3. **Ritmo:** en cada sección hay al menos una oración corta (menos de 8 palabras) y los
   párrafos no miden todos lo mismo.
4. **Una postura:** si el documento compara opciones, dice cuál recomienda; si informa, dice
   qué sigue.
5. **Cada párrafo se defiende:** al preguntar "¿cambia algo para el lector si lo saco?", la
   respuesta es sí. Los que no, salieron.

Una segunda pasada que no encuentra nada que cambiar cierra la revisión. Si encuentra algo,
se corrige y se vuelve a pasar solo esa sección. No se pule más allá de esto: tres pasadas
seguidas que solo cambian sinónimos son señal de que el texto ya está.

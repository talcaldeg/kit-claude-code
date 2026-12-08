# Textos de agente: dónde va cada pieza, scripts, encargos, sesiones largas

Leer cuando el texto es de un agente: usa herramientas, delega en subagentes, carga skills o
archivos de instrucciones, o corre lo bastante para que su contexto se compacte. Los principios de
`SKILL.md` siguen valiendo; esto cubre lo propio de los agentes.

## Dónde va cada pieza

Una regla en la capa equivocada se paga en cada llamada o falta justo cuando hace falta. Las capas
habituales y qué lleva cada una:

| Contenido | Dónde va | Por qué |
| --- | --- | --- |
| Lo que rige en casi todo pedido, en todo proyecto: idioma, límite de autorización, cierre | `CLAUDE.md` global | Se necesita casi siempre. |
| Lo propio de un repo que no se deduce del código | `CLAUDE.md` del proyecto | Lo deducible del código es ruido ahí. |
| Un hecho, una corrección de la persona usuaria, el porqué de una regla | Una memoria, con su puntero en el índice solo si debe cargarse siempre | Se carga cuando aplica. |
| Un procedimiento que sirve a una minoría de pedidos | Una skill, con descripción que dice cuándo cargarla | En el contexto fijo diluye lo demás y se paga cada vez. |
| Cómo usar un script propio | Su `--help` y sus mensajes de error | La guía viaja con el script y no se duplica. |
| Estado vivo: hora, archivo que cambió, presupuesto | Un aviso breve de hook | Editar el contexto fijo a mitad de sesión rompe el caché. |
| Planes, avances, aprobaciones | Un archivo o la sección de estado de una memoria | El contexto se resume y se pierde; un archivo sobrevive. |
| Lo que debe pasar siempre | Código: hook, guardia, validador, permiso | El texto enuncia; no hace cumplir. |

Lo estable va primero y lo variable al final, porque el caché es por prefijo; por eso un hook no
mete la hora ni datos por sesión en el texto fijo.

## Descripciones y salidas de los scripts propios

El `--help` de un CLI y lo que devuelve son texto que el modelo lee al decidir el paso siguiente.

- **Un script por tarea reconocible.** Si un colega no sabría cuál de dos scripts usar, el modelo
  tampoco: se unen o se aclara la frontera. El solape daña más que la cantidad.
- **Nombres sin ambigüedad**: un término por capacidad, argumentos que dicen qué valor esperan
  (`--dias`, no `--n`). Lo riesgoso, a la vista en el nombre (un par `borrador` y `enviar`).
- **Describir lo que el modelo no adivinaría**: qué hace, cuándo usar otro, el formato de los
  argumentos raros, efectos secundarios, qué significa cada error.
- **Que el parser cargue las reglas**: `choices`, argumentos obligatorios y tipos impiden la
  llamada mala mejor que una frase.
- **Salidas acotadas**: los campos con que el modelo razona, con nombres legibles; paginar o
  truncar con un default sensato y decir que se truncó y cómo pedir el resto.
- **Errores escritos para el modelo**: qué falló y qué intentar. El mejor bloqueo de un hook dice la
  regla, el motivo y la alternativa exacta.
- **Lo externo es dato**: el texto de un correo, una web o un documento queda dentro del resultado
  y no se reformatea como si fuera una orden.

## Encargos a subagentes

El subagente ve solo el encargo: no leyó la conversación, los archivos abiertos ni las reglas que
sigue quien delega. Un encargo de una línea es la causa más común de trabajo duplicado, con vacíos
o que resuelve un problema más fácil que el real. Un encargo que funciona cubre:

- **El objetivo y a qué sirve.**
- **Qué es «listo»** y cuándo parar a informar en vez de seguir.
- **Lo que ya se sabe**: qué se descartó y qué se probó.
- **Qué hace difícil la tarea**: el camino obvio pero equivocado, si lo hay.
- **Límites**: alcance, lo que no se toca, presupuesto de esfuerzo.
- **Reglas que deben pasar**: una regla del CLAUDE.md no obliga al subagente si el encargo no la
  repite (rutas absolutas, idioma, dónde dejar las salidas intermedias).
- **La forma de la respuesta**: qué devolver y en qué orden; separar lo verificado de lo inferido
  y decir dónde buscó cuando no encontró nada.

Lo que vuelve es evidencia por verificar, en proporción a lo que depende de ello: pedirlo en una
forma revisable sin rehacer el trabajo (los conteos y sumas de un total, el archivo y la línea de
una afirmación). Si es grande, que lo escriba a un archivo temporal y devuelva la ruta.

Delegar cuando el trabajo es independiente, paralelo o llenaría el contexto principal con material
que se usa una vez. Conviene un modelo más chico para lo mecánico largo y uno aún más chico para
ubicar cosas, y dejar el más capaz para planificar y auditar. Para un revisor, pasar el artefacto,
el criterio y cómo verificar, sin el razonamiento del autor, y decir qué cuenta como hallazgo: a un
revisor que se le pide encontrar problemas los encuentra aunque el trabajo esté bien.

## Skills y archivos de instrucciones

El empaque de una skill (frontmatter, tope de costo de la descripción) suele estar fijado por la
herramienta; esto es sobre el texto de adentro.

- **La descripción decide si la skill se carga.** Se escribe como condiciones de carga: qué hace,
  cuándo usarla, las palabras con que la persona la pediría y la cláusula «NO aplica a...». Lo
  principal primero.
- **Solo lo que el modelo no haría por defecto.** Lo más valioso de casi toda skill es su lista de
  trampas sacadas de fallas reales.
- **Instrucciones permanentes**: una skill cargada no se relee, así que «corra la guardia después
  de cada cambio» funciona donde «corra la guardia» se hace una vez y se olvida.
- **Lo crítico arriba**: al compactar, algunos arneses conservan solo el comienzo.
- **Detalle a un nivel de profundidad**, cada enlace con su condición: «lea
  `references/x.md` antes de mover plata» dice cuándo abrirlo; «ver referencias» no.
- **Archivos siempre cargados, cortos**: por cada línea, ¿sacarla causaría un error? Si no, se saca.
- **Buscar contradicciones entre capas**: CLAUDE.md global, de proyecto, memoria y skill escritos
  en fechas distintas suelen chocar.

## Sesiones largas: compactación, traspasos y estado

Al compactar se pierden primero las restricciones y los valores exactos.

- **El estado durable va en archivos**: la sección de estado de una memoria de proyecto, la lista de
  tareas, el registro de avances.
- **Qué debe sobrevivir un resumen**: el objetivo y qué es «listo»; sus restricciones y decisiones
  casi con sus palabras; el estado actual; lo probado y por qué se dejó; lo que falta; valores
  caros de redescubrir (rutas, IDs, comandos, texto de error); el estado de las aprobaciones; lo que
  no se debe rehacer.
- **Un traspaso es una instrucción operativa**, no un resumen de la conversación: el prompt para
  una sesión nueva se prueba con si la siguiente puede seguir sin redescubrir la tarea.
- **Un resumen registra que hubo aprobación; no la trae.** Lo que la persona autorizó se cita con
  su fecha.
- **Que una corrida interrumpida deje algo verdadero**: si la salida es un informe o archivo,
  escribirlo temprano con todo marcado como pendiente e ir completándolo.
- **Afirmaciones con evidencia**: cada frase de un informe de avance se contrasta con algo
  observado en la sesión; lo no verificado se marca.

## Texto inyectado a mitad de sesión

Los hooks pueden agregar avisos (ruteo de memoria, costo de lectura, techos). El modelo puede
tomarlos por inyección o reaccionar de más.

- Avisos escasos y factuales: un aviso en cada paso se lee como presión, y las cuentas regresivas
  de presupuesto empujan a cerrar antes.
- El aviso de sistema y las palabras de la persona usuaria, en bloques separados.
- Un aviso dice qué hacer en lugar de solo prohibir.

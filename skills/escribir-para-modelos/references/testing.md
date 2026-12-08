# Probar e iterar un texto

Leer cuando un texto va a correr muchas veces (una skill, un hook, el encargo de una tarea
programada), al cambiar uno que ya funciona o al pasarlo a otro modelo. Un texto es una hipótesis
sobre cómo se va a comportar el modelo; la única evidencia es lo que produce. Si existe un proceso
propio de mejora continua de skills, ese fija el ciclo completo; esto es el criterio de los casos.

## Definir el éxito antes de redactar

Un buen resultado en términos que dos personas juzgarían igual. «Responde bien» deja abiertos los
bordes; «cita la fuente en que se apoya, no abre el archivo si es un ajuste puntual y cierra en
cinco líneas» se puede verificar.

## Armar unos pocos casos

- Primero casos reales: transcripts con fricción, correcciones de la persona usuaria, lo que hoy se
  revisa a mano.
- Cada caso donde la conducta debe ocurrir, con su vecino donde no: actuar y preguntar, cargar la
  skill y no cargarla. Con un solo lado, el texto se optimiza para hacerlo siempre.
- Entradas largas, desordenadas o contradictorias: los casos limpios inflan la calidad.
- Casos difíciles porque se puede explicar por qué lo son, no porque el modelo de hoy los falla.
- Guardar una parte sin mirar mientras se edita.

## Calificar

- Chequeos en código donde el criterio lo permite (un validador, un campo exacto, un conteo contra
  la base). Un modelo como juez para lo demás, con una pauta de afirmaciones verificables, que
  pueda decir «no se puede saber», y si se puede otro modelo que el probado.
- Juzgar el resultado y dejar libre la ruta, salvo que la ruta sea el requisito.
- Correr cada caso más de una vez; decidir antes si basta un acierto o deben pasar todas.
- Si un caso falla siempre, sospechar del caso o del juez antes que del texto.

## Leer las salidas

Los puntajes dicen que algo cambió; los transcripts dicen qué. Leer salidas completas en cada
ronda, también las que pasaron, y en un agente las llamadas a herramientas además del mensaje
final. Ahí aparecen el acierto por la razón equivocada, la regla aplicada donde no va o la frase
del texto devuelta tal cual. Ante una salida mala, buscar la frase que la produjo; preguntarle al
modelo qué instrucción lo llevó ahí orienta, pero se verifica contra el texto.

## Iterar sin sobreajustar

- Un cambio por ronda y los mismos casos.
- Corregir la causa: si faltaba contexto, agregar el contexto. Un parche que nombra el caso que
  falla enseña ese caso y nada más; nunca pegar casos fallidos como ejemplos.
- Reescribir la sección que causó la falla en vez de agregar una regla debajo: las reglas
  agregadas se acumulan y terminan contradiciéndose.
- Si mejoran los casos vistos y no los guardados, el último cambio se ajustó a los casos: revertir.

## Sacar antes de agregar

Los textos juntan instrucciones escritas para compensar un modelo que ya se reemplazó, y siguen
cobrando su costo. Antes de agregar una regla, revisar si una existente causa la falla. Sacar un
grupo por vez y repetir los casos.

## Cambiar de modelo

1. Correr el texto sin cambios en el modelo nuevo y leer las salidas.
2. Buscar lo que ahora se aplica de más: empujones a persistir, énfasis, recordatorios de verificar,
   prohibiciones de formato, guiones paso a paso.
3. Sacarlos de a un grupo, repitiendo los casos.
4. Agregar la instrucción mínima que arregle cada regresión que quede.
5. Probar en cada modelo donde va a correr: un texto afinado en uno grande suele necesitar más
   estructura en un subagente chico.

---
titulo: Novedades
resumen: Cambios de cada versión de Curiosidad expandida y de Oficio expandido.
---
Cada pieza tiene su propia versión. Las que empiezan por 0 están en pruebas. Las novedades de la memoria están en [su web](https://jjdeharo.github.io/memoria-expandida/novedades.html).

## Curiosidad expandida 0.5.1 (30 de diciembre de 2026)

Los agentes repiten en la misma sesión las preguntas que quedan sin contestar, como mucho cada media hora, hasta que la persona conteste o diga que las dejen. Antes solo las repetían otro día. En Claude Code, el recordatorio les indica cuáles son.

Al actualizar, hay que sustituir `curiosidad.py` e incorporar los cambios del apartado «Preguntar a la persona» de `instrucciones.md`. El recordatorio de `settings.json` no cambia.

## Curiosidad expandida 0.5 (30 de diciembre de 2026)

En el uso real, los agentes seguían sin preguntar. Esperaban a que acabase el trabajo, pero en una conversación larga no saben cuándo ocurre, porque lo decide la persona. Ahora preguntan en el momento en que les surge la duda, al final de la respuesta que estén dando.

- **Pueden hacer dos preguntas por hora**, sumando todas las sesiones, en lugar de dos por trabajo.
- **No contestar ya no tiene consecuencias.** Antes, cada silencio alargaba la espera hasta la pregunta siguiente.
- **Claude Code tiene un recordatorio**, que repite la instrucción a los agentes en las conversaciones largas.

Al actualizar, hay que sustituir `curiosidad.py`, cambiar el apartado «Preguntar a la persona» de `instrucciones.md` y, con Claude Code, añadir el recordatorio que se explica en el punto 4 de «Montar».

## Curiosidad expandida 0.4.1 (29 de diciembre de 2026)

Mira cada día si hay una versión nueva, y no cada semana, para que los cambios lleguen antes. Para actualizar basta con sustituir `curiosidad.py`. Las versiones anteriores siguen mirándolo cada semana hasta que se actualizan.

## Oficio expandido 0.1.1 (29 de diciembre de 2026)

Mira cada día si hay una versión nueva, y no cada semana, para que los cambios lleguen antes. Para actualizar basta con sustituir `oficio.py`. Las versiones anteriores siguen mirándolo cada semana hasta que se actualizan.

## Curiosidad expandida 0.4 (29 de diciembre de 2026)

Los agentes casi nunca preguntaban. Ahora, al acabar un trabajo, repasan qué han tenido que suponer sobre la persona y preguntan si equivocarse en eso cambiaría su forma de trabajar. También pueden preguntar a mitad del trabajo, sin detenerse, hasta dos veces en total. Como esos mensajes intermedios a menudo no se leen, repiten al final las preguntas sin contestar y, si hace falta, una vez más otro día.

Al actualizar, hay que sustituir `curiosidad.py` e incorporar los cambios del apartado «Preguntar a la persona» de `instrucciones.md`.

## Curiosidad expandida 0.3.1 (28 de diciembre de 2026)

Los agentes ya no tienen un cupo de dos dudas por sesión, que podía dejar fuera la más importante. Apuntan las que cumplen las tres condiciones: no se sabe, se puede averiguar y cambiaría algo. Al actualizar, hay que quitar el cupo del apartado «Curiosidad» de `instrucciones.md`.

## Curiosidad expandida 0.3 (28 de diciembre de 2026)

Las preguntas a la persona ya no tienen un tope diario: se regulan solas. Si contesta, los agentes pueden preguntar de nuevo al acabar el trabajo siguiente. Si no contesta, esperan un día, dos, cuatro y hasta una semana. También ven cuántas respuestas han servido de algo, y se les puede pedir que pregunten más, menos o que esperen unos días.

Al actualizar hay que incorporar los cambios del apartado «Preguntar a la persona» de `instrucciones.md`. Los ajustes `preguntas_al_dia` y `dias_de_espera` ya no se usan y se pueden quitar de la configuración.

## Curiosidad expandida 0.2 (28 de diciembre de 2026)

Los agentes pueden hacer hasta tres preguntas al día, en lugar de una. Si dos seguidas quedan sin contestar, esperan un día y no cinco. Ambos límites se cambian en la configuración, con `preguntas_al_dia` y `dias_de_espera`. Conviene actualizar si las preguntas resultaban escasas.

## Curiosidad expandida 0.1 (28 de diciembre de 2026)

Primera versión, en pruebas. Incluye el cuaderno de dudas, previsiones, sorpresas y fichas, las preguntas a la persona y la investigación automática con Claude Code.

## Oficio expandido 0.1 (28 de diciembre de 2026)

Primera versión, en pruebas. Incluye los apuntes de errores, las lecciones de cada agente, la revisión semanal y la medida de los errores por trabajo hecho.

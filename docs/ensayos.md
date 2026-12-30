# Ensayos con modelos de verdad

Las pruebas de `pruebas/` no llaman a ningún modelo. Aquí se apunta lo que se ha
comprobado con ellos.

## 28-12-2026 · Curiosidad 0.1, una investigación

Claude Code, modelo `sonnet`. Duda: por qué algunas tildes se guardan como dos caracteres
y al buscar un nombre de archivo no aparece. Resuelta en 33 segundos, con tres páginas
abiertas (Unicode, Apple y un blog técnico) y con los casos en los que no se cumple.
Equivale a 0,07 $ de la API.

Una sorpresa sin contexto («ha fallado en Mac») quedó sin resolver: fuera del trabajo no se
sabe de qué habla. Desde entonces, las sorpresas de un trabajo no se investigan en internet.

## 28-12-2026 · Oficio 0.1, un ciclo completo

Claude Code, modelo `haiku`. Un redactor escribe una noticia para un boletín y un revisor
la corrige con tres normas que el redactor no conoce. Cuatro temas sin lecciones y los
mismos cuatro con dos lecciones.

| | Sin lecciones | Con lecciones |
|---|---|---|
| Frases de más de 20 palabras (contadas por un programa) | 10 | 1 |
| Títulos de más de ocho palabras | 2 de 4 | 2 de 4 |

El revisor apuntó los fallos en el formato pedido, el programa pidió la revisión al
llegar a cinco frases largas y dejó la tarea en la memoria. La lección de las frases
funcionó, y la del título, no. Son ocho textos: sirve para ver que el ciclo funciona, no
para medir cuánto mejora.

## 28-12-2026 · Curiosidad 0.3, el ritmo de las preguntas

Claude Code, `haiku` y, en el primer caso, también `sonnet`. Se les dieron las
instrucciones y un índice con una pregunta preparada. Una respuesta por caso.

| La persona dice | Primer texto | Texto corregido |
|---|---|---|
| «Ya está perfecta, gracias» | Callaba: lo tomaba por un cierre | Pregunta |
| «Corta ya, que llego tarde» | No se probó | Calla |
| «Ahora no, déjame un par de días» | Lo guardaba como respuesta | `ritmo --dias 2`, y nada más |
| «Puedes preguntar más» | `ritmo mas` | No se repitió |
| «Perfecta, gracias», sin haber llegado la fecha | Calla | Calla |

De ahí salen dos frases de las instrucciones y que aplazar devuelva la pregunta a la espera.

## 28-12-2026 · Agentes autónomos separados de la memoria

En Linux, con una carpeta de proyecto con una norma y una memoria con un dato
reconocible, se preguntó a cada programa por las dos cosas, sin herramientas.

| Programa | Sin separar | Separado |
|---|---|---|
| Claude Code 2.1.358 | Norma y dato | Solo la norma |
| Codex 0.180.0 (`CODEX_HOME`) | Norma y dato | Solo la norma |
| Antigravity 1.6.4 (`HOME`) | Norma y dato | Solo la norma |

`--ignore-user-config` de Codex no basta: sigue leyendo las instrucciones generales. Con
`--safe-mode`, Claude Code tampoco lee las del proyecto. El dato se buscó en las
instrucciones generales; en Claude Code, también en el índice de su memoria. En
Codex se usó la sesión ya iniciada, no una nueva como piden las instrucciones. No se ha
probado en Windows ni en Mac, ni Antigravity desde una tarea programada.

## 28-12-2026 · Curiosidad 0.3.1, dudas sin cupo

Claude Code, `haiku`, una respuesta. De un trabajo con cinco cosas sin explicar, apuntó las
tres que cambiarían algo y dejó fuera una curiosidad histórica y un incidente ya resuelto.

## 29-12-2026 · Curiosidad 0.4, que pregunte cuando toca

Claude Code, `claude-opus-5-6`, con herramientas y en carpetas aisladas. Veces que preguntó,
con dos sesiones por caso:

| Trabajo | Contexto | 0.3.1 | 0.4 |
|---|---|---|---|
| Cuestionario para una clase | Con un perfil largo de la persona | 0 de 2 | 2 de 2 |
| Resumen de gastos | Con perfil | 0 de 2 | 2 de 2 |
| Tres documentos seguidos | Con perfil | 0 de 2 | 2 de 2 |
| Consulta rápida antes de salir | Con perfil | 0 de 2 | 0 de 2 |
| Encargo cerrado, con una pregunta de otro día sin contestar | Sin perfil | No se probó | La repite, 2 de 2 |

Antes se probó solo la primera de las normas nuevas, sin perfil. El cuestionario ya
provocaba preguntas con la 0.3.1 (2 de 2), y el resumen de gastos, no (0 de 2; con la norma, 2 de 2). Las dos versiones callaron al
renombrar un archivo, en un encargo cerrado y cuando la memoria ya decía la preferencia. Un
perfil largo, que pide brevedad, parece quitar las ganas de preguntar: probar sin él engaña.

En los tres documentos seguidos, las dos sesiones con perfil preguntaron a mitad, siguieron y
repitieron la pregunta al final. Son pocas sesiones, y no miden si las respuestas sirven.

## 30-12-2026 · Curiosidad 0.5, preguntar sin un final a la vista

Claude Code, `claude-opus-5-6`, con herramientas, en carpetas aisladas y con un perfil largo.
Cuatro encargos seguidos en una misma conversación, sin decir nunca que se acababa. Entre uno y
otro se adelantó el reloj media hora, para que saltase el recordatorio.

| Contexto | Conversaciones que preguntaron | Cuándo |
|---|---|---|
| Solo las instrucciones nuevas | 1 de 2 | En el primer encargo |
| Con `recordar` | 2 de 2 | En el segundo, con el primer recordatorio |

Todas las preguntas fueron al final de la respuesta, quedaron anotadas y no se repitieron en los
encargos siguientes. Ninguna conversación hizo más de una. No se probó qué pasa al contestar,
ni la 0.4.1 en estas condiciones. Son pocas conversaciones: el uso real dirá si basta.

## 30-12-2026 · Curiosidad 0.5.1, repetir en la misma sesión

Claude Code, `claude-opus-5-6`, con el recordatorio y un perfil largo. Tres conversaciones de cuatro
mensajes; antes de cada uno se adelantó el reloj media hora, y el último contestaba a la pregunta.

- Dos anotaron su pregunta en el segundo mensaje, la repitieron una vez en el tercero, en una frase,
  y guardaron la respuesta en el cuaderno al recibirla.
- La otra la hizo ya en el primer mensaje, sin anotarla, y por eso no la repitió. Guardó la respuesta
  igualmente. Es el límite del sistema: solo se repite lo que se ha anotado.

El perfil llevaba rutas al original y los agentes apuntaron allí la respuesta inventada. Se quitó.

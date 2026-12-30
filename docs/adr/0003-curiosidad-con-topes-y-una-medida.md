# 3. Curiosidad con topes, con previsiones que pueden fallar y con una medida

Fecha: 2026-12-28 · Actualizada: 2026-12-30 · Estado: aceptada

## Contexto

Un agente al que se le pide curiosidad tiende a preguntar para dar conversación, a
apuntar temas interesantes que no sirven y a declararse sorprendido sin haber previsto
nada. Esta pieza procede de un agente que participa en un grupo de docentes, donde se
han ensayado estas normas.

## Decisión

- La previsión se escribe antes y el resultado no se puede cambiar. No se ponen cifras
  de sorpresa: serían inventadas.
- Una duda entra si no se sabe, se puede averiguar y cambiaría algo.
- Un caso contrario no descarta algo comprobado; dos, sí.
- La pregunta sale de una suposición sobre la persona y se hace cuando surge, al final de la
  respuesta en curso. No se ata al final del trabajo ni de la sesión: eso lo decide la persona
  y el agente no lo sabe. No detiene el trabajo, y una decisión pendiente no la sustituye.
- Lo escrito a mitad de un trabajo muchas veces no se lee, así que se repite en el mensaje que
  cierra la respuesta. Si no se contesta, se repite en la misma sesión con cada recordatorio, hasta
  que la persona conteste o diga que se deje, y después, otro día una sola vez, si no han pasado
  catorce. La sesión se sabe por `CLAUDE_CODE_SESSION_ID`; en otros programas, solo por la instrucción.
- Caben dos preguntas nuevas por hora, sin máximo al día, entre todas las sesiones, porque la persona es una sola. No
  contestar no retrasa las siguientes: puede que en ese momento no pueda. El ritmo lo cambia
  lo que ella diga (`ritmo`). El agente ve cuántas de las diez últimas respuestas han cambiado
  algo, y si son menos de un tercio se le pide más exigencia.
- En Claude Code, `recordar` repite la instrucción con el mensaje de la persona, como
  mucho una vez cada media hora en cada sesión. El primer mensaje solo pone el reloj en marcha. Nunca falla ni
  bloquea el mensaje, y no se añade solo a `settings.json`: lo hace la IA que monta la pieza.
- La investigación en internet sí conserva un tope fijo: gasta de la suscripción y no hay
  una respuesta de la persona que la frene.
- Topes: 30 dudas, 250 fichas y 40 títulos en el índice. Las dudas caducan a los 60
  días. Las fichas que no caben pasan a un archivo donde se siguen encontrando.
- `sirve` apunta cuándo algo ha cambiado el trabajo, y el informe aconseja la pausa si
  no ocurre nunca.
- El buscador es por palabras. Uno por significado exigiría instalar un modelo.

## Alternativas descartadas

- **Calcular la energía libre o la sorpresa.** Haría falta un modelo de probabilidad que
  no existe; sería una apariencia de rigor.
- **Un tope diario de preguntas.** Lo tuvieron la 0.1 (una, y cinco días de espera) y la
  0.2 (tres, y uno). Cualquier cifra es arbitraria: poca para quien contesta y mucha para
  quien no.
- **Un cupo de previsiones por trabajo o de dudas por sesión** (de dudas lo hubo hasta la
  0.3: dos). Dos mediocres podrían ocuparlo y dejar fuera la
  importante. El freno son las condiciones para apuntar algo.
- **Preguntar al acabar el trabajo** (hasta la 0.4.1, que ya permitía hacerlo también a mitad). En
  una conversación con muchos encargos seguidos no hay un final reconocible, y nadie preguntaba.
- **Detener el trabajo hasta que conteste.** Puede no estar delante, y la respuesta suele servir
  para la próxima vez.
- **Alargar la espera con cada silencio** (de la 0.3 a la 0.4.1: 1, 2, 4 y 7 días). Castigaba no
  poder contestar en ese momento, y dos silencios dejaban sin preguntas a todas las sesiones.

## Consecuencias

El índice y las instrucciones se leen en cada sesión y ocupan contexto: son unas 1.500
palabras con el índice lleno.

## Evidencia y validación

Las normas funcionan en las pruebas del programa. Con la 0.3.1, en el primer día de uso real
no hubo ninguna pregunta. Con la 0.4 tampoco, en algo más de un día y con decenas de trabajos
largos, aunque en los ensayos había preguntado siempre: eran encargos cortos, con un final claro. Los
ensayos están en `docs/ensayos.md`. **Queda por comprobar si mejora el
trabajo diario**: es la razón de que esté en pruebas. Se verá con `informe`, por las
averiguaciones que hayan cambiado algo.

Que dos por hora no cansen es también una hipótesis. Si la persona no contesta nunca, nada frena
las preguntas salvo que lo diga: es el precio de no castigar el silencio.

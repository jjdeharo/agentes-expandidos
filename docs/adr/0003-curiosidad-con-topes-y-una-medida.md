# 3. Curiosidad con topes, con previsiones que pueden fallar y con una medida

Fecha: 2026-12-28 · Actualizada: 2026-12-29 · Estado: aceptada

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
- La pregunta sale de una suposición: al acabar un trabajo, el agente repasa qué ha tenido que
  suponer de la persona. Es un paso concreto; con solo las condiciones para no preguntar,
  callar parecía siempre lo correcto.
- Puede preguntar también a mitad, sin detener el trabajo, y dos veces por trabajo como mucho.
  Lo escrito a mitad muchas veces no se lee, así que lo que no se conteste se repite en el
  mensaje final y, después, otro día una sola vez, si no han pasado catorce.
- Las preguntas no tienen tope diario, y el ritmo lo marca la persona. Cada día seguido con
  preguntas sin contestar dobla la espera, hasta siete días; una respuesta la quita. Se cuentan
  días y no preguntas, para que dos del mismo trabajo no pesen el doble, y por eso caben dos
  sin contestar en un mismo día. El agente ve cuántas de las diez últimas respuestas han cambiado
  algo, y si son menos de un tercio se le pide más exigencia. Lo que diga la persona
  (`ritmo`) manda. No se regula por la opinión del agente sobre su pregunta, que siempre le
  parecerá buena, sino por hechos del cuaderno, que es lo único que comparten las sesiones.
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
- **Preguntar solo al acabar** (hasta la 0.3.1). Una pregunta a mitad no interrumpe si el agente
  dice qué supone y sigue. Lo que se descarta es detener el trabajo para esperar la respuesta.

## Consecuencias

El índice y las instrucciones se leen en cada sesión y ocupan contexto: son unas 1.500
palabras con el índice lleno.

## Evidencia y validación

Las normas funcionan en las pruebas del programa. Con la 0.3.1, en el primer día de uso real
no hubo ninguna pregunta; el ensayo de la 0.4 está en `docs/ensayos.md`. **Queda por comprobar si mejora el
trabajo diario**: es la razón de que esté en pruebas. Se verá con `informe`, por las
averiguaciones que hayan cambiado algo.

Que el ritmo se ajuste bien con respuestas reales es también una hipótesis: al principio
hay pocas con las que regularse, y los umbrales (diez respuestas, un tercio) son una
estimación.

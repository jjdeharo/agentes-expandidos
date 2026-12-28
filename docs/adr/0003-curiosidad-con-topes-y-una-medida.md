# 3. Curiosidad con topes, con previsiones que pueden fallar y con una medida

Fecha: 2026-12-28 · Estado: aceptada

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
- Hasta tres preguntas al día, una como mucho al acabar cada trabajo, y un día de espera
  tras dos sin contestar. Se ajustan en la configuración. En la 0.1 eran una y cinco días,
  y con el uso resultó demasiado poco.
- Topes: 30 dudas, 250 fichas y 40 títulos en el índice. Las dudas caducan a los 60
  días. Las fichas que no caben pasan a un archivo donde se siguen encontrando.
- `sirve` apunta cuándo algo ha cambiado el trabajo, y el informe aconseja la pausa si
  no ocurre nunca.
- El buscador es por palabras. Uno por significado exigiría instalar un modelo.

## Alternativas descartadas

- **Calcular la energía libre o la sorpresa.** Haría falta un modelo de probabilidad que
  no existe; sería una apariencia de rigor.
- **Preguntar en medio del trabajo.** Interrumpe a la persona.

## Consecuencias

El índice y las instrucciones se leen en cada sesión y ocupan contexto: son unas 1.500
palabras con el índice lleno.

## Evidencia y validación

Las normas funcionan en las pruebas del programa. **Queda por comprobar si mejora el
trabajo diario**: es la razón de que esté en pruebas. Se verá con `informe`, por las
averiguaciones que hayan cambiado algo.

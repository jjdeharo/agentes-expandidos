# 1. Una web común para las tres piezas, y la memoria en su repositorio

Fecha: 2026-12-28 · Estado: aceptada

## Contexto

Memoria expandida ya tiene web, versión estable y personas que la usan. Se quieren
añadir dos piezas en pruebas, Curiosidad y Oficio, relacionadas con ella, y que se
puedan montar una, dos o las tres.

## Decisión

- Este repositorio contiene la web común y las dos piezas nuevas. Memoria expandida
  se queda en el suyo, y aquí se enlaza y se descarga desde allí.
- Cada pieza es **un programa de un solo archivo**, en Python y sin dependencias, con su
  versión. `version.json` da las dos, y cada programa lee la suya una vez al día (hasta Curiosidad 0.4 y Oficio 0.1, cada semana: un arreglo tardaba demasiado en anunciarse). La
  ruta y el formato de ese archivo no se cambian.
- Un solo prompt, que cambia según las casillas, sirve para montar y para actualizar.
- Curiosidad necesita la memoria, y la web la marca sola. Oficio va dentro de un
  proyecto y no necesita ninguna.
- De momento, solo en castellano: traducir a cinco idiomas unos textos que cambiarán
  a menudo multiplicaría el trabajo de cada versión.

## Alternativas descartadas

- **Todo en el repositorio de la memoria.** Las memorias instaladas consultan allí la
  versión: cada cambio de una pieza en pruebas afectaría a una web estable en cinco
  idiomas.
- **Un repositorio por pieza.** Haría falta una cuarta web para elegirlas juntas.
- **Un solo programa para todo.** Se instalan en sitios distintos y nadie podría quitar
  una sin las otras.
- **Una página para montar y otra para actualizar**, como en la memoria: con tres
  piezas en estados distintos, la persona tendría que saber qué tiene puesto.

## Consecuencias

El código que comparten los dos programas (escribir archivos, mirar la versión) está
repetido. Un arreglo en uno se mira también en el otro y en `memoria.py`.

## Evidencia y validación

`construir.py` comprueba los enlaces y que las novedades recojan cada versión. Las cinco
combinaciones de casillas se han probado en Chromium, Firefox y WebKit. Sin JavaScript
las casillas funcionan igual, salvo que Curiosidad no marca sola la memoria; el prompt
la incluye en cualquier caso.

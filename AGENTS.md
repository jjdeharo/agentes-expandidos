# Agentes expandidos: instrucciones para agentes

Web común de tres piezas para agentes de IA y código de dos de ellas, Curiosidad
expandida y Oficio expandido, en pruebas. La tercera, Memoria expandida, está en su
propio repositorio. `CLAUDE.md` y `GEMINI.md` son enlaces a este archivo.

**Este repositorio es público y sirve a cualquiera.** No entra nada del sistema
particular de nadie: ni rutas, ni nombres, ni citas.

## Antes de dar un cambio por terminado

1. `python3 construir.py` (falla si hay enlaces rotos o falta una versión en las novedades).
2. `python3 -m unittest discover pruebas`. En GitHub se pasan en Linux, Windows y Mac.
3. Si cambia la web, mirarla en escritorio y móvil, claro y oscuro, también en Firefox.
4. Si cambia el prompt del investigador, lo que leen los agentes o la hoja, hacer un
   ensayo con un modelo de verdad y apuntarlo en `docs/ensayos.md`.
   Si lleva un perfil de verdad, es una copia dentro de la carpeta del ensayo y sin rutas al
   original: el agente las sigue y escribe allí lo que se ha inventado para la prueba.

## Reglas

- **Cada texto se escribe una vez**: la web, el Markdown y el paquete salen de
  `contenido/` y `piezas/`. `_site/` no se edita ni se versiona.
- **Dos lectores.** Las páginas son para personas sin conocimientos técnicos: impersonal,
  frases completas y sin jerga. `montaje-ia.md` y las plantillas son para la IA:
  imperativo y preciso.
- **Cada programa es un solo archivo**, sin dependencias, desde Python 3.9, para Linux,
  Windows y Mac, y se tiene que poder leer entero antes de ejecutarlo. No borra nada de la
  persona y hace copia antes de cambiar un archivo suyo.
- **El investigador no ve el ordenador** (ADR 2) y su texto no entra en el índice.
- **`oficio.py` nunca para el trabajo** de los agentes: `hoja`, `recoge` y `trabajo` salen
  con 0 aunque fallen (ADR 4).
- **Una versión nueva** sube `VERSION` en el programa y en su plantilla de configuración, y
  se explica en `contenido/novedades.md`, con lo que haya que hacer. Las piezas instaladas
  avisan a la persona en un día (en una semana, las anteriores a Curiosidad 0.4.1 y Oficio 0.1.1): no se sube por un cambio que solo afecte a
  la web. Etiqueta: `curiosidad-v0.1`, `oficio-v0.1`.
- **`version.json`** no cambia de sitio ni de formato: lo leen los programas instalados.
- Un arreglo en el código que comparten los dos programas se mira también en `memoria.py`.
- La imagen para redes se rehace con `node docs/fuentes-imagen/generar.mjs`.
- El tema `fuera-del-indice` del repositorio evita que se anuncie mientras no se quiera
  dar a conocer.
- El porqué de cada decisión, en `docs/adr/`.

# 2. El agente que investiga no ve el ordenador, y su texto no llega a lo que se lee siempre

Fecha: 2026-12-28 · Estado: aceptada

## Contexto

Curiosidad lanza sola un agente que lee páginas de internet. Una página puede contener
instrucciones para él. Si ese agente pudiera leer archivos, podría enviarlos fuera; si
su respuesta entrara en las instrucciones comunes, llegaría a todos los agentes.

## Decisión

- **Solo Claude Code**, en modo seguro (`--safe-mode`), sin servidores MCP y con dos
  herramientas, buscar y leer páginas (`--tools "WebSearch,WebFetch"`), en una carpeta
  vacía. No recibe instrucciones, memoria ni archivos.
- **Un filtro antes de enviar.** Una duda, o una nota suya, con correos, teléfonos,
  direcciones, rutas o palabras privadas no sale.
- **Las sorpresas de un trabajo concreto no se investigan en internet**: se averiguan en
  la sesión, porque fuera no se sabe de qué hablan y suelen contener datos del trabajo.
- **El título de la ficha es la propia duda**, escrita por un agente de la persona. El
  texto del investigador solo se ve al buscar, señalado como procedente de internet.
- **Comprobado exige una página abierta de verdad.** El programa compara las fuentes que
  cita con las que aparecen leídas en el registro de Claude Code.
- Tope de una investigación cada dos días, con límite de tiempo y de gasto.

## Alternativas descartadas

- **Codex en modo de solo lectura**: puede leer el disco entero y tiene red.
- **Que el agente de la sesión lance un subagente**: tendría el contexto de la sesión y
  las herramientas de la persona.

## Consecuencias

Sin Claude Code no hay investigación automática. El filtro no reconoce todos los datos
personales, y la web lo dice.

## Evidencia y validación

28-12-2026, con Claude Code. Preguntado por lo que sabía de la persona, el agente aislado no tenía instrucciones,
memoria ni perfil, y solo disponía de las dos herramientas. **Sí ve el correo de la
cuenta**, que Claude Code incluye en cada sesión: se le prohíbe usarlo y se avisa en la
página de privacidad. Una investigación real terminó en 33 segundos, con tres páginas
abiertas, y contó lo que había encontrado en contra. La primera prueba, con una sorpresa
sin contexto, no se pudo resolver: de ahí la tercera norma.

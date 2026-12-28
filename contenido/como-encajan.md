---
titulo: Cómo encajan las tres piezas
resumen: Qué hace cada pieza, dónde está, cuál necesita a otra y qué se pasan entre ellas.
---
Un agente de IA instalado en el ordenador empieza cada sesión sin saber nada de las anteriores. Las tres piezas resuelven partes distintas de ese problema, y cada una se puede montar cuando haga falta.

| Pieza | Para qué sirve | Dónde está | Estado |
|---|---|---|---|
| [Memoria expandida](https://jjdeharo.github.io/memoria-expandida/) | Guarda los criterios de la persona y los datos que ya se conocen | Una carpeta común a todos los agentes | Estable |
| [Curiosidad expandida](curiosidad.html) | Recoge las dudas y las sorpresas, y busca su explicación | Dentro de la carpeta de la memoria | En pruebas |
| [Oficio expandido](oficio.html) | Convierte en lecciones los errores que un agente repite en su trabajo | En la carpeta de cada proyecto | En pruebas |

## Qué pieza necesita cada agente

- **Los agentes que hablan con la persona** necesitan conocerla: les corresponden Memoria y, si se quiere, Curiosidad. También a los que a veces trabajan solos.
- **Los agentes autónomos**, que repiten un trabajo sin hablar con ella, necesitan aprender ese trabajo: les corresponde Oficio. Es preferible que no lean la memoria, salvo que su tarea trate de los asuntos de la persona.

Las tres piezas pueden estar en el mismo ordenador, cada una con sus agentes.

<!-- dibujo -->

## Las combinaciones posibles

**Curiosidad necesita la memoria**, porque las respuestas que da la persona se guardan allí. Al marcar Curiosidad en la portada, la memoria se añade sola.

**Oficio puede montarse sin las otras dos.** Está pensado para proyectos en los que uno o varios agentes repiten el mismo trabajo, como un boletín semanal con un agente que redacta y otro que corrige.

Se pueden poner las tres a la vez. Cada una tiene su programa, sus archivos y sus instrucciones, por lo que también se puede quitar una sin tocar las demás.

## Los agentes autónomos y la memoria

Si no se hace nada, un agente autónomo que se ejecuta en el ordenador de la persona **también lee la memoria**. Hay dos razones para evitarlo: ocupa espacio con datos que no necesita y, si trabaja con mensajes o páginas de desconocidos, un texto malintencionado podría intentar que revelase algo personal.

Al montar Oficio, la IA comprueba qué agentes son autónomos y propone separarlos de la memoria. Se puede hacer con Claude Code, Codex y Antigravity. La separación evita que la lean al empezar, pero no les impide abrir archivos del ordenador: para eso hay que limitar también sus permisos.

## La información que comparten

- **De Oficio a la memoria.** Cuando hay errores repetidos que revisar, Oficio deja una tarea en la memoria, y la hace el agente que habla con la persona en su siguiente sesión.
- **De Oficio a Curiosidad.** Si una lección no funciona y no se sabe por qué, la causa se apunta como una duda.
- **De Curiosidad a la memoria.** Las preferencias que la persona expresa al contestar una pregunta pasan a su perfil.
- **De la memoria a Curiosidad.** Los agentes ya conocen a la persona, así que no preguntan por datos que están apuntados.

## Dónde se apunta cada cosa

| Ejemplo | Pieza |
|---|---|
| «Prefiero los textos sin tecnicismos» | Memoria, en el perfil |
| «La impresora de la sala solo admite archivos .pdf» | Memoria, en las notas |
| «¿Por qué este archivo pierde las tildes al convertirlo?» | Curiosidad, como duda |
| «Creía que el cambio aceleraría la página y ha ocurrido al revés» | Curiosidad, como sorpresa |
| «El agente que redacta el boletín ha vuelto a poner un título demasiado largo» | Oficio, como apunte |

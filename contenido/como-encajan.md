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

<!-- dibujo -->

## Las combinaciones posibles

**Curiosidad necesita la memoria**, porque las respuestas que da la persona se guardan allí. Al marcar Curiosidad en la portada, la memoria se añade sola.

**Oficio puede montarse sin las otras dos.** Está pensado para proyectos en los que uno o varios agentes repiten el mismo trabajo, como un boletín semanal con un agente que redacta y otro que corrige. Con los agentes que se usan para tareas distintas cada día, basta con la memoria.

Se pueden poner las tres a la vez. Cada una tiene su programa, sus archivos y sus instrucciones, por lo que también se puede quitar una sin tocar las demás.

## La información que comparten

- **De Oficio a la memoria.** Cuando hay errores repetidos que revisar, Oficio deja una tarea en la memoria, y el agente de la siguiente sesión la hace.
- **De Oficio a Curiosidad.** Si una lección no funciona y no se sabe por qué, la causa se apunta como una duda.
- **De Curiosidad a la memoria.** Las preferencias que la persona expresa al contestar una pregunta pasan a su perfil.
- **De la memoria a las otras dos.** Los agentes ya conocen a la persona, así que no preguntan por datos que están apuntados.

## Dónde se apunta cada cosa

| Ejemplo | Pieza |
|---|---|
| «Prefiero los textos sin tecnicismos» | Memoria, en el perfil |
| «La impresora de la sala solo admite archivos .pdf» | Memoria, en las notas |
| «¿Por qué este archivo pierde las tildes al convertirlo?» | Curiosidad, como duda |
| «Creía que el cambio aceleraría la página y ha ocurrido al revés» | Curiosidad, como sorpresa |
| «El agente que redacta el boletín ha vuelto a poner un título demasiado largo» | Oficio, como apunte |

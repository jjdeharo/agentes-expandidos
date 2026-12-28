---
titulo: Oficio expandido
resumen: Los agentes que repiten un trabajo aprenden de los errores que se les corrigen, y se mide si cada lección funciona.
---
**Oficio expandido sirve para agentes autónomos, que hacen siempre el mismo trabajo dentro de un proyecto.** Los errores que se les corrigen quedan apuntados. Si uno se repite, se convierte en una lección que el agente lee antes de empezar, y después se comprueba si el error ha disminuido.

Está en pruebas: funciona, pero puede cambiar con frecuencia.

## El recorrido de un error

1. **Alguien lo corrige.** Puede ser otro agente que revisa el trabajo, un programa o la propia persona. Un agente también puede apuntar sus problemas, aunque esos apuntes se comprueban antes de aceptarlos.
2. **Se repite.** Un error que aparece tres veces en cuatro semanas pasa a revisión. Si lo señala la persona, basta con una vez.
3. **Se busca la causa.** Puede deberse a una norma confusa del prompt, y entonces se corrige la norma. Si un programa puede detectarlo, es preferible esa comprobación. En los demás casos se escribe una lección.
4. **El agente lee la lección** antes de empezar, y repasa su trabajo con ella antes de entregarlo.
5. **Se mide el resultado** a las cuatro semanas, contando los errores por cada trabajo hecho.

Si los errores han bajado a la mitad o menos, la lección se queda como costumbre. Si no han bajado, se escribe de otra manera. Cuando tampoco funciona así, se retira.

## Cómo es una buena lección

Una lección tiene que indicar **algo que se pueda buscar o contar en el resultado**. «Escribe con claridad» no ayuda, porque el agente cree que ya lo hace. En cambio, «busca las frases de más de 30 palabras y divídelas» se puede comprobar antes de entregar el texto.

Cada agente tiene un límite de 300 palabras para sus lecciones. Si no cabe una nueva, hay que resumir, retirar otra o pasarla a un cuaderno que solo se consulta cuando hace falta.

## Quién decide

Los agentes que hacen el trabajo no escriben sus propias lecciones. Las redacta otro agente en una revisión, una vez por semana como mucho, y después le cuenta a la persona los cambios. **Cualquier modificación que afecte a la seguridad, la privacidad, el gasto o los permisos se le pregunta antes.**

Las lecciones nunca cambian las normas del trabajo. Además, si el programa falla, el trabajo de los agentes continúa.

## Qué necesita un proyecto

- Uno o varios agentes con un prompt propio y un trabajo que se repite.
- Alguien que los corrija: otro agente, un programa o una persona.

Es preferible que estos agentes [no lean la memoria de la persona](como-encajan.html#los-agentes-autonomos-y-la-memoria), y al montarlo se propone separarlos.

Funciona con cualquier agente de consola, tanto si los agentes se ejecutan desde un programa como si los pone en marcha otro agente durante la sesión.

## Resultados hasta ahora

Este sistema procede del que utiliza un [diario sobre inteligencia artificial y educación](https://github.com/diarioiaeducativa/periodico) hecho por agentes. Al principio **no mejoró**: con las lecciones al final del prompt, el agente que redacta pasó de 2,15 a 2,10 correcciones por texto. Al colocarlas delante del prompt, con un repaso obligatorio antes de entregar, bajó a **1,36 correcciones por texto** en 14 días y 107 textos.

No todos los errores disminuyen. El de las frases demasiado comprimidas sigue igual, porque la lección buscaba otra causa. Los datos son de un solo proyecto, sin un grupo de comparación, así que indican que el método puede funcionar, pero no lo demuestran. Están publicados en las decisiones [119](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md) y [125](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0125-el-redactor-lee-lo-que-tiene-que-mejorar-antes-de-escribir.md) de ese proyecto.

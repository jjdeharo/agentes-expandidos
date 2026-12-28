# 4. Oficio: corrige otro, la lección va delante y se mide por trabajo hecho

Fecha: 2026-12-28 · Estado: aceptada

## Contexto

El sistema procede del [diario de IA educativa](https://github.com/diarioiaeducativa/periodico),
hecho por agentes (sus ADR 119 y 125). Aquí se generaliza para cualquier proyecto en el
que unos agentes repitan un trabajo.

## Decisión

- **Las lecciones salen de fallos que ha visto otro**: un agente, un programa o la
  persona. Las redacta un agente distinto, en una revisión.
- **Tres veces en 28 días, o una si lo dice la persona.**
- **Cada lección tiene que poder comprobarse** buscando o contando algo en el resultado.
- **Las lecciones van delante del prompt**, con un repaso antes de entregar.
- **Se cuentan los fallos por trabajo**, y cada fuente solo desde que empezó a apuntar.
  Cuatro semanas después, la mitad o menos es que funciona. Con menos de diez trabajos no
  se juzga.
- **Una lección no cambia una norma**, y las normas de la persona, la seguridad, la
  privacidad y el gasto no se tocan sin preguntarle.
- **Si el programa falla, el trabajo sigue.**
- Los apuntes no se versionan, porque pueden citar textos de otras personas.

## Alternativas descartadas

- **Que cada agente escriba sus lecciones.** A los modelos les cuesta corregirse sin
  información externa (Huang y otros, 2024).
- **Contar fallos por semana.** En el proyecto de origen dio por malas semanas en las que
  simplemente se había trabajado más.
- **Retirar una lección cuando el fallo desaparece.** Puede que no ocurra gracias a ella.

## Consecuencias

Exige que alguien corrija y que haya bastantes trabajos. En un proyecto con pocos, las
lecciones pasan mucho tiempo sin juicio.

## Evidencia y validación

En el proyecto de origen, las correcciones por texto pasaron de 2,15 a 2,10 con la hoja
detrás del prompt, y a 1,36 con la hoja delante (14 noches, 107 textos). Las lecciones que
se comprueban al pie de la letra bajaron de 0,74 a 0,10 fallos por texto en las primeras
noches. No hubo grupo de comparación.

Que delante funcione mejor **no es una regla general**, según lo averiguado el
28-12-2026: con muchas instrucciones a la vez suelen fallar más las últimas
([IFScale](https://arxiv.org/abs/2507.11538)), pero en traducción y resumen un estudio
mejoró al ponerlas después del texto ([Post-Ins](https://arxiv.org/abs/2308.12097)).
Además, en el proyecto de origen cambiaron a la vez el sitio y el repaso obligatorio: no
se sabe cuál de los dos lo consiguió. Hipótesis pendiente de comprobar.

El ensayo de esta versión generalizada está en `docs/ensayos.md`.

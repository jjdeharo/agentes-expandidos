---
titulo: Los principios en los que se basa
resumen: Las ideas de la psicología, la neurociencia, la filosofía de la ciencia y la inteligencia artificial que hay detrás de cada pieza.
---
Curiosidad expandida y Oficio expandido aplican de forma práctica varias ideas conocidas. **Los programas no calculan probabilidades ni energía libre**, y los agentes no sienten curiosidad ni sorpresa como una persona. Se utilizan esas palabras porque describen bien la función de cada parte.

## Aprender de los errores de predicción

En 1997, Schultz, Dayan y Montague describieron neuronas de primates cuya actividad parece señalar los errores al predecir una recompensa. Los experimentos de conducta que citan sugieren que se aprende cuando cambian las expectativas. Un resultado previsto enseña poco, mientras que uno inesperado indica que algo de lo que se creía está incompleto.

**En los programas:** el agente escribe su previsión antes de conocer el resultado. Sin ella no habría sorpresa, ya que después de ver un resultado es fácil encontrarlo lógico.

## La curiosidad como falta de información

Según George Loewenstein (1994), la curiosidad aparece cuando una persona percibe que hay una diferencia entre lo que sabe y lo que querría saber. Karl Friston y otros autores (2017) la describen con matemáticas, dentro de la inferencia activa: un organismo busca las observaciones que más reducen su incertidumbre. En este marco, la palabra «sorpresa» indica lo improbable que resulta una observación según el modelo del mundo que tiene ese organismo.

Friston incluye también un proceso que simplifica las explicaciones sin necesidad de datos nuevos, y lo relaciona con el sueño. El documento [Sorpresa y curiosidad: una teoría matemática para la inteligencia natural y la artificial](https://doi.org/10.5281/zenodo.25523931) desarrolla estas ideas con sus fórmulas.

**En los programas:** se apunta la información que falta, y no cualquier tema interesante. Una duda solo entra si se puede resolver y si la respuesta cambiaría algo. Las sorpresas se investigan primero, porque señalan un error en lo que se daba por sabido.

## Intentar demostrar que algo es falso

Para el filósofo Karl Popper, ninguna cantidad de casos favorables demuestra una ley universal, mientras que un solo caso contrario auténtico basta para refutarla. Una teoría es científica si se puede imaginar un resultado que la desmienta. A esta idea se la llama falsación.

**En los programas:**

- Una previsión debe poder fallar. Si todas se cumplen, el informe avisa de que probablemente son demasiado vagas.
- El agente que investiga busca casos en contra de su propia explicación.
- Entre las preguntas a la persona hay un tipo destinado a encontrar el caso que desmentiría una suposición del agente.
- Cada lección de Oficio es una previsión: el error bajará a la mitad. Si no se cumple, la lección se cambia o se retira.

Un caso contrario puede deberse a un error de observación. Por este motivo hacen falta dos sorpresas para que un dato comprobado deje de serlo.

## La corrección, mejor desde fuera

Reflexion, de Shinn y otros autores (2023), mostró que un agente mejora si reflexiona por escrito sobre los resultados de sus intentos y guarda esa reflexión para los siguientes, sin volver a entrenar el modelo. Por su parte, Huang y otros autores (2024) encontraron que los modelos de lenguaje tienen dificultades para corregir sus razonamientos **sin información externa**, y que a veces empeoran al intentarlo.

**En los programas:** las lecciones de Oficio parten de las correcciones de otro agente, de un programa o de una persona. Los apuntes de un agente sobre sí mismo se tratan como pistas por comprobar.

## Medir antes de dar algo por bueno

Una lección puede parecer acertada y no cambiar nada. Oficio compara los errores antes y después de ponerla, y los divide entre los trabajos hechos, porque al trabajar más también se falla más. Aun así, **una bajada no demuestra que se deba a la lección**: puede haber cambiado el modelo o el tipo de trabajo. La revisión obliga a comprobarlo.

## Límites conocidos

- Un agente puede olvidarse de apuntar una sorpresa o escribir una previsión que no arriesga nada.
- Una explicación comprobada puede ser errónea si lo es su fuente.
- Todavía no hay datos suficientes para saber si Curiosidad expandida mejora el trabajo diario. Funciona en las pruebas, y el informe permite observarlo en cada caso.

Las referencias completas están en [Créditos](creditos.html).

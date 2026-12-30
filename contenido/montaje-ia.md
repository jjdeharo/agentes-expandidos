# Montaje y actualización de Agentes expandidos

Instrucciones para el agente de IA que monta o pone al día estas piezas en el
ordenador de una persona. Léelas enteras antes de empezar. La explicación está en
`explicacion/`; los programas y sus plantillas, en `piezas/`.

## Cómo trabajar

- Haz solo las piezas que nombra el prompt. Curiosidad necesita Memoria: si no
  está, móntala también. Oficio no necesita ninguna.
- **Decide tú los detalles técnicos.** Pregunta solo lo que no puedas averiguar, de
  una en una y en palabras corrientes.
- **No se sobrescribe ni se borra nada de la persona.** Antes de cambiar un archivo
  suyo, guarda una copia.
- **Sin gastos**: nada de API de pago ni de servicios nuevos.
- **Lee cada programa antes de ejecutarlo.** Es un solo archivo de Python.
- Háblale en su idioma y cuéntale en una línea por dónde vas.

## 1. Reconocer el ordenador

1. Comprueba que puedes guardar archivos y ejecutar programas en el ordenador de la
   persona. Si eres un chat o trabajas en un ordenador remoto, no sigas: dile que
   necesita un agente instalado en su ordenador, como Claude Code, Codex o
   Antigravity.
2. Hace falta Python 3.9 o posterior. En adelante, `PYTHON` es la ruta completa de
   ese programa.
3. Mira qué hay ya montado. La memoria es una carpeta con `memoria.py`, y la dicen
   las instrucciones generales del agente; Curiosidad, `curiosidad/curiosidad.py`
   dentro de ella; Oficio, `oficio/oficio.py` en un proyecto. Si una pieza ya está,
   sigue su apartado «Actualizar».

## 2. Memoria expandida

Tiene su propio paquete:
https://jjdeharo.github.io/memoria-expandida/memoria-expandida.zip

Descárgalo, descomprímelo en otra carpeta nueva y sigue su `MONTAJE.md`, o su
`ACTUALIZAR.md` si ya estaba. Cuando acabes, vuelve aquí. En adelante, `MEMORIA` es
la ruta completa de su carpeta.

Si la persona ya tiene otra memoria que funciona y no quiere cambiarla, Curiosidad se
puede montar en una carpeta aparte con `crear CARPETA --otra-memoria`. Entonces
adapta sus instrucciones donde nombran el perfil y la bandeja.

## 3. Curiosidad expandida

### Montar

1. Desde la carpeta del paquete:

       PYTHON piezas/curiosidad/curiosidad.py crear MEMORIA

   Crea `MEMORIA/curiosidad`, sin pisar lo que haya. Desde aquí se usa siempre
   `MEMORIA/curiosidad/curiosidad.py`; abajo, `CURIOSIDAD` es esa carpeta.
2. Revisa `CURIOSIDAD/configuracion.json`:
   - `palabras_privadas`: los nombres y apellidos de la persona, de su familia, de
     su centro o empresa, su localidad y los nombres de sus proyectos. Una duda que
     contenga una no sale del ordenador. Propón la lista con lo que diga la memoria y
     enséñasela para que la complete.
   - `programa_claude`: la ruta completa de `claude`. Si no usa Claude Code, déjalo
     vacío: no habrá investigación automática y las dudas se resolverán en las
     sesiones. No la sustituyas por otro agente, porque no se le puede impedir de la
     misma manera que lea el ordenador.
   - `dias_entre_investigaciones`: 2. Si su suscripción es la más básica, 4.
3. Conecta los agentes: `PYTHON CURIOSIDAD/curiosidad.py conectar`. Añade un bloque
   marcado a sus instrucciones generales, con copia de lo anterior.
4. Con Claude Code, añade el recordatorio a `~/.claude/settings.json`, con copia de lo
   anterior y sin quitar otros avisos que haya en `UserPromptSubmit`:

       "hooks": {"UserPromptSubmit": [{"hooks": [
         {"type": "command", "command": "\"PYTHON\" \"CURIOSIDAD/curiosidad.py\" recordar", "timeout": 10}
       ]}]}

   En Windows, escribe las rutas con `/`. Se ejecuta con cada mensaje de la persona y,
   como mucho una vez cada media hora, recuerda al agente que mire si tiene algo que preguntar.
   Comprueba que el archivo sigue siendo un JSON válido.
5. Programa la tarea, aunque no haya Claude Code, porque también mira si hay una
   versión nueva. Se lanza cada media hora y el programa decide si toca.

   **Linux**, en el crontab, sin quitar lo que haya:

       */30 * * * * PYTHON CURIOSIDAD/curiosidad.py investigar >/dev/null 2>&1

   **Mac**, en `~/Library/LaunchAgents/org.agentes-expandidos.curiosidad.plist`, que
   se activa con `launchctl bootstrap gui/$(id -u) RUTA_DEL_PLIST`:

       <?xml version="1.0" encoding="UTF-8"?>
       <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
       <plist version="1.0"><dict>
         <key>Label</key><string>org.agentes-expandidos.curiosidad</string>
         <key>ProgramArguments</key><array>
           <string>PYTHON</string><string>CURIOSIDAD/curiosidad.py</string><string>investigar</string>
         </array>
         <key>RunAtLoad</key><true/>
         <key>StartInterval</key><integer>1800</integer>
       </dict></plist>

   **Windows**, en PowerShell, con `pythonw.exe` para que no se abra una ventana:

       $accion = New-ScheduledTaskAction -Execute "RUTA\pythonw.exe" -Argument '"CURIOSIDAD\curiosidad.py" investigar'
       $cada = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 30)
       $ajustes = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
       Register-ScheduledTask -TaskName "Curiosidad expandida" -Action $accion -Trigger $cada -Settings $ajustes

6. Apunta una duda de verdad, general y sin datos de nadie, que haya salido al
   montarla o en las últimas conversaciones. Mira qué se enviaría con
   `investigar --preparar` e investígala con `investigar --ya`. Puede tardar unos
   minutos. Si falla, el motivo está en `CURIOSIDAD/datos/registro.log`.
7. `PYTHON CURIOSIDAD/curiosidad.py comprobar`, y arregla lo que salga como «FALTA».

### Actualizar

1. Compara `--version` de la instalada y de la del paquete. Si son iguales, díselo y
   pasa a la pieza siguiente. Lee en `NOVEDADES.md` los cambios posteriores.
2. Guarda una copia de `CURIOSIDAD` en otra carpeta y sustituye `curiosidad.py`.
3. Compara `instrucciones.md` e `investigar.md` con las del paquete, donde
   `{CURIOSIDAD}` y `{PYTHON}` son rutas. Incorpora lo nuevo sin quitar lo que se
   haya adaptado. El cuaderno, el archivo y la configuración no se tocan.
4. Pon la versión en `configuracion.json`, ejecuta `conectar` y `comprobar`, y
   cuéntale en tres líneas qué cambia.

### Quitar

`curiosidad.py desconectar`, quitar la tarea programada y el recordatorio de
`settings.json` y, si la persona lo confirma, borrar `CURIOSIDAD`.

## 4. Oficio expandido

### Montar

1. Averigua en qué proyecto va. Tiene que haber al menos un agente con un prompt
   propio que repita un trabajo, y alguien que lo corrija. Si no lo hay, explícaselo
   a la persona y no lo montes: para un agente que hace de todo, basta la memoria.
2. Desde la carpeta del paquete:

       PYTHON piezas/oficio/oficio.py crear PROYECTO

   Crea `PROYECTO/oficio`. Abajo, `OFICIO` es esa carpeta.
3. Describe a los agentes en `OFICIO/oficios.json`. Por ejemplo:

       "memoria": "MEMORIA, o vacío si no hay",
       "agentes": {
         "redactor": {"prompt": "prompts/redactor.md", "tipos": ["frase-larga", "dato-sin-fuente"]},
         "revisor": {"prompt": "prompts/revisor.md", "corrige_a": ["redactor"]}
       }

   `prompt` es la ruta desde el proyecto. `tipos`, los fallos que ya se conocen, con
   nombres cortos y siempre iguales. Pocos y concretos: entre tres y ocho.
4. Conéctalo al trabajo de cada agente. Antes de cambiar un programa suyo, míralo y
   guarda una copia, o haz un commit si usa Git.
   - **Si un programa lanza a los agentes**, el prompt que reciben pasa a ser esto,
     en este orden: la salida de `oficio.py hoja AGENTE antes`, su prompt de siempre
     y la de `oficio.py hoja AGENTE despues`. La respuesta se le da por la entrada a
     `oficio.py recoge AGENTE`. Si en una ejecución hace varios trabajos, `--trabajos
     N`. Las lecciones van **delante**: en el proyecto de
     origen, al final no mejoraron nada. No es una regla general, así que mira la medida.
   - **Si los lanza otro agente en la sesión** (subagentes), escríbele esos mismos
     pasos en las instrucciones del proyecto. Las líneas `APUNTE` y `CORRIGE` de la
     respuesta, las guarda con `recoge`.
   - `hoja`, `recoge` y `trabajo` salen siempre bien, aunque fallen, para no parar el
     trabajo. No conviertas ese fallo en un error del proyecto.
   - **Si un programa ya comprueba algo** (un enlace roto, un texto largo), que lo
     apunte: `oficio.py apunta AGENTE TIPO "qué" --de NOMBRE_DEL_PROGRAMA`.
5. Añade al `AGENTS.md` del proyecto, o a sus instrucciones, estas dos normas con la
   ruta completa: al empezar una sesión, ejecutar `oficio.py aviso` y hacer lo que
   diga; y cuando la persona corrija el trabajo de un agente, apuntarlo con
   `oficio.py apunta AGENTE TIPO "qué ha corregido"`.
6. Si en este ordenador hay una memoria, decide con la persona qué agentes la leen,
   según «Agentes autónomos y memoria», más abajo.
7. Haz un ciclo de verdad con un trabajo real y mira con `apuntes AGENTE` si ha
   quedado algo. Que no haya fallos también vale: comprueba que cuenta el trabajo.
8. `PYTHON OFICIO/oficio.py reglas --fijar`, para guardar el tamaño de los prompts, y
   `comprobar`. Arregla lo que salga como «FALTA».

### Agentes autónomos y memoria

Un agente que habla con la persona, aunque sea a ratos, conserva la memoria. Uno
autónomo es mejor que no la lea, salvo que su tarea trate de los asuntos de la
persona. Dile cuáles son autónomos, propón separarlos y hazlo solo si acepta. En la
orden que los lanza:

- **Claude Code**: `--setting-sources project,local --settings
  '{"autoMemoryEnabled":false}'`. Deja también de leer los ajustes generales de la
  persona: si el agente usaba algún permiso o conector de allí, ponlo en el proyecto.
- **Codex**: la variable `CODEX_HOME` con una carpeta nueva y privada, fuera del
  repositorio. Tiene que iniciar sesión en ella la persona, con `CODEX_HOME=CARPETA codex
  login`. No copies ni enlaces el `auth.json` de siempre: guarda su sesión.
- **Antigravity** (`agy`): la variable `HOME` con una carpeta nueva, y `--no-server`.
  Comprueba que conserva la sesión también desde la tarea programada.
- **Subagentes que lanza otro agente en la sesión**: suelen recibir las mismas
  instrucciones que ella. Para separarlos hay que lanzarlos desde un programa.

Compruébalo desde la carpeta del proyecto, antes y después: pregúntale, sin
herramientas, por una norma del proyecto y por un dato que solo esté en la memoria.
Tiene que conocer la norma y no el dato. Si las opciones han cambiado, míralas en
`--help`.

Esto evita que la lea al empezar, no que abra sus archivos. Si el agente lee textos
de desconocidos, dale solo las herramientas y las carpetas que necesite.

### Las lecciones, al principio

Hasta la primera revisión no habrá lecciones. No las inventes para empezar: salen
de los fallos.

### Actualizar

1. Compara `--version` de la instalada y de la del paquete, y lee `NOVEDADES.md`.
2. Guarda una copia de `OFICIO`, sustituye `oficio.py` y compara `revision.md` con la
   del paquete, sin quitar lo adaptado. Lecciones, apuntes y `oficios.json` se quedan.
3. Pon la versión en `oficios.json` y ejecuta `comprobar`.

### Quitar

Deshacer los cambios del punto 4 y del 5 y, si la persona lo confirma, borrar
`OFICIO`. Si estaba la memoria, borrar también su tarea de `MEMORIA/pendientes`.

## 5. Contárselo a la persona

En pocas líneas: qué has montado y dónde, en qué versión, y que Curiosidad y Oficio
están en pruebas. Qué notará (alguna pregunta al final de una respuesta; un resumen de las
lecciones nuevas), qué sale del ordenador, cómo se pone en pausa y cómo se quita. Lo
que no hayas podido comprobar, dilo. Borra las carpetas de los paquetes.

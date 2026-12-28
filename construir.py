#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Genera la web en _site/ a partir de contenido/ y piezas/.

Cada texto se escribe una vez y sale en tres formas: página HTML para las personas, el
mismo texto en Markdown para la IA y el paquete .zip que descarga el agente que monta las
piezas. Necesita Python y el módulo markdown.

    python3 construir.py
"""
import html
import json
import re
import shutil
import sys
import unicodedata
import zipfile
from pathlib import Path

import markdown

RAIZ = Path(__file__).parent
SITIO = RAIZ / "_site"
URL = "https://jjdeharo.github.io/agentes-expandidos/"
REPO = "https://github.com/jjdeharo/agentes-expandidos"
MEMORIA = "https://jjdeharo.github.io/memoria-expandida/"
NOMBRE = "Agentes expandidos"
LEMA = "Memoria, curiosidad y oficio para los agentes de IA del ordenador"
RESUMEN = ("Tres piezas para que los agentes de IA instalados en el ordenador, como Claude Code, Codex o Antigravity, recuerden lo aprendido, "
           "busquen explicación a sus dudas y corrijan los errores que repiten. Se puede montar una, dos o las tres.")
FECHA_ZIP = (2026, 12, 28, 0, 0, 0)       # fija, para que el mismo contenido dé el mismo archivo

MENU = {"como-encajan": "Cómo encajan", "curiosidad": "Curiosidad", "oficio": "Oficio", "principios": "Principios", "montaje": "Montaje", "novedades": "Novedades"}
PAGINAS = [*MENU, "piezas", "creditos", "privacidad"]

# Letra: (nombre, para qué sirve, estado, nota, página)
PIEZAS = {
    "m": ("Memoria expandida", "Para agentes que ayudan a la persona, en todo o en un ámbito concreto: recuerdan sus criterios y los datos ya conocidos.", "Estable", "", MEMORIA),
    "c": ("Curiosidad expandida", "Apunta dudas y sorpresas, y busca su explicación.", "En pruebas", "Necesita la memoria.", "curiosidad.html"),
    "o": ("Oficio expandido", "Para agentes autónomos: aprenden de los errores que repiten en su trabajo.", "En pruebas", "Se monta en un proyecto.", "oficio.html"),
}
VENTAJAS = {
    "Memoria expandida: un compañero de trabajo": (
        "El agente se convierte en un auténtico compañero: no hay que explicarle cada vez lo que se está haciendo, porque ya lo sabe.",
        "Lo que aprende un agente lo saben los demás, aunque sean de distintas empresas.",
        "Una corrección hecha una vez vale para los trabajos siguientes."),
    "Curiosidad expandida: un compañero que sabe lo que no sabe": (
        "No da por hecho lo que solo supone: cuando ignora algo, lo apunta y lo averigua, y así se evitan errores que parecen aciertos.",
        "Si algo no sale como esperaba, busca el motivo, para no volver a tropezar con lo mismo.",
        "Con el tiempo sabe más de los temas en los que trabaja la persona, y le pregunta solo lo que no puede averiguar."),
    "Oficio expandido: un experto en su tarea": (
        "El agente aprende de sus errores: los que se repiten se convierten en lecciones que lee antes de empezar.",
        "Se mide si cada lección funciona, y la que no sirve se cambia o se retira.",
        "Cada agente se especializa en lo suyo, porque recibe solo sus lecciones."),
}
COMBINACIONES = ("m", "o", "mc", "mo", "mco")
PROGRAMAS = {"curiosidad": RAIZ / "piezas/curiosidad/curiosidad.py", "oficio": RAIZ / "piezas/oficio/oficio.py"}
VERSIONES = {k: re.search(r'^VERSION = "(.+)"', f.read_text(encoding="utf-8"), re.M).group(1) for k, f in PROGRAMAS.items()}
ARCHIVOS = (
    ("Curiosidad expandida", {
        "curiosidad/curiosidad.py": "El programa. Guarda el cuaderno, lanza las investigaciones y comprueba que todo funciona.",
        "curiosidad/plantillas/instrucciones.md": "Las leen todos los agentes al empezar: cuándo se apunta una duda, una previsión o una pregunta.",
        "curiosidad/plantillas/investigar.md": "El prompt del agente que investiga en internet."}),
    ("Oficio expandido", {
        "oficio/oficio.py": "El programa. Guarda los apuntes y las lecciones, y mide los errores por trabajo hecho.",
        "oficio/plantillas/revision.md": "Las instrucciones del agente que revisa los errores y escribe las lecciones."}),
)
AVISO_CHAT = ('<strong>No sirve para los chats</strong>, como ChatGPT, Claude o Gemini en el navegador o en el móvil. El prompt se copia en un '
              '<a href="montaje.html">agente instalado en el ordenador</a>.')

ICONOS = {  # Lucide, licencia ISC
    "copiar": '<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    "hecho": '<path d="M20 6 9 17l-5-5"/>',
    "contraste": '<circle cx="12" cy="12" r="10"/><path d="M12 18a6 6 0 0 0 0-12v12z" fill="currentColor"/>',
    "descargar": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
}
MARCA = ('<svg class="marca" viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="18" width="26" height="11" rx="3.4" fill="#7c5bd0"/>'
         '<circle cx="9.5" cy="9.5" r="6.5" fill="#f0a500"/><rect x="18" y="3.4" width="12" height="12" rx="3" fill="#22a657"/></svg>')


def enumerar(nombres):
    return nombres[0] if len(nombres) == 1 else ", ".join(nombres[:-1]) + (" e " if nombres[-1][0] in "Ii" else " y ") + nombres[-1]


def prompt(letras):
    varias = len(letras) > 1
    return (f"Monta en este ordenador {enumerar([PIEZAS[x][0] for x in letras])}, de la web {NOMBRE}, o {'ponlas' if varias else 'ponla'} al día si ya {'están' if varias else 'está'}. "
            "Si no puedes guardar archivos ni ejecutar programas en este ordenador, no sigas y dímelo. "
            f"Descarga {URL}agentes-expandidos.zip, descomprímelo en una carpeta nueva, lee entero el archivo MONTAJE.md y sigue sus pasos. "
            "Revisa cada programa antes de ejecutarlo, conserva todo lo mío y pregúntame solo los datos que no puedas saber.")


def icono(nombre):
    return (f'<svg class="icono" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICONOS[nombre]}</svg>')


def leer(nombre):
    """(datos de la cabecera, texto) de una página de contenido/."""
    texto = (RAIZ / "contenido" / f"{nombre}.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    return (dict(re.findall(r"^(\w+): (.+)$", m[1], re.M)), texto[m.end():]) if m else ({}, texto)


# ---------------------------------------------------------------- piezas de HTML
def slug(texto, separador="-"):
    texto = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", separador, texto).strip(separador)


def externos(h):
    return re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)


def a_html(texto):
    h = externos(markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc"], extension_configs={"toc": {"slugify": slug}}))
    h = re.sub(r"<table>(?=\s*<thead>\s*<tr>\s*<th[^>]*>(.*?)</th>)", r'<div class="tabla" tabindex="0" role="region" aria-label="Tabla: \1"><table>', h).replace("</table>", "</table></div>")
    return h.replace("<pre>", '<pre tabindex="0">')


def boton_copiar(ident):
    return (f'<button type="button" class="copiar solo-js" data-copiar="{ident}" data-copiado="Copiado" data-error="No se ha podido copiar">'
            f'{icono("copiar")}{icono("hecho")}<span>Copiar</span></button>')


def selector():
    """Las casillas y el prompt que corresponde a lo marcado. Funciona sin JavaScript, con estilos."""
    casillas = "".join(
        f'<div class="opcion"><label><input type="checkbox" id="p-{x}"{" checked" if x == "m" else ""}><span class="ficha"><span class="nombre">{nombre}</span>'
        f'<span class="estado{" pruebas" if estado == "En pruebas" else ""}">{estado}</span><span class="para">{para}{" " + nota if nota else ""}</span></span></label></div>'
        for x, (nombre, para, estado, nota, _) in PIEZAS.items())
    cajas = "".join(f'<div class="caja caja-{x}"><div class="prompt"><div class="prompt-cab"><h2>Prompt</h2>{boton_copiar("prompt-" + x)}</div><p id="prompt-{x}">{html.escape(prompt(x))}</p></div></div>'
                    for x in COMBINACIONES)
    return (f'<div class="selector"><fieldset class="piezas"><legend>Piezas que se quieren montar o actualizar</legend>{casillas}</fieldset>'
            f'<p class="aviso">{AVISO_CHAT}</p><div class="cajas">{cajas}<div class="caja caja-nada"><p class="nota">Para ver el prompt hay que marcar al menos una pieza.</p></div></div></div>')


def dibujo():
    """Las tres piezas y la información que se pasan."""
    def caja(x, y, ancho, clase, titulo, texto, destino):
        fuera = ' target="_blank" rel="noopener"' if destino.startswith("http") else ""
        return (f'<a href="{destino}"{fuera}><rect class="{clase}" x="{x}" y="{y}" width="{ancho}" height="66" rx="14"/>'
                f'<text class="t" x="{x + ancho / 2}" y="{y + 29}">{titulo}</text><text x="{x + ancho / 2}" y="{y + 50}">{texto}</text></a>')
    return ('<figure class="nube"><svg class="encaje" viewBox="0 0 380 262" role="group" aria-label="Relación entre las tres piezas">'
            '<defs><marker id="punta" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z"/></marker></defs>'
            + caja(4, 28, 146, "d-c", "Curiosidad", "dudas y sorpresas", "curiosidad.html") + caja(230, 28, 146, "d-o", "Oficio", "errores repetidos", "oficio.html")
            + caja(40, 190, 300, "d-m", "Memoria", "criterios y datos conocidos", MEMORIA)
            + '<path class="f" d="M224 61H158"/><text x="190" y="18">errores sin explicar</text>'
            '<path class="f" d="M77 100V184"/><text class="i" x="86" y="138">preferencias</text><text class="i" x="86" y="155">de la persona</text>'
            '<path class="f" d="M303 100V184"/><text class="d" x="294" y="138">revisiones</text><text class="d" x="294" y="155">pendientes</text></svg></figure>')


def actual(si):
    return ' aria-current="page"' if si else ""


def plantilla(nombre, titulo, resumen, cuerpo, clase=""):
    archivo = "" if nombre == "index" else f"{nombre}.html"
    enlaces = "".join(f'<li><a href="{p}.html"{actual(p == nombre)}>{t}</a></li>' for p, t in MENU.items())
    pestana = f"{NOMBRE}. {LEMA}" if nombre == "index" else f"{titulo} | {NOMBRE}"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{pestana}</title>
<meta name="description" content="{html.escape(resumen)}">
<link rel="canonical" href="{URL}{archivo}">
<link rel="alternate" type="text/markdown" href="{nombre}.md" title="Esta página en Markdown">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NOMBRE}">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(resumen)}">
<meta property="og:url" content="{URL}{archivo}">
<meta property="og:image" content="{URL}recursos/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Curiosidad y Oficio se apoyan en la Memoria y se pasan información">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="recursos/favicon.svg" type="image/svg+xml">
<link rel="preload" href="recursos/fuentes/nunito-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="recursos/estilos.css">
<script>(function(d){{d.classList.add("js");var t=null,k="agentes-expandidos:tema";try{{var n=performance.getEntriesByType("navigation")[0];if(document.referrer.indexOf(location.origin+"/")!==0||n&&n.type==="reload")sessionStorage.removeItem(k);t=sessionStorage.getItem(k)}}catch(e){{}}d.dataset.theme=t||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")}})(document.documentElement)</script>
<script src="recursos/web.js" defer></script>
</head>
<body class="{clase}">
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera"><div class="ancho">
<a class="sitio" href="./">{MARCA}<span>{NOMBRE}</span></a>
<nav aria-label="Secciones"><ul>{enlaces}</ul></nav>
<div class="ajustes"><button type="button" class="tema solo-js" aria-label="Cambiar entre tema claro y oscuro" title="Cambiar entre tema claro y oscuro">{icono("contraste")}</button></div>
</div></header>
<main id="contenido">
{cuerpo}
</main>
<footer><div class="ancho">
<p>© 2026 <a href="https://jjdeharo.github.io/" target="_blank" rel="noopener">Juan José de Haro</a>. Programas: <a href="https://www.gnu.org/licenses/agpl-3.0.html" target="_blank" rel="noopener">AGPL v3</a>. Textos: <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.es" target="_blank" rel="noopener">CC BY-SA 4.0</a>. Hecho con IA, <a href="https://jjdeharo.github.io/miae/?nivel=4" target="_blank" rel="noopener">nivel 4 del MIAE</a>.</p>
<ul><li><a href="piezas.html">Archivos</a></li><li><a href="creditos.html">Créditos</a></li><li><a href="privacidad.html">Privacidad</a></li><li><a href="{nombre}.md">Esta página en Markdown</a></li></ul>
</div></footer>
</body>
</html>
"""


def ventajas():
    """Lo que aporta cada pieza, con su dibujo y el enlace a su página."""
    def bloque(letra, titulo, lista):
        pieza, lema = titulo.split(": ")
        dibujo = (RAIZ / "contenido/dibujos" / f"{pieza.split()[0].lower()}.svg").read_text(encoding="utf-8").strip()
        enlace = externos(f'<a href="{PIEZAS[letra][4]}" aria-label="Más sobre {pieza}">Más sobre {pieza.split()[0]}</a>')
        return f'<section class="ventaja">{dibujo}<h2>{pieza}: <span>{lema}</span></h2><ul>{"".join(f"<li>{x}</li>" for x in lista)}</ul>{enlace}</section>'
    return "\n".join(bloque(x, *y) for x, y in zip(PIEZAS, VENTAJAS.items()))


def portada():
    return plantilla("index", NOMBRE, RESUMEN, f"""<section class="cielo"><div class="ancho portada">
<div class="presenta">
<h1>{NOMBRE}</h1>
<p class="lema">{LEMA}</p>
<p>{RESUMEN}</p>
</div>
<div class="ventajas">
{ventajas()}
</div>
{selector()}
</div></section>""", "inicio")


def lista_piezas():
    salida = [f'<p><a class="boton" href="agentes-expandidos.zip" download>{icono("descargar")}Descargar todo en un paquete</a></p>']
    for grupo, archivos in ARCHIVOS:
        salida.append(f'<h2 id="{slug(grupo)}">{grupo}</h2>')
        for ruta, desc in archivos.items():
            nombre, texto = ruta.rsplit("/", 1)[1], (RAIZ / "piezas" / ruta).read_text(encoding="utf-8")
            ident = slug(nombre)
            salida.append(f'<details class="pieza" id="{ident}"><summary><code>{nombre}</code><span>{desc}</span></summary><div class="pieza-cuerpo"><p class="acciones">{boton_copiar("t-" + ident)}'
                          f'<a class="boton discreto" href="piezas/{ruta}" download>{icono("descargar")}Descargar</a></p><pre tabindex="0" id="t-{ident}">{html.escape(texto)}</pre></div></details>')
    return "\n".join(salida)


def montaje_plegado():
    texto = leer("montaje-ia")[1]
    cuerpo = re.sub(r"<(/?)h(\d)( id=\"[^\"]*\")?", lambda m: f"<{m[1]}h{min(int(m[2]) + 1, 6)}", a_html(texto.split("\n", 1)[1]))
    return ('<details class="pieza"><summary><code>MONTAJE.md</code><span>Instrucciones completas para el agente.</span></summary>'
            f'<div class="pieza-cuerpo texto-ia"><p class="acciones"><a class="boton discreto" href="montaje-ia.md" download="MONTAJE.md">{icono("descargar")}Descargar</a></p>{cuerpo}</div></details>')


def pagina(nombre):
    datos, texto = leer(nombre)
    cuerpo = a_html(texto)
    for marca, contenido in {"selector": selector, "dibujo": dibujo, "montaje-ia": montaje_plegado, "piezas": lista_piezas}.items():
        if f"<!-- {marca} -->" in cuerpo:
            cuerpo = cuerpo.replace(f"<!-- {marca} -->", contenido())
    return plantilla(nombre, datos["titulo"], datos["resumen"], f'<div class="ancho"><article class="texto"><h1>{datos["titulo"]}</h1>\n{cuerpo}</article></div>')


# ------------------------------------------------------------- Markdown y paquete
def en_markdown(nombre):
    datos, texto = leer(nombre)
    if not datos:
        return texto
    prompts = "\n\n".join(f"**{enumerar([PIEZAS[x][0] for x in letras])}**\n\n```\n{prompt(letras)}\n```" for letras in COMBINACIONES)
    aviso = re.sub(r"</?strong>", "**", re.sub(r"<a [^>]+>(.*?)</a>", r"\1", AVISO_CHAT))
    piezas = "\n\n".join(f"## {g}\n\n" + "\n".join(f"- [{r.rsplit('/', 1)[1]}](piezas/{r}): {d}" for r, d in a.items()) for g, a in ARCHIVOS)
    for marca, contenido in {
        "selector": f"{aviso}\n\n{prompts}", "dibujo": "Curiosidad y Oficio se apoyan en la Memoria, y Oficio pasa a Curiosidad los errores que no sabe explicar.",
        "montaje-ia": "Están en [montaje-ia.md](montaje-ia.md), que en el paquete se llama `MONTAJE.md`.",
        "piezas": f"Todo junto: [agentes-expandidos.zip](agentes-expandidos.zip).\n\n{piezas}"}.items():
        texto = texto.replace(f"<!-- {marca} -->", contenido)
    texto = re.sub(r"\]\(([a-z-]+)\.html\)", r"](\1.md)", texto).strip()
    return f"# {datos['titulo']}\n\n{texto}\n"


def indice_ia():
    paginas = "\n".join(f"- [{leer(p)[0]['titulo']}]({URL}{p}.md): {leer(p)[0]['resumen']}" for p in PAGINAS)
    aporta = "\n\n".join(f"**{x}**\n\n" + "\n".join(f"- {y}" for y in l) for x, l in VENTAJAS.items())
    return f"""# {NOMBRE}

> {LEMA}. {RESUMEN} De Juan José de Haro.

Versiones: Curiosidad expandida {VERSIONES["curiosidad"]} y Oficio expandido {VERSIONES["oficio"]}, en pruebas. Memoria expandida tiene su propia web.

Si te han pedido montar o poner al día alguna pieza, descarga el paquete con curl o una herramienta que guarde el archivo, y lee sus archivos en el disco. Algunas herramientas de lectura web resumen las páginas, y el montaje necesita el texto completo.

- [Paquete completo]({URL}agentes-expandidos.zip): los programas, las plantillas y la documentación
- [MONTAJE.md]({URL}montaje-ia.md): instrucciones para montar y actualizar, incluidas en el paquete
- [Memoria expandida]({MEMORIA}index.md): índice de la web de la memoria
- [Repositorio]({REPO}): el código

## Qué aporta cada pieza

{aporta}

## Páginas

{paginas}
"""


LEEME = f"""# {NOMBRE}

- `MONTAJE.md`: instrucciones para el agente que monta o actualiza las piezas.
- `NOVEDADES.md`: cambios de cada versión.
- `explicacion/`: cómo funciona cada pieza y en qué se basa.
- `piezas/curiosidad`: Curiosidad expandida {VERSIONES["curiosidad"]}, en pruebas.
- `piezas/oficio`: Oficio expandido {VERSIONES["oficio"]}, en pruebas.

Memoria expandida se descarga de su web: {MEMORIA}

Programas: AGPL v3 o posterior. Textos y plantillas: CC BY-SA 4.0.
"""


def paquete():
    explicacion = ("como-encajan", "curiosidad", "oficio", "principios", "privacidad", "creditos")

    def enlaces(texto):         # en el paquete, las demás páginas están en la web
        return re.sub(r"\]\(([a-z-]+)\.md\)", lambda m: m[0] if m[1] in explicacion else f"]({URL}{m[1]}.md)", texto)
    archivos = {"LEEME.md": LEEME, "MONTAJE.md": leer("montaje-ia")[1], "NOVEDADES.md": en_markdown("novedades"),
                **{x: (RAIZ / x).read_text(encoding="utf-8") for x in ("LICENSE", "LICENSE-CONTENIDOS")},
                **{f"explicacion/{p}.md": enlaces(en_markdown(p)) for p in explicacion},
                **{f"piezas/{r}": (RAIZ / "piezas" / r).read_text(encoding="utf-8") for _, a in ARCHIVOS for r in a}}
    with zipfile.ZipFile(SITIO / "agentes-expandidos.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, texto in archivos.items():
            info = zipfile.ZipInfo(nombre, FECHA_ZIP)
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, texto)


def enlaces_rotos():
    rotos = []
    for r in [x for x in SITIO.rglob("*") if x.suffix in (".html", ".md") and "piezas" not in x.relative_to(SITIO).parts[:-1]]:
        texto = r.read_text(encoding="utf-8")
        for destino in re.findall(r'(?:href|src)="([^"]+)"' if r.suffix == ".html" else r"\]\(([^)\s]+)\)", texto):
            if re.match(r"(https?:|mailto:)", destino):
                continue
            camino, _, ancla = destino.partition("#")
            final = r.parent / camino if camino else r
            final = final / "index.html" if final.is_dir() else final
            if not final.exists() or ancla and final.suffix == ".html" and f'id="{ancla}"' not in final.read_text(encoding="utf-8"):
                rotos.append(f"{r.relative_to(SITIO)} → {destino}")
    return rotos


def main():
    novedades = leer("novedades")[1]
    for clave, titulo in (("curiosidad", "Curiosidad expandida"), ("oficio", "Oficio expandido")):
        if re.search(rf"^## {titulo} (\S+)", novedades, re.M)[1] != VERSIONES[clave]:
            sys.exit(f"Falta la versión {VERSIONES[clave]} de {titulo} en las novedades")
    shutil.rmtree(SITIO, ignore_errors=True)
    shutil.copytree(RAIZ / "recursos", SITIO / "recursos")
    for _, archivos in ARCHIVOS:
        for r in archivos:
            (SITIO / "piezas" / r).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(RAIZ / "piezas" / r, SITIO / "piezas" / r)
    paquete()
    salida = {"index.html": portada(), "index.md": indice_ia(), "llms.txt": indice_ia(), "montaje-ia.md": leer("montaje-ia")[1], ".nojekyll": "",
              # Lo leen los programas instalados para saber si hay una versión nueva: no cambiar la ruta ni el formato (ADR 1).
              "version.json": json.dumps(VERSIONES) + "\n"}
    for p in PAGINAS:
        salida.update({f"{p}.html": pagina(p), f"{p}.md": en_markdown(p)})
    direcciones = "".join(f"<url><loc>{URL}{'' if p == 'index' else p + '.html'}</loc></url>" for p in ["index", *PAGINAS])
    salida["sitemap.xml"] = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{direcciones}</urlset>'
    for nombre, texto in salida.items():
        (SITIO / nombre).write_text(texto, encoding="utf-8")
    rotos = enlaces_rotos()
    if rotos:
        sys.exit("Enlaces rotos:\n" + "\n".join(rotos))
    print(f"{len(PAGINAS) + 1} páginas en {SITIO}")


if __name__ == "__main__":
    main()

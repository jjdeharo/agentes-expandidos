# Agentes expandidos

Memoria, curiosidad y oficio para los agentes de inteligencia artificial del ordenador
(Claude Code, Codex y Antigravity). Se puede montar una pieza, dos o las tres.

**Web:** https://jjdeharo.github.io/agentes-expandidos/

| Pieza | Para qué sirve | Estado |
|---|---|---|
| [Memoria expandida](https://github.com/jjdeharo/memoria-expandida) | Recuerda los criterios de la persona y los datos ya conocidos. Tiene su propio repositorio | Estable |
| Curiosidad expandida | Apunta dudas y sorpresas, y busca su explicación | 0.3.1, en pruebas |
| Oficio expandido | Convierte en lecciones los errores que se repiten en un trabajo, y mide si funcionan | 0.1, en pruebas |

**No sirve para los chats**, como ChatGPT, Claude o Gemini en el navegador o en el móvil.
En la [web](https://jjdeharo.github.io/agentes-expandidos/) se marcan las piezas y se copia
el prompt en un agente instalado en el ordenador.

Las ideas en las que se basan, con sus fuentes, están en
[Los principios](https://jjdeharo.github.io/agentes-expandidos/principios.html).

## Organización del repositorio

| Carpeta o archivo | Contenido |
|---|---|
| `piezas/` | Los dos programas y las instrucciones que se instalan |
| `contenido/` | Los textos de la web. `montaje-ia.md` son las instrucciones para la IA (`MONTAJE.md` en el paquete) |
| `recursos/` | Estilos, tipografía e imágenes de la web |
| `construir.py` | Genera en `_site/` la web, los textos en Markdown y el paquete |
| `pruebas/` | Pruebas de los programas |
| `docs/` | Registro de decisiones y ensayos |

```bash
pip install markdown
python3 construir.py
python3 -m unittest discover pruebas
```

## Licencias

Programas: [AGPL v3 o posterior](LICENSE). Textos y plantillas:
[CC BY-SA 4.0](LICENSE-CONTENIDOS). © 2026 [Juan José de Haro](https://jjdeharo.github.io/).

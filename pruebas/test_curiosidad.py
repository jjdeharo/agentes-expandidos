# SPDX-License-Identifier: AGPL-3.0-or-later
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).parent.parent
PROGRAMA = RAIZ / "piezas/curiosidad/curiosidad.py"


class Curiosidad(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.casa = Path(self.t.name).resolve() / "zutanito"
        self.mem = self.casa / "mi memoria"
        self.mem.mkdir(parents=True)
        (self.mem / "memoria.py").touch()
        (self.casa / ".claude").mkdir()
        (self.casa / ".codex").mkdir()
        self.env = {**os.environ, "HOME": str(self.casa), "USERPROFILE": str(self.casa), "PYTHONIOENCODING": "utf-8"}
        for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_CONFIG_DIR", "CODEX_HOME", "CURIOSIDAD_EXPANDIDA"):
            self.env.pop(k, None)
        self.lanza(PROGRAMA, "crear", str(self.mem))
        self.dir = self.mem / "curiosidad"
        s = importlib.util.spec_from_file_location("curiosidad", self.dir / "curiosidad.py")
        self.m = importlib.util.module_from_spec(s)
        s.loader.exec_module(self.m)
        c = json.loads((self.dir / "configuracion.json").read_text(encoding="utf-8"))
        c.update(palabras_privadas=["Fulanita Pérez"], avisar_de_versiones=False)
        (self.dir / "configuracion.json").write_text(json.dumps(c), encoding="utf-8")

    def tearDown(self):
        self.t.cleanup()

    def lanza(self, programa, *a, bien=True):
        p = subprocess.run([sys.executable, str(programa), *a], capture_output=True, text=True, encoding="utf-8", env=self.env)
        self.assertEqual(p.returncode == 0, bien, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def c(self, *a, bien=True):
        return self.lanza(self.dir / "curiosidad.py", *a, bien=bien)

    def d(self):
        return json.loads((self.dir / "cuaderno.json").read_text(encoding="utf-8"))

    def indice(self):
        return (self.dir / "indice.md").read_text(encoding="utf-8")

    def test_crear_no_pisa_y_pide_la_memoria(self):
        (self.dir / "instrucciones.md").write_text("mío", encoding="utf-8")
        self.lanza(PROGRAMA, "crear", str(self.mem))
        self.assertEqual((self.dir / "instrucciones.md").read_text(encoding="utf-8"), "mío")
        self.lanza(PROGRAMA, "crear", str(self.casa), bien=False)

    def test_una_duda_repetida_importa_mas(self):
        self.c("apuntar", "¿Por qué se pierden las tildes al convertir un PDF?")
        self.c("apuntar", "¿Por qué al convertir un PDF se pierden las tildes?")
        self.assertEqual([x["interes"] for x in self.d()["dudas"]], [3])

    def test_lo_personal_no_sale(self):
        for t in ("¿Por qué falla el correo de ana@ejemplo.org?", "¿Qué hay en /home/ana/notas?", "¿Dónde nació Fulanita Perez?",
                  "¿De quién es el 612 345 678?", "¿Qué hace zutanito con esto?", r"¿Por qué no se abre C:\Users\ana\x?", "¿Vale el DNI 12345678Z?"):
            self.assertIn("No se investigará", self.c("apuntar", t), t)
        self.assertIn("No hay ninguna duda", self.c("investigar", "--ya"))
        self.c("apuntar", "¿Por qué algunas letras con tilde ocupan dos caracteres?")
        prompt = self.c("investigar", "--preparar")
        self.assertIn("ocupan dos caracteres", prompt)
        for t in ("ana", "612", "Fulanita"):
            self.assertNotIn(t, prompt.split("LO QUE YA SE SABE")[0].split("LA DUDA")[1])

    def test_una_nota_personal_no_acompana_a_la_duda(self):
        with self.m.Cuaderno() as c:
            x, _ = c.apuntar("¿Por qué falla la conversión de letras?")
            x["notas"] = ["Pasa con el archivo de Fulanita Pérez", "Pasa con las tildes"]
        p = self.c("investigar", "--preparar")
        self.assertIn("Pasa con las tildes", p)
        self.assertNotIn("Fulanita", p)

    def test_sorpresa(self):
        self.c("ficha", "Los PDF guardan las letras como dibujos", "Por eso se pierden.", "--seguridad", "comprobado", "--fuente", "https://a.example")
        self.c("esperar", "Este PDF perderá las tildes", "--ficha", "1")
        self.assertIn("Previsiones sin resultado", self.indice())
        self.c("resultado", "2", "no", "Las conserva todas")
        d = self.d()
        self.assertEqual(d["fichas"][0]["seguridad"], "comprobado")      # un caso no la tumba
        self.assertTrue(d["dudas"][0]["sorpresa"])
        self.assertIn("(en duda)", self.indice())
        self.c("sorpresa", "Otro también las conserva", "--ficha", "1")
        self.assertEqual(self.d()["fichas"][0]["seguridad"], "suposicion")
        self.c("resultado", "2", "si", "Cambio de idea", bien=False)     # la previsión no se reescribe

    def test_la_sorpresa_de_un_trabajo_no_se_busca_en_internet(self):
        self.c("sorpresa", "Ha fallado en Mac", "--esperaba", "Fallaría en Windows")
        self.assertIn("No hay ninguna duda", self.c("investigar", "--ya"))

    def test_sin_fuente_no_esta_comprobado(self):
        self.assertIn("suposicion", self.c("ficha", "Algo", "Porque sí", "--seguridad", "comprobado"))

    def salida(self, r, leidas=()):
        l = []
        for i, u in enumerate(leidas):
            l += [{"type": "assistant", "message": {"content": [{"type": "tool_use", "id": f"t{i}", "name": "WebFetch", "input": {"url": u}}]}},
                  {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{i}", "is_error": "mal" in u}]}}]
        return "\n".join(json.dumps(x) for x in [*l, {"type": "result", "result": "```json\n" + json.dumps(r) + "\n```", "total_cost_usd": .1}])

    def test_investigar(self):
        self.c("apuntar", "¿Por qué algunas letras ocupan dos caracteres?")
        r = {"resultado": "resuelta", "explicacion": "Hay dos formas.", "seguridad": "comprobado", "fuentes": ["https://www.a.example/x/", "https://mal.example", "https://no-leida.example"]}
        leido, leidas, coste = self.m.interpretar(self.salida(r, ["https://a.example/x", "https://mal.example"]))
        self.assertEqual((leido["resultado"], leidas, coste), ("resuelta", {"https://a.example/x"}, .1))
        with self.m.Cuaderno() as c:
            self.m.aplicar(c, {"id": 1}, leido, leidas)
        f, = self.d()["fichas"]
        self.assertEqual((f["seguridad"], f["fuentes"], f["origen"]), ("comprobado", ["https://a.example/x"], "internet"))
        self.assertEqual(self.d()["dudas"], [])
        self.assertNotIn("Hay dos formas", self.indice())                # el texto de internet no entra en lo que se lee siempre

    def test_sin_abrir_la_fuente_es_suposicion(self):
        self.c("apuntar", "¿Por qué algunas letras ocupan dos caracteres?")
        with self.m.Cuaderno() as c:
            self.m.aplicar(c, {"id": 1}, {"resultado": "resuelta", "explicacion": "x", "seguridad": "comprobado", "fuentes": ["https://no.example"]}, set())
        self.assertEqual(self.d()["fichas"][0]["seguridad"], "suposicion")

    def test_dos_intentos(self):
        self.c("apuntar", "¿Por qué algunas letras ocupan dos caracteres?")
        for _ in range(2):
            with self.m.Cuaderno() as c:
                self.assertEqual(c.siguiente()["id"], 1)
                self.m.aplicar(c, {"id": 1}, {"resultado": "sin_resolver", "explicacion": "He mirado aquí"}, set())
        with self.m.Cuaderno() as c:
            self.assertIsNone(c.siguiente())
        self.assertIn("quizá la persona lo sepa", self.indice())

    def test_la_respuesta_rara_no_rompe_nada(self):
        for s in ("", "hola", '{"type": "result", "result": "no sé"}', "[]", '{"type": "result", "result": "{mal}"}'):
            self.assertIsNone(self.m.interpretar(s)[0])

    def test_preguntas(self):
        self.c("preguntar", "¿Cómo guardas las copias?")
        self.c("preguntar", "¿Qué te hace falta para dar clase?", "--motivo", "necesidad")
        self.c("preguntar", "¿Cómo guardas tus copias?", bien=False)
        self.assertIn(f"a partir del {date.today()}", self.indice())
        self.c("preguntar", "¿Imprimes en color?")
        self.c("preguntada", "1")
        self.assertIn("Ya estaba", self.c("preguntada", "1"))            # repetirla en el mensaje final no cuenta otra vez
        self.c("preguntada", "2")                                        # caben dos en una hora
        self.assertIn("dentro de", self.c("preguntada", "3", bien=False))
        self.assertIn("todavía", self.c("preguntar", "¿Usas pizarra digital?", "--hecha"))
        self.assertEqual(self.d()["preguntas"][-1]["estado"], "espera")
        self.c("respuesta", "1", "En un disco")
        self.assertEqual(self.d()["fichas"][0]["seguridad"], "experiencia")
        with self.m.Cuaderno() as c:
            for x in c.d["preguntas"]:
                if "momento" in x:
                    x["momento"] -= 3601
        self.c("preguntada", "3")                                        # pasada la hora, aunque la 2 siga sin contestar
        self.assertIn("anotada como hecha", self.c("preguntar", "¿Tienes impresora 3D?", "--hecha"))
        self.assertEqual(self.d()["preguntas"][-1]["estado"], "hecha")

    def test_el_silencio_no_retrasa_y_la_persona_manda(self):
        with self.m.Cuaderno() as c:
            c.d["preguntas"] = [{"id": i, "estado": "hecha", "hecha": (date.today() - timedelta(i)).isoformat()} for i in range(5)]
            self.assertEqual(c.desde_cuando(), date.today())
            c.conf["ritmo"] = "menos"
            self.assertEqual(c.desde_cuando(), date.today() + timedelta(2))
            c.d["preguntas"] = [{"id": i, "estado": "hecha", "hecha": date.today().isoformat(), "momento": self.m.time.time()} for i in range(5)]
            c.conf["ritmo"] = "normal"
            self.assertIn(c.minutos(), (60, 61))
            c.conf["ritmo"] = "mas"
            self.assertEqual(c.cuando(), "")
            c.d["preguntas"] = []
        self.c("preguntar", "¿Cómo guardas las copias?")
        self.c("ritmo", "--dias", "3")
        self.assertIn(f"a partir del {date.today() + timedelta(3)}", self.indice())
        self.c("preguntada", "1", bien=False)
        self.c("ritmo", "normal")
        self.c("preguntada", "1")
        self.c("ritmo", "--dias", "2")                                           # «ahora no» a la pregunta: vuelve a esperar
        self.assertEqual(self.d()["preguntas"][0]["estado"], "espera")
        self.assertNotIn("momento", self.d()["preguntas"][0])
        self.assertIn(f"a partir del {date.today() + timedelta(2)}", self.indice())
        self.c("ritmo", "mas")                                                   # lo último que dice la persona manda
        self.assertIn(f"a partir del {date.today()}", self.indice())
        self.c("ritmo", "--dias", "0", bien=False)

    def test_repite_en_la_misma_sesion(self):
        def recuerda(sesion):
            r = self.dir / "datos/recordatorios.json"
            r.write_text(json.dumps({sesion: int(self.m.time.time()) - 1801}), encoding="utf-8")
            p = subprocess.run([sys.executable, str(self.dir / "curiosidad.py"), "recordar"], input=json.dumps({"session_id": sesion}), capture_output=True, text=True, encoding="utf-8", env=self.env)
            return json.loads(p.stdout)["hookSpecificOutput"]["additionalContext"] if p.stdout else ""
        self.env["CLAUDE_CODE_SESSION_ID"] = "a"
        self.c("preguntar", "¿Cómo guardas las copias?", "--hecha")
        self.c("preguntar", "¿Imprimes en color?", "--hecha")
        self.assertEqual(recuerda("a"), "")                              # acaba de hacerlas, y ya no caben más en esta hora
        with self.m.Cuaderno() as c:
            for x in c.d["preguntas"]:
                x["momento"] -= 700
        self.assertIn("1, «¿Cómo guardas las copias?»; 2, «¿Imprimes", recuerda("a"))
        self.assertNotIn("preguntar", recuerda("a"))
        self.assertEqual(recuerda("b"), "")
        self.c("respuesta", "1", "En un disco")
        self.assertNotIn("copias", recuerda("a"))
        self.c("callar", "2", "Ha dicho que la deje")
        self.assertEqual(recuerda("a"), "")

    def test_recordar(self):
        def recuerda(entrada='{"session_id": "a"}'):
            p = subprocess.run([sys.executable, str(self.dir / "curiosidad.py"), "recordar"], input=entrada, capture_output=True, text=True, encoding="utf-8", env=self.env)
            self.assertEqual((p.returncode, p.stderr), (0, ""))
            return p.stdout
        def pasa_media_hora():
            r = self.dir / "datos/recordatorios.json"
            r.write_text(json.dumps({k: v - 1801 for k, v in json.loads(r.read_text(encoding="utf-8")).items()}), encoding="utf-8")
        self.assertEqual(recuerda(), "")                                 # el primero solo pone el reloj en marcha
        self.assertEqual(recuerda(), "")
        pasa_media_hora()
        self.assertEqual(recuerda('{"session_id": "b"}'), "")            # cada sesión tiene su reloj
        self.assertIn("preguntar", json.loads(recuerda())["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(recuerda(), "")
        for mala in ("", "[]", "{}", "no es json"):
            self.assertEqual(recuerda(mala), "")
        self.c("ritmo", "--dias", "1")
        pasa_media_hora()
        self.assertEqual(recuerda(), "")                                 # ha dicho «ahora no»
        self.c("ritmo", "normal")
        self.c("pausar")
        pasa_media_hora()
        self.assertEqual(recuerda(), "")

    def test_repite_una_vez_lo_que_no_se_contesta(self):
        def en(dias):                                                            # como si hubieran pasado esos días
            with self.m.Cuaderno() as c:
                for x in c.d["preguntas"]:
                    x["dias"] = [(date.fromisoformat(f) - timedelta(dias)).isoformat() for f in x["dias"]]
                    x["hecha"] = x["dias"][-1]
            return self.indice()
        self.c("preguntar", "¿Cómo guardas las copias?")
        self.c("preguntada", "1")
        self.assertIn(f"1, desde el {date.today() + timedelta(1)}", self.indice())
        self.assertIn(f"1, desde el {date.today()}", en(1))
        self.c("preguntada", "1")
        self.assertNotIn("sin contestar", self.indice())
        self.assertNotIn("sin contestar", en(1))
        self.c("preguntada", "1", bien=False)
        self.assertEqual(len(self.d()["preguntas"][0]["dias"]), 2)
        self.c("respuesta", "1", "En un disco")                                  # aunque conteste tarde

    def test_una_pregunta_vieja_no_se_repite(self):
        self.c("preguntar", "¿Cómo guardas las copias?")
        self.c("preguntada", "1")
        with self.m.Cuaderno() as c:
            c.d["preguntas"][0]["hecha"] = (date.today() - timedelta(self.m.REPETIR + 1)).isoformat()
        self.assertNotIn("sin contestar", self.indice())

    def test_mira_si_las_respuestas_han_servido(self):
        for i, p in enumerate(("manzana roja", "tren rápido", "nube gris", "pez dorado")):
            self.c("preguntar", p)
            n = self.d()["preguntas"][-1]["id"]
            self.assertEqual("Son pocas" in self.indice(), i == 3)
            self.c("preguntada", str(n))
            self.c("respuesta", str(n), f"Trata de {p}")
            with self.m.Cuaderno() as c:
                c.d["preguntas"][-1].pop("momento")                      # como si hubiera pasado una hora
        ficha = self.d()["preguntas"][0]["ficha"]
        self.c("sirve", str(ficha), "Ahora lo hago así")
        self.c("sirve", str(self.d()["preguntas"][1]["ficha"]), "También")
        self.assertIn("4 últimas respuestas de la persona, han cambiado algo 2.", self.c("informe"))
        self.assertNotIn("Son pocas", self.c("informe"))

    def test_topes_y_archivo(self):
        with self.m.Cuaderno() as c:
            c.conf["topes"]["fichas"] = 3
            for p in ("manzana roja", "tren rápido", "nube gris", "pez dorado"):
                c.ficha(p, f"Trata de {p}", "suposicion")
        self.assertEqual(len(self.d()["fichas"]), 3)
        fuera = json.loads((self.dir / "archivo.json").read_text(encoding="utf-8"))[0]
        self.assertIn(fuera["titulo"], self.c("buscar", fuera["titulo"]))
        self.assertIn(fuera["id"], [x["id"] for x in self.d()["fichas"]])

    def test_varios_agentes_a_la_vez(self):
        dudas = ["manzana roja", "tren rápido", "nube gris", "pez dorado", "libro viejo", "mar tranquilo"]
        ps = [subprocess.Popen([sys.executable, str(self.dir / "curiosidad.py"), "apuntar", x], env=self.env, stdout=subprocess.DEVNULL) for x in dudas]
        self.assertEqual({p.wait() for p in ps}, {0})
        self.assertEqual(len(self.d()["dudas"]), 6)

    def test_mira_la_version_una_vez_al_dia(self):
        f = self.dir / "configuracion.json"
        f.write_text(json.dumps({**json.loads(f.read_text(encoding="utf-8")), "avisar_de_versiones": True, "pausada": True}), encoding="utf-8")
        veces, self.m.mirar_version = [], lambda: veces.append(1)
        for horas, esperadas in ((23, 0), (25, 1)):
            self.m.estado(version_mirada=self.m.time.time() - horas * 3600)
            self.m.orden_investigar(type("A", (), {"ya": False, "preparar": False}))
            self.assertEqual(len(veces), esperadas)

    def test_pausa(self):
        self.c("apuntar", "¿Por qué algunas letras ocupan dos caracteres?")
        self.c("pausar")
        self.assertIn("en pausa", self.indice())
        self.c("seguir")
        self.assertIn("Dudas abiertas", self.indice())

    def test_conectar_y_desconectar(self):
        f = self.casa / ".claude/CLAUDE.md"
        f.write_text("# Lo mío\n", encoding="utf-8")
        self.c("conectar")
        self.c("conectar")
        t = f.read_text(encoding="utf-8")
        self.assertEqual(t.count("indice.md"), 1)
        self.assertIn("mi\\ memoria", t)
        self.c("desconectar")
        self.assertEqual(f.read_text(encoding="utf-8").strip(), "# Lo mío")

    def test_el_investigador_no_puede_leer_el_ordenador(self):
        o = self.m.orden_claude({**self.m.CONFIG_DE_SERIE, "programa_claude": sys.executable})
        self.assertIn("--safe-mode", o)
        self.assertEqual(o[o.index("--tools") + 1], "WebSearch,WebFetch")

    def test_informe(self):
        self.c("apuntar", "¿Por qué algunas letras ocupan dos caracteres?")
        self.assertIn("Dudas nuevas: 1", self.c("informe"))


if __name__ == "__main__":
    unittest.main()

# SPDX-License-Identifier: AGPL-3.0-or-later
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

PROGRAMA = Path(__file__).parent.parent / "piezas/oficio/oficio.py"


class Oficio(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.p = Path(self.t.name).resolve() / "Mi diario"
        self.p.mkdir()
        self.lanza(PROGRAMA, "crear", str(self.p))
        self.dir = self.p / "oficio"
        for x in ("redactor", "revisor"):
            (self.p / f"{x}.md").write_text("Escribe bien. " * 10, encoding="utf-8")
        self.mem = self.p.parent / "memoria"
        (self.mem / "pendientes").mkdir(parents=True)
        self.config(memoria=str(self.mem), avisar_de_versiones=False, agentes={
            "redactor": {"prompt": "redactor.md", "tipos": ["frase-larga"]}, "revisor": {"prompt": "revisor.md", "corrige_a": ["redactor"]}})

    def tearDown(self):
        self.t.cleanup()

    def config(self, **mas):
        f = self.dir / "oficios.json"
        f.write_text(json.dumps({**json.loads(f.read_text(encoding="utf-8")), **mas}), encoding="utf-8")

    def lanza(self, programa, *a, entrada="", bien=True):
        r = subprocess.run([sys.executable, str(programa), *a], input=entrada, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode == 0, bien, r.stdout + r.stderr)
        return r.stdout

    def o(self, *a, **k):
        return self.lanza(self.dir / "oficio.py", *a, **k)

    def semana(self):
        return json.loads(self.o("semana"))

    def pasado(self, dias, agente="redactor", tipo=None, de="revisor", trabajos=0):
        dia = (date.today() - timedelta(days=dias)).isoformat()
        x = {"dia": dia, "agente": agente, **({"trabajos": trabajos} if trabajos else {"de": de, "tipo": tipo, "que": "algo"})}
        (self.dir / "apuntes").mkdir(exist_ok=True)
        with (self.dir / f"apuntes/{dia[:7]}.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(x) + "\n")

    def leccion(self, dias):
        self.o("poner", "redactor", "frase-larga", "Busca las frases de más de 30 palabras y pártelas.")
        f = self.dir / "lecciones.json"
        l = json.loads(f.read_text(encoding="utf-8"))
        l[-1]["desde"] = (date.today() - timedelta(days=dias)).isoformat()
        f.write_text(json.dumps(l), encoding="utf-8")

    def test_mira_la_version_una_vez_al_dia(self):
        self.config(avisar_de_versiones=True)
        s = importlib.util.spec_from_file_location("oficio", self.dir / "oficio.py")
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        veces, m.mirar_version = [], lambda: veces.append(1)
        for horas, esperadas in ((23, 0), (25, 1)):
            m.estado(version_mirada=m.time.time() - horas * 3600)
            m.avisar()
            self.assertEqual(len(veces), esperadas)

    def test_del_fallo_a_la_leccion(self):
        r = "Hecho.\n\n- CORRIGE · redactor · Frase larga · tenía 45 palabras sin punto\n`APUNTE · fuente cerrada · la página no se abre`\nCORRIGE · intruso · x · esto no vale para nadie"
        for _ in range(3):
            self.o("recoge", "revisor", entrada=r)
        s = self.semana()
        self.assertTrue(s["revisar"])
        self.assertEqual({(x["agente"], x["tipo"], x["veces"]) for x in s["nuevas"]}, {("redactor", "frase-larga", 3), ("revisor", "fuente-cerrada", 3)})
        self.assertEqual(len(list((self.mem / "pendientes").glob("oficio-*.md"))), 0)     # el primer aviso del día fue antes de repetirse
        self.o("aviso")
        nota, = (self.mem / "pendientes").glob("oficio-*.md")
        self.assertIn("para: agente", nota.read_text(encoding="utf-8"))
        self.o("poner", "redactor", "frase-larga", "Busca las frases de más de 30 palabras y pártelas.")
        self.assertIn("más de 30 palabras", self.o("hoja", "redactor", "antes"))
        self.assertIn("CORRIGE · redactor · tipo", self.o("hoja", "revisor", "despues"))
        self.o("hecha")
        self.assertFalse(nota.exists())
        self.assertFalse(self.semana()["revisar"])

    def test_dos_veces_no_bastan_y_una_de_la_persona_si(self):
        for _ in range(2):
            self.o("apunta", "redactor", "frase-larga", "otra frase larga", "--de", "programa")
        self.assertFalse(self.semana()["revisar"])
        self.o("hecha")
        self.o("apunta", "redactor", "tono", "suena a anuncio")
        self.assertTrue(self.semana()["revisar"])
        self.o("hecha")
        self.assertFalse(self.semana()["revisar"])
        self.o("apunta", "redactor", "tono", "sigue sonando a anuncio")   # el mismo día, después de la revisión
        self.assertTrue(self.semana()["revisar"])

    def test_se_mide_por_trabajo(self):
        for d in range(31, 51):
            self.pasado(d, trabajos=1)
            self.pasado(d, tipo="frase-larga")
        for d in range(1, 21):
            self.pasado(d, trabajos=5)                                   # cinco veces más trabajo
        for d in range(1, 21):
            self.pasado(d, tipo="frase-larga")                           # y los mismos fallos: por trabajo, muchos menos
        self.leccion(30)
        x, = self.semana()["a_prueba"]
        self.assertEqual((x["juicio"], x["antes"], x["ahora"]), ("mejora", 1.0, .2))
        self.o("costumbre", "1")
        self.assertIn("Costumbres que ya funcionan", self.o("hoja", "redactor", "antes"))

    def test_no_mejora_y_faltan_datos(self):
        for d in range(31, 51):
            self.pasado(d, trabajos=1)
            self.pasado(d, tipo="frase-larga")
        self.leccion(30)
        self.assertEqual(self.semana()["a_prueba"], [])                  # sin trabajos no se juzga
        for d in range(1, 16):
            self.pasado(d, trabajos=1)
            self.pasado(d, tipo="frase-larga")
        self.assertEqual(self.semana()["a_prueba"][0]["juicio"], "no mejora")
        self.o("cambiar", "1", "Cuenta las palabras de cada frase antes de entregar.")
        self.assertEqual(self.semana()["a_prueba"], [])

    def test_quien_empieza_a_apuntar_despues_no_empeora_la_cifra(self):
        for d in range(31, 51):
            self.pasado(d, trabajos=1)
            self.pasado(d, tipo="frase-larga")
        for d in range(1, 21):
            self.pasado(d, trabajos=1)
            self.pasado(d, tipo="frase-larga", de="otro-revisor")
        self.leccion(30)
        self.assertEqual(self.semana()["a_prueba"][0]["ahora"], 0)

    def test_topes(self):
        for n in range(5):
            self.o("poner", "redactor", f"tipo-{n}", f"palabra{n} " * 55)
        self.o("poner", "redactor", "tipo-6", "palabra " * 55, bien=False)
        self.o("poner", "redactor", "tipo-6", "palabra " * 61, bien=False)
        self.o("bajar", "1", "Casos sueltos")
        self.o("poner", "redactor", "tipo-6", "palabra " * 55)
        self.assertIn("Casos sueltos", self.o("hoja", "redactor", "antes"))
        self.assertTrue((self.dir / "cuadernos/redactor.md").exists())
        self.o("quitar", "1", "no sirve")
        self.assertFalse((self.dir / "cuadernos/redactor.md").exists())
        self.o("recuperar", "1")
        self.assertTrue((self.dir / "cuadernos/redactor.md").exists())

    def test_un_fallo_no_para_el_trabajo(self):
        (self.dir / "lecciones.json").write_text("{roto", encoding="utf-8")
        self.assertEqual(self.o("hoja", "redactor", "antes"), "")
        self.assertEqual(self.o("hoja", "nadie", "antes"), "")
        self.o("recoge", "nadie", entrada="APUNTE · x · algo que ha pasado")

    def test_los_apuntes_no_se_publican(self):
        self.assertIn("apuntes/", (self.dir / ".gitignore").read_text(encoding="utf-8"))

    def test_reglas_y_comprobar(self):
        self.o("reglas")
        (self.p / "redactor.md").write_text("Escribe bien. " * 20, encoding="utf-8")
        self.o("reglas", bien=False)
        self.o("reglas", "--fijar")
        self.assertIn("nadie aprende solo", self.o("comprobar", bien=False))    # al revisor no le corrige nadie


if __name__ == "__main__":
    unittest.main()

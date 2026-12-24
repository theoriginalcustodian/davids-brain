# -*- coding: utf-8 -*-
"""Pruebas de los controles de merge. No se copian a los repos: python3 -B metodo-nube/pruebas_controles.py"""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REGLAS = Path(__file__).resolve().parent / "tronco" / "reglas"
PLANTILLAS = REGLAS / "references" / "plantillas-patrones"


def correr(*args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding="utf-8", timeout=20,
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    return r.returncode, r.stdout + r.stderr


def script(nombre, *args):
    return correr(sys.executable, "-B", REGLAS / "scripts" / nombre, *args)


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.git("init", "-q")

    def git(self, *args):
        codigo, salida = correr("git", "-C", self.dir, "-c", "user.name=p", "-c", "user.email=p@example.com", *args)
        self.assertEqual(codigo, 0, salida)
        return salida.strip()

    def commit(self, archivos):
        for ruta, texto in archivos.items():
            p = self.dir / ruta
            if texto is None:
                p.unlink()
                continue
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(texto, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "x")
        return self.git("rev-parse", "HEAD")

    def debilitamientos(self, antes, despues):
        base, head = self.commit(antes), self.commit(despues)
        return script("debilitamientos.py", "--repo", self.dir, "--base", base, "--head", head)


class Nivel(unittest.TestCase):
    def test_nivel_por_ruta(self):
        casos = {"src/docs/server.py": 2, "docs/deploy.sh": 2, "backend/agent/system_prompt.md": 2,
                 "app/SYSTEM_PROMPT.md": 2, "docs/prompts/venta.md": 2, "src/app.py": 2, ".github/workflows/ci.yml": 2,
                 "CLAUDE.md": 1, ".claude/agents/mecanico.md": 1, "backend/agent/persona.md": 1, "tests/test_a.py": 1,
                 "docs/requirements.txt": 2, "app/README_system_prompt.md": 2, "app/System_Prompt.md": 2, "app/prompts.rst": 2,
                 "README_agente/instrucciones.md": 1, "sprints/2026-12-24-a.md": 0, "docs/guia.md": 0, "docs/2026_analisis_prompts.md": 0, "docs/img/a.png": 0, "README.md": 0,
                 "memory/checkpoints/a.md": 0}
        for ruta, nivel in casos.items():
            with self.subTest(ruta):
                _, salida = script("nivel_riesgo.py", "--config", PLANTILLAS / "niveles_riesgo.json", "--archivos", ruta)
                self.assertTrue(salida.startswith(f"NIVEL {nivel} "), salida)


class Debilitamientos(Repo):
    def test_detecta(self):
        casos = {
            "except en dos líneas": ({"a.py": "f()\n"}, {"a.py": "try:\n    f()\nexcept Exception:\n    pass\n"}),
            "except con elipsis": ({"a.py": "f()\n"}, {"a.py": "try:\n    f()\nexcept Exception:\n    ...\n"}),
            "pass reemplaza un raise": ({"a.py": "try:\n    f()\nexcept E:\n    raise\n"},
                                        {"a.py": "try:\n    f()\nexcept E:\n    pass\n"}),
            "catch en dos líneas": ({"a.ts": "g()\n"}, {"a.ts": "try { g() } catch (e) {\n}\n"}),
            "catch sin variable": ({"a.ts": "g()\n"}, {"a.ts": "try { g() } catch {}\n"}),
            "catch con comentario": ({"a.ts": "g()\n"}, {"a.ts": "try { g() } catch (e) {\n  // nada\n}\n"}),
            "promesa": ({"a.ts": "g()\n"}, {"a.ts": "g().catch(() => {})\n"}),
            "promesa a null": ({"a.ts": "g()\n"}, {"a.ts": "g().catch(async (e): Promise<void> => null)\n"}),
            "catch con comentario de bloque": ({"a.ts": "g()\n"}, {"a.ts": "try { g() } catch (e) { /* nada */ }\n"}),
            "catch en un texto de python": ({"a.py": "f()\n"}, {"a.py": "H = 'try{f()}catch (e) {}'\n"}),
            "catch en html": ({"a.html": "g()\n"}, {"a.html": "try { g() } catch (e) { }\n"}),
            "except en notebook": ({"a.ipynb": "f()\n"}, {"a.ipynb": "except E: pass\n"}),
            "extensión en mayúsculas": ({"A.PY": "f()\n"}, {"A.PY": "try:\n    f()\nexcept E:\n    pass\n"}),
            "borra el manejo en ts": ({"a.ts": "try { g() } catch (e) {\n  report(e)\n}\n"},
                                      {"a.ts": "try { g() } catch (e) {\n}\n"}),
            "borra el manejo en py": ({"a.py": "try:\n    f()\nexcept E:\n    log()\n    pass\n"},
                                      {"a.py": "try:\n    f()\nexcept E:\n    pass\n"}),
            "nombre con corchetes": ({"app/[id]/a.ts": "g()\n"}, {"app/[id]/a.ts": "g() // eslint-disable\n"}),
            "archivo con NUL": ({"a.ts": "g()\n"}, {"a.ts": "'\0'\nx as any\n"}),
            "sin diff por gitattributes": ({".gitattributes": "*.ts -diff\n", "a.ts": "g()\n"}, {"a.ts": "x as any\n"}),
            "config borrada": ({"vitest.config.ts": "x\n"}, {"vitest.config.ts": None}),
            "prueba comentada": ({"t/a.test.ts": "it('a', f)\n"}, {"t/a.test.ts": "// it('a', f)\n"}),
            "each borrado": ({"t/a.test.ts": "it.each([1])('a %s', f)\nx\n"}, {"t/a.test.ts": "x\n"}),
            "each con paréntesis borrado": ({"t/a.test.ts": "it.each([f(1)])('a %s', f)\nx\n"}, {"t/a.test.ts": "x\n"}),
            "each con plantilla borrado": ({"t/a.test.ts": "it.each`a|b`('a %s', f)\nx\n"}, {"t/a.test.ts": "x\n"}),
            "prueba en un bloque comentado": ({"t/a.test.ts": "it('a', f)\n"}, {"t/a.test.ts": "/*\nit('a', f)\n*/\n"}),
            "nombre en otra línea": ({"t/a.test.ts": "it(\n  'a',\n  f)\nx\n"}, {"t/a.test.ts": "x\n"}),
            "homónima fuera de las pruebas": ({"tests/test_a.py": "def test_ok():\n    f()\n", "src/x.py": "\n"},
                                              {"tests/test_a.py": "\n", "src/x.py": "def test_ok():\n    f()\n"}),
            "skip": ({"t/a.test.ts": "it('a', f)\n"}, {"t/a.test.ts": "it.skip('a', f)\n"}),
            "spec borrado": ({"t/login.spec.ts": "x\n"}, {"t/login.spec.ts": None}),
            "prueba borrada": ({"tests/test_a.py": "def test_a():\n    pass\n\ndef test_b():\n    pass\n"},
                               {"tests/test_a.py": "def test_a():\n    pass\n"}),
        }
        for nombre, (antes, despues) in casos.items():
            with self.subTest(nombre):
                codigo, salida = self.debilitamientos(antes, despues)
                self.assertEqual(codigo, 1, salida)

    def test_cada_silenciador(self):
        lineas = ["pytest.skip()", "@xfail", "@expectedFailure", "it.only(", "it.todo(", "test.fixme(", "it.fails(",
                  "it.failing(", "xit(", "xtest(", "xdescribe(", "fit(", "fdescribe(", "# type: ignore", "# noqa",
                  "# nosec", "# pyright: ignore", "# pylint: disable=x", "# mypy: ignore-errors", "with suppress(E):",
                  "// @ts-ignore", "// @ts-nocheck", "// @ts-expect-error", "// eslint-disable", "// biome-ignore",
                  "x as unknown as T", "x: any", "x as any", "Array<any>", "x: Any"]
        _, salida = self.debilitamientos({"a.txt": "\n"}, {"a.txt": "\n".join(lineas) + "\nmodel.fit(x)\n"})
        vistas = {int(n) for n in re.findall(r"a\.txt:(\d+):", salida)}
        self.assertEqual([x for i, x in enumerate(lineas, 1) if i not in vistas], [])
        self.assertEqual(len(vistas), len(lineas))

    def test_subcarpeta_y_main_avanzado(self):
        base = self.commit({"back/a.ts": "g()\n"})
        head = self.commit({"back/a.ts": "x as any\n"})
        codigo, salida = script("debilitamientos.py", "--repo", self.dir / "back", "--base", base, "--head", head)
        self.assertEqual(codigo, 1, salida)
        for clave, valor in (("diff.relative", "true"), ("color.ui", "always")):
            self.git("config", clave, valor)
        raiz = self.commit({"a.sh": "x  # noqa\n"})
        codigo, salida = script("debilitamientos.py", "--repo", self.dir / "back", "--base", head, "--head", raiz)
        self.assertEqual(codigo, 1, salida)
        _, salida = script("nivel_riesgo.py", "--config", PLANTILLAS / "niveles_riesgo.json",
                           "--repo", self.dir / "back", "--base", head, "--head", raiz)
        self.assertTrue(salida.startswith("NIVEL 2 "), salida)
        self.git("checkout", "-q", "-b", "otra", base)
        self.commit({"tests/test_n.py": "def test_n():\n    f()\n"})
        rama = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "--detach", base)
        avanzado = self.commit({"b.ts": "g()\n", "tests/test_m.py": "def test_m():\n    f()\n"})
        codigo, salida = script("debilitamientos.py", "--repo", self.dir, "--base", avanzado, "--head", rama)
        self.assertEqual(codigo, 0, salida)

    def test_codificacion_y_repetidos(self):
        base = self.commit({"b.ts": "g()\n"})
        fuente = "# -*- coding: latin-1 -*-\n# año\ntry:\n    f()\nexcept E: pass\ntry:\n    f()\nexcept E:\n    pass\n"
        with open(os.path.join(os.fsencode(self.dir), b"a\xf1.py"), "wb") as f:
            f.write(fuente.encode("latin-1"))
        head = self.commit({})
        codigo, salida = script("debilitamientos.py", "--repo", self.dir, "--base", base, "--head", head)
        self.assertEqual(codigo, 1, salida)
        self.assertEqual(re.findall(r"\.py:(\d+):", salida), ["5", "8"])

    def test_no_se_cuelga(self):
        largo = "try { g() } catch (e) {\n  " + "/" * 80 + "\n" + "  // ver https://x.y/a\n" * 40 + "  report(e)\n}\n"
        codigo, salida = self.debilitamientos({"a.ts": "g()\n"}, {"a.ts": largo})
        self.assertEqual(codigo, 0, salida)

    def test_no_molesta(self):
        tragada = "try:\n    f()\nexcept Exception:\n    pass\n"
        casos = {
            "excepción manejada": ({"a.py": "f()\n"}, {"a.py": "try:\n    f()\nexcept E:\n    log()\n    raise\n"}),
            "manejada entre comentarios": ({"a.ts": "g()\n"}, {"a.ts": "try { g() } catch (e) { /* a */ r(e) /* b */ }\n"}),
            "python con BOM": ({"a.py": "f()\n"}, {"a.py": "\ufeffg()\n"}),
            "pass como prefijo": ({"a.py": "f()\n"}, {"a.py": "try:\n    f()\nexcept E: password = 1\n"}),
            "ya estaba": ({"a.py": tragada}, {"a.py": tragada + "g()\n"}),
            "documentación": ({"docs/a.md": "a\n"}, {"docs/a.md": "skip y noqa\n"}),
            "prueba movida": ({"tests/test_a.py": "def test_a():\n    f()\n", "tests/test_b.py": "\n"},
                              {"tests/test_a.py": "\n", "tests/test_b.py": "def test_a():\n    f()\n"}),
        }
        for nombre, (antes, despues) in casos.items():
            with self.subTest(nombre):
                codigo, salida = self.debilitamientos(antes, despues)
                self.assertEqual(codigo, 0, salida)

    def test_lo_que_no_se_pudo_mirar_no_es_verde(self):
        codigo, salida = self.debilitamientos({"a.py": "f()\n", "b.ts": "g()\n"}, {"a.py": "def (:\n", "b.ts": "x as any\n"})
        self.assertEqual(codigo, 2)
        self.assertIn("b.ts:1", salida)
        codigo, salida = self.debilitamientos({"a.py": "f()\n", "b.ts": "g()\n"},
                                              {"a.py": "x = " + "-" * 20000 + "1\n", "b.ts": "x as any\n"})
        self.assertEqual(codigo, 2)
        self.assertIn("b.ts:1", salida)
        base = self.git("rev-parse", "HEAD")
        self.git("update-index", "--add", "--cacheinfo", "160000," + "1" * 40 + ",vendor/x.js")
        self.git("commit", "-q", "-m", "x")
        (self.dir / "vendor/x.js").mkdir(parents=True)
        (self.dir / "c.ts").write_text("x as any\n", encoding="utf-8")
        self.git("add", "c.ts")
        self.git("commit", "-q", "-m", "x")
        codigo, salida = script("debilitamientos.py", "--repo", self.dir, "--base", base, "--head", "HEAD")
        self.assertEqual(codigo, 2, salida)
        self.assertIn("c.ts:1", salida)
        nivel = ("nivel_riesgo.py", "--config", PLANTILLAS / "niveles_riesgo.json")
        for args in (("debilitamientos.py",), nivel):
            self.assertEqual(script(*args, "--repo", self.dir, "--base", "HEAD", "--head", "HEAD~1")[0], 2)
            self.assertEqual(script(*args, "--repo", self.dir, "--base", "noexiste", "--head", "HEAD")[0], 2)


class Despacho(Repo):
    def validar(self, cambio, *args):
        campos = re.findall(r"^- \*\*(.+?):\*\*", (PLANTILLAS / "despacho.md").read_text(encoding="utf-8"), re.M)
        valores = {"Cambio": cambio, "Nivel de riesgo": "NIVEL 0 · documentación", "Presupuesto": "10 minutos",
                   "Suite": "ninguna", "Excepción al nivel": "ninguna"}
        contrato = self.dir / "contrato.md"
        contrato.write_text("<!-- plantilla: despacho -->\n" + "".join(
            f"- **{c}:** {valores.get(c, 'texto de ejemplo')}\n" for c in campos) + "<!-- fin plantilla -->\n", encoding="utf-8")
        return correr("bash", REGLAS / "scripts" / "validar-contrato.sh", "auditoria", contrato, *args)

    def test_nivel_declarado(self):
        base = self.commit({"a.py": "f()\n", "docs/a.md": "a\n"})
        codigo_cambia = self.commit({"a.py": "g()\n"})
        doc_cambia = self.commit({"docs/a.md": "b\n"})
        falso, cierto = f"{base}..{codigo_cambia}", f"{codigo_cambia}..{doc_cambia}"
        self.assertEqual(self.validar(falso, "--repo", self.dir)[0], 1)
        self.assertEqual(self.validar(f"{codigo_cambia}..{base}", "--repo", self.dir)[0], 1)
        for rangos in (f"{cierto}, PR {falso}", f"{falso}, delta {cierto}"):
            self.assertEqual(self.validar(rangos, "--repo", self.dir)[0], 1)
        self.assertEqual(self.validar("rama feat/x", "--repo", self.dir)[0], 1)
        self.assertEqual(self.validar(cierto, "--repo", self.dir)[0], 0)
        codigo, salida = self.validar(falso)
        self.assertEqual(codigo, 0)
        self.assertIn("NIVEL NO COMPROBADO", salida)


if __name__ == "__main__":
    unittest.main()

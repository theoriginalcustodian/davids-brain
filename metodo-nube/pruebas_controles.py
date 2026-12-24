# -*- coding: utf-8 -*-
"""Pruebas de los controles de merge. No se copian a los repos: python3 -B metodo-nube/pruebas_controles.py"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REGLAS = Path(__file__).resolve().parent / "tronco" / "reglas"
PLANTILLAS = REGLAS / "references" / "plantillas-patrones"


def correr(*args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding="utf-8")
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
                 "docs/guia.md": 0, "docs/2026_analisis_prompts.md": 0, "docs/img/a.png": 0, "README.md": 0,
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
            "skip": ({"t/a.test.ts": "it('a', f)\n"}, {"t/a.test.ts": "it.skip('a', f)\n"}),
            "spec borrado": ({"t/login.spec.ts": "x\n"}, {"t/login.spec.ts": None}),
            "prueba borrada": ({"tests/test_a.py": "def test_a():\n    pass\n\ndef test_b():\n    pass\n"},
                               {"tests/test_a.py": "def test_a():\n    pass\n"}),
        }
        for nombre, (antes, despues) in casos.items():
            with self.subTest(nombre):
                codigo, salida = self.debilitamientos(antes, despues)
                self.assertEqual(codigo, 1, salida)

    def test_no_molesta(self):
        tragada = "try:\n    f()\nexcept Exception:\n    pass\n"
        casos = {
            "excepción manejada": ({"a.py": "f()\n"}, {"a.py": "try:\n    f()\nexcept E:\n    log()\n    raise\n"}),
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
        self.assertEqual(self.debilitamientos({"a.py": "f()\n"}, {"a.py": "def (:\n"})[0], 2)
        self.assertEqual(script("debilitamientos.py", "--repo", self.dir, "--base", "noexiste", "--head", "HEAD")[0], 2)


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
        self.assertEqual(self.validar("rama feat/x", "--repo", self.dir)[0], 1)
        self.assertEqual(self.validar(cierto, "--repo", self.dir)[0], 0)
        codigo, salida = self.validar(falso)
        self.assertEqual(codigo, 0)
        self.assertIn("NIVEL NO COMPROBADO", salida)


if __name__ == "__main__":
    unittest.main()

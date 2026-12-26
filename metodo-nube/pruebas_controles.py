# -*- coding: utf-8 -*-
"""Pruebas de los controles de merge. No se copian a los repos: python3 -B metodo-nube/pruebas_controles.py"""
import os
import re
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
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


class CambioIdentico(Repo):
    BASE = "def f():\n    return 1\n"
    LARGO = "".join(f"linea {i}\n" for i in range(20))

    def setUp(self):
        super().setUp()
        self.git("symbolic-ref", "HEAD", "refs/heads/main")
        self.inicio = self.commit({"lib.py": self.BASE, "a.txt": self.LARGO})
        self.git("checkout", "-q", "-b", "rama")

    def en(self, rama, archivos):
        self.git("checkout", "-q", rama)
        return self.commit(archivos)

    def unir(self, *opciones):
        self.git("checkout", "-q", "rama")
        self.git("merge", "-q", "--no-ff", "--no-edit", *opciones, "main")
        return self.git("rev-parse", "HEAD")

    def comparar(self, aprobado, head, base="main", repo=None, partida=None):
        aprobado = f"{partida or self.inicio}..{aprobado}"
        args = ["--repo", repo or self.dir, "--aprobado", aprobado, "--head", head]
        return script("cambio_identico.py", *args, *(["--base", base] if base else []))

    def escenario(self):
        """Rama aprobada que cambia a.txt y agrega b.py, y main que avanza en otro archivo."""
        aprobado = self.en("rama", {"a.txt": self.LARGO.replace("linea 1\n", "rama\n"), "b.py": "import lib\n"})
        self.en("main", {"otro.txt": "o\n"})
        return aprobado

    def distinto(self, aprobado, head, *esperado, **opciones):
        codigo, salida = self.comparar(aprobado, head, **opciones)
        self.assertEqual(codigo, 1, salida)
        for texto in esperado:
            self.assertIn(texto, salida)

    def test_igual_con_merge(self):
        aprobado = self.escenario()
        head = self.unir()
        codigo, salida = self.comparar(aprobado, head)
        self.assertEqual(codigo, 0, salida)
        for texto in (aprobado, head, self.git("rev-parse", "main"), "tiene 2 archivo(s)", "main trajo 1", "otro.txt"):
            self.assertIn(texto, salida)
        self.assertNotIn("AVISO", salida)
        self.assertEqual(self.comparar(aprobado, aprobado)[0], 0)
        self.en("main", {f"n/{i:02}.txt": "n\n" for i in range(25)})
        codigo, salida = self.comparar(aprobado, head)
        self.assertEqual(codigo, 0, salida)
        self.assertIn("AVISO", salida)
        codigo, salida = self.comparar(aprobado, self.unir())
        self.assertEqual(codigo, 0, salida)
        self.assertIn("y 6 más", salida)

    def test_rebase(self):
        aprobado = self.escenario()
        self.git("checkout", "-q", "rama")
        self.git("rebase", "-q", "main")
        self.distinto(aprobado, self.git("rev-parse", "HEAD"), "head no contiene el sha aprobado")

    def test_commits_que_se_anulan(self):
        aprobado = self.escenario()
        self.unir()
        clave = self.commit({"clave.txt": "secreta\n"})
        self.distinto(aprobado, self.commit({"clave.txt": None}), f"commit posterior a la auditoría: {clave}")

    def test_main_sigue_y_toca_el_cambio(self):
        aprobado = self.escenario()
        head = self.unir()
        self.en("main", {"a.txt": self.LARGO.replace("linea 18\n", "main\n")})
        self.distinto(aprobado, head, "a.txt: main lo tocó después de lo que unió head")

    def test_entorno_e_injertos(self):
        aprobado = self.escenario()
        head = self.unir()
        vacio = self.dir / ".git/vacio"
        self.git("init", "-q", str(vacio))
        with unittest.mock.patch.dict(os.environ, {"GIT_DIR": str(vacio / ".git")}):
            codigo, salida = self.comparar(aprobado, head)
        self.assertEqual(codigo, 0, salida)
        malo = self.commit({"clave.txt": "secreta\n"})
        final = self.commit({"clave.txt": None})
        (self.dir / ".git/info/grafts").write_text(f"{final} {head}\n", encoding="utf-8")
        self.distinto(aprobado, final, malo)

    def test_rama_local_con_nombre_de_remota(self):
        aprobado = self.escenario()
        head = self.unir()
        self.git("update-ref", "refs/remotes/origin/main", "main")
        self.git("branch", "origin/main", self.inicio)
        codigo, salida = self.comparar(aprobado, head, base=None)
        self.assertEqual(codigo, 0, salida)

    def test_parte_de_la_rama_entro_a_main_por_otro_pr(self):
        parte = self.en("rama", {"b.py": "b\n"})
        aprobado = self.commit({"c.py": "c\n"})
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "--no-edit", parte)
        entro = self.git("rev-parse", "HEAD")
        for caso, archivos in (("sin más", {}), ("main lo edita", {"b.py": "otro\n"}), ("main lo revierte", {"b.py": None})):
            with self.subTest(caso):
                for rama, sha in (("main", entro), ("rama", aprobado)):
                    self.git("checkout", "-q", rama)
                    self.git("reset", "-q", "--hard", sha)
                self.en("main", archivos)
                head = self.unir()
                self.distinto(aprobado, head, "b.py: ya no está en el cambio")
                codigo, salida = self.comparar(aprobado, head, partida=self.git("rev-parse", "main"))
                self.assertEqual(codigo, 2, salida)
                self.assertIn("no estaba unido en el aprobado", salida)

    def test_main_reescrito(self):
        self.en("main", {"retirado.txt": "r\n"})
        partida = self.git("rev-parse", "HEAD")
        self.unir()
        aprobado = self.commit({"b.py": "b\n"})
        self.git("branch", "-f", "main", self.inicio)
        self.distinto(aprobado, self.en("main", {"otro.txt": "o\n"}) and self.unir(), "retirado.txt: no estaba", partida=partida)

    def test_segunda_vuelta_de_auditoria(self):
        aprobado = self.escenario()
        self.en("main", {"a.txt": self.LARGO.replace("linea 18\n", "main\n")})
        partida, segundo = self.git("rev-parse", "main"), self.unir()
        self.distinto(aprobado, segundo, "a.txt")
        self.en("main", {"mas.txt": "m\n"})
        head = self.unir()
        codigo, salida = self.comparar(segundo, head, partida=partida)
        self.assertEqual(codigo, 0, salida)
        self.distinto(segundo, head, "a.txt", partida=self.inicio)

    def test_igual_pero_main_cambio_lo_que_se_usa(self):
        aprobado = self.en("rama", {"b.py": "import lib\nlib.f()\n"})
        self.en("main", {"lib.py": "def f(x):\n    return x\n"})
        head = self.unir()
        codigo, salida = self.comparar(aprobado, head)
        self.assertEqual(codigo, 0, salida)
        self.assertIn("  lib.py", salida)
        self.assertIn(f"la suite, que se repite sobre {head}", salida)

    def test_main_toco_el_mismo_archivo(self):
        aprobado = self.escenario()
        self.en("main", {"a.txt": self.LARGO.replace("linea 18\n", "main\n")})
        self.distinto(aprobado, self.unir(), "a.txt: cambió el resultado y main lo tocó")

    def test_commit_despues_de_auditar(self):
        aprobado = self.escenario()
        self.unir()
        for ruta, motivo in (("b.py", "cambió el resultado"), ("nuevo.py", "no estaba en el cambio aprobado")):
            with self.subTest(ruta):
                self.git("checkout", "-q", "--detach", "rama")
                self.distinto(aprobado, self.commit({ruta: "mas\n"}), f"{ruta}: {motivo}")

    def test_merge_con_trampa(self):
        aprobado = self.escenario()
        limpio = self.unir()
        for ruta in ("lib.py", "otro.txt"):
            with self.subTest(ruta):
                self.git("checkout", "-q", "--detach", limpio)
                (self.dir / ruta).write_text("de más\n", encoding="utf-8")
                self.git("add", "-A")
                self.git("commit", "-q", "--amend", "--no-edit")
                self.distinto(aprobado, self.git("rev-parse", "HEAD"), f"{ruta}: no estaba")
        self.git("checkout", "-q", "rama")
        self.git("reset", "-q", "--hard", aprobado)
        self.distinto(aprobado, self.unir("-s", "ours"), "otro.txt: no estaba")

    def test_conflicto_a_mano(self):
        aprobado = self.escenario()
        self.en("main", {"a.txt": self.LARGO.replace("linea 1\n", "main\n")})
        self.git("checkout", "-q", "rama")
        codigo, salida = correr("git", "-C", self.dir, "-c", "user.name=p", "-c", "user.email=p@example.com",
                                "merge", "--no-edit", "main")
        self.assertNotEqual(codigo, 0, salida)
        head = self.commit({"a.txt": self.LARGO.replace("linea 1\n", "rama\n")})
        self.distinto(aprobado, head, "a.txt: main lo tocó")

    def test_modo_espacios_renombre_y_borrado(self):
        aprobado = self.escenario()
        limpio = self.unir()
        with self.subTest("modo"):
            self.git("update-index", "--chmod=+x", "b.py")
            self.git("commit", "-q", "-m", "x")
            self.distinto(aprobado, self.git("rev-parse", "HEAD"), "b.py: cambió el resultado")
        casos = {"espacios": ({"b.py": "import  lib\n"}, "b.py: cambió el resultado"),
                 "renombre": ({"b.py": None, "c.py": "import lib\n"}, "c.py: no estaba"),
                 "borrado": ({"b.py": None}, "b.py: ya no está")}
        for caso, (archivos, esperado) in casos.items():
            with self.subTest(caso):
                self.git("checkout", "-q", "-f", "--detach", limpio)
                self.distinto(aprobado, self.commit(archivos), esperado)

    def test_main_ya_trajo_una_parte(self):
        aprobado = self.escenario()
        self.en("main", {"b.py": "import lib\n"})
        self.distinto(aprobado, self.unir(), "b.py: ya no está")

    def test_submodulo(self):
        def apuntar(sha):
            self.git("update-index", "--add", "--cacheinfo", f"160000,{sha},sub")
            self.git("commit", "-q", "-m", "x")
            return self.git("rev-parse", "HEAD")

        self.commit({".gitmodules": '[submodule "sub"]\n\tpath = sub\n\turl = x\n\tignore = all\n'})
        aprobado = apuntar(self.inicio)
        self.git("config", "diff.ignoreSubmodules", "all")
        self.distinto(aprobado, apuntar(aprobado), "sub: cambió el resultado")

    def test_objetos_reemplazados(self):
        aprobado = self.escenario()
        head = self.en("rama", {"b.py": "sin auditar\n"})
        self.git("replace", head, aprobado)
        self.distinto(aprobado, head, "b.py: cambió el resultado")

    def test_base_local_vieja(self):
        aprobado = self.escenario()
        self.git("update-ref", "refs/remotes/origin/main", self.inicio)
        head = self.unir()
        self.distinto(aprobado, head, "otro.txt: no estaba", base=None)
        self.git("update-ref", "refs/remotes/origin/main", "main")
        codigo, salida = self.comparar(aprobado, head, base=None)
        self.assertEqual(codigo, 0, salida)

    def test_configuracion_hostil(self):
        aprobado = self.escenario()
        self.unir()
        head = self.commit({"a.txt": "otra cosa\n", "d/x.txt": "x\n"})
        for clave, valor in (("diff.relative", "true"), ("diff.ignoreSubmodules", "all"), ("diff.renames", "true")):
            self.git("config", clave, valor)
        self.distinto(aprobado, head, "a.txt: cambió el resultado", repo=self.dir / "d")

    def test_nombre_raro(self):
        raro = "año con\nsalto y espacios.txt"
        aprobado = self.en("rama", {raro: "uno\n"})
        self.en("main", {"otro.txt": "o\n"})
        head = self.unir()
        codigo, salida = self.comparar(aprobado, head)
        self.assertEqual(codigo, 0, salida)
        self.distinto(aprobado, self.commit({raro: "dos\n"}), repr(raro) + ": cambió el resultado")

    def test_no_se_pudo_comparar(self):
        aprobado = self.escenario()
        head = self.unir()
        self.git("tag", "-a", "-m", "x", "anotada", head)
        casos = {
            "sha abreviado": (aprobado[:12], head, "main"),
            "nombre de rama": (aprobado, "rama", "main"),
            "sha inexistente": ("0" * 40, head, "main"),
            "objeto que no es commit": (aprobado, self.git("rev-parse", "anotada"), "main"),
            "base inexistente": (aprobado, head, "noexiste"),
            "cambio aprobado vacío": (self.inicio, head, "main"),
            "head vacío": (aprobado, self.inicio, "main"),
            "los dos vacíos": (self.inicio, self.inicio, "main"),
        }
        self.git("checkout", "-q", "--orphan", "suelta")
        casos["sin base común"] = (aprobado, self.commit({"z": "z\n"}), "main")
        for caso, (a, h, base) in casos.items():
            with self.subTest(caso):
                codigo, salida = self.comparar(a, h, base)
                self.assertEqual(codigo, 2, salida)
                self.assertIn("NO SE PUDO COMPARAR", salida)
                self.assertIn("Se audita de nuevo", salida)
        for suelto in (aprobado, f"{self.inicio}...{aprobado}", f"..{aprobado}", f"main..{aprobado}"):
            with self.subTest(suelto):
                self.assertEqual(script("cambio_identico.py", "--repo", self.dir, "--aprobado", suelto, "--head", head,
                                        "--base", "main")[0], 2)
        for args in ((), ("--help",)):
            self.assertEqual(script("cambio_identico.py", *args)[0], 2)

    def test_dos_bases_comunes(self):
        uno = self.en("rama", {"r.txt": "r\n"})
        self.en("main", {"m.txt": "m\n"})
        self.unir()
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "--no-edit", uno)
        head = self.en("rama", {"r2.txt": "r\n"})
        self.assertEqual(len(self.git("merge-base", "--all", "main", head).split()), 2)
        codigo, salida = self.comparar(head, head)
        self.assertEqual(codigo, 2, salida)
        self.assertIn("2 bases comunes", salida)

    def test_clon_superficial(self):
        aprobado = self.escenario()
        head = self.unir()
        clon = self.dir / "clon"
        self.git("clone", "-q", "--depth", "1", "--branch", "rama", self.dir.as_uri(), str(clon))
        codigo, salida = self.comparar(head, head, repo=clon)
        self.assertEqual(codigo, 2, salida)
        self.assertIn("git fetch --unshallow", salida)
        self.assertEqual(self.comparar(aprobado, head)[0], 0)


def bloque(nombre, valores):
    """Un bloque completo de la plantilla; un valor None quita el campo y uno que la plantilla no tiene se agrega."""
    texto = (PLANTILLAS / f"{nombre}.md").read_text(encoding="utf-8")
    campos = dict.fromkeys(re.findall(r"^- \*\*(.+?):\*\*", texto, re.M), "texto de ejemplo")
    campos.update(valores)
    cuerpo = "".join(f"- **{c}:** {v}\n" for c, v in campos.items() if v is not None)
    return f"<!-- plantilla: {nombre} -->\n{cuerpo}<!-- fin plantilla -->\n"


def despacho(ejecucion="Hilo: Sonnet, medio. Reparto: ninguno", **otros):
    return bloque("despacho", {"Cambio": "docs/a.md", "Nivel de riesgo": "NIVEL 0 · documentación",
                               "Presupuesto": "10 minutos", "Suite": "ninguna", "Excepción al nivel": "ninguna",
                               "Ejecución": ejecucion, **otros})


def tabla(*filas):
    return "".join(f"\n  {f}" for f in ("| Parte | Quién | Modelo | Cómo se comprueba |", "|---|---|---|---|", *filas))


def de_partida(nombre):
    """Las filas de ejemplo que la plantilla trae fuera del bloque."""
    texto = (PLANTILLAS / f"{nombre}.md").read_text(encoding="utf-8").split("<!-- plantilla:")[0]
    return tabla(*re.findall(r"^\|.*\|$", texto.split("| Parte |")[1], re.M)[2:])


class Contrato(Repo):
    def contrato(self, tipo, texto, *args):
        archivo = self.dir / "contrato.md"
        archivo.write_text(texto, encoding="utf-8")
        return correr("bash", REGLAS / "scripts" / "validar-contrato.sh", tipo, archivo, *args)


class Despacho(Contrato):
    def validar(self, cambio, *args):
        return self.contrato("auditoria", despacho(Cambio=cambio), *args)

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


class Reparto(Contrato):
    hilo = "| Dar el veredicto | El hilo | Opus | Comentario en el PR |"
    script = "| Correr la suite | Script | No lleva | Código de salida |"

    def test_vale(self):
        encargo = bloque("encargo-construccion", {})
        partida = "Hilo: Opus, alto; permitidos: a.py; reparto:"
        casos = {
            "filas de la plantilla de auditoría": ("auditoria", despacho(partida + de_partida("despacho"))),
            "implementación completa": ("implementacion",
                                        encargo + despacho(partida + de_partida("encargo-construccion"))),
            "sonnet sin motivo": ("auditoria", despacho("Hilo: Sonnet. Reparto: ninguno")),
            "ninguno entre comillas": ("auditoria", despacho("Hilo: Haiku. Reparto: «ninguno».")),
            "opus con motivo": ("auditoria", despacho("Hilo: Opus. Reparto: ninguno: es un cambio de una línea")),
            "opus con porque": ("auditoria", despacho("Hilo: Fable. Reparto: `ninguno` porque es una sola línea")),
            "opus todo en el hilo, con motivo": (
                "auditoria", despacho("Hilo: Opus. Reparto: ninguno (sólo hay que leer)" + tabla(self.hilo))),
            "sonnet todo en el hilo": ("auditoria", despacho("Hilo: Sonnet 5.6, medio." + tabla(self.hilo))),
            "etiqueta de la plantilla": ("auditoria", despacho("Modelo y esfuerzo del hilo: Opus, alto." + tabla(self.script))),
            "sin contexto": ("auditoria", despacho(
                "Hilo: Opus." + tabla("| Auditar | Sub-agente, sin contexto previo | Sonnet | Salida pegada |"))),
            "script que lanza el hilo": ("auditoria", despacho(
                "Hilo: Opus." + tabla("| Correr la suite | Script que lanza el hilo | No lleva | Registro |"))),
            "mecanico": ("auditoria", despacho("Hilo: Opus." + tabla("| Renombrar | mecanico | Haiku | Diff |"))),
            "tabla despegada": ("auditoria", despacho("Hilo: Opus.\n" + tabla(self.script))),
            "motivo que habla de archivos": ("auditoria", despacho("Hilo: Opus. Reparto: ninguno: archivos chicos, no conviene")),
            "motivo que empieza con archivos permitidos": (
                "auditoria", despacho("Hilo: Opus. Reparto: ninguno: archivos permitidos muy chicos")),
            "motivo en dos renglones": ("auditoria", despacho("Hilo: Opus. Reparto: ninguno: hay que\n  leer todo antes")),
            "motivo con un archivo": ("auditoria", despacho("Hilo: Opus. Reparto: ninguno: a.py es corto")),
            "barra escapada": ("auditoria", despacho(
                "Hilo: Opus." + tabla("| Contar | Script | No lleva | `ls \\| wc -l` |"))),
            "hasta 3 casos": ("auditoria", despacho(
                "Hilo: Opus." + tabla("| Reproducir hasta 3 casos | Sub-agente | Sonnet | Salida pegada |"))),
        }
        for nombre, (tipo, texto) in casos.items():
            with self.subTest(nombre):
                codigo, salida = self.contrato(tipo, texto)
                self.assertEqual(codigo, 0, salida)

    def test_se_rechaza(self):
        def fila(f):
            return "Hilo: Opus." + tabla(self.script, f)

        casos = {
            "sin modelo del hilo": ("Alto." + tabla(self.script), "no empieza con `Hilo: <modelo>`"),
            "opus sin motivo": ("Hilo: Opus. Reparto: ninguno", "va `Reparto: ninguno: <motivo>`"),
            "opus con otra cosa detrás": ("Hilo: Opus. Reparto: ninguno; archivos permitidos: a.py",
                                          "va `Reparto: ninguno: <motivo>`"),
            "archivos como motivo": ("Hilo: Opus. Reparto: ninguno, archivos permitidos: a.py", "va `Reparto: ninguno: <motivo>`"),
            "archivos entre paréntesis": ("Hilo: Opus. Reparto: ninguno (archivos permitidos: a.py)",
                                          "va `Reparto: ninguno: <motivo>`"),
            "modelo sin la etiqueta": ("Sonnet construyó; Hilo: Opus. Reparto: ninguno", "no empieza con"),
            "hilo sin dos puntos": ("Hilo Sonnet auditado; va en Opus. Reparto: ninguno", "no empieza con"),
            "auditoría de otro hilo": ("Auditoría de un hilo Sonnet; va en Opus. Reparto: ninguno", "no empieza con"),
            "negación larga": ("Hilo: Opus." + tabla("| Leer el cambio | El hilo, sin usar ningún sub-agente | Opus | Salida |"),
                               "todas las partes las hace el hilo"),
            "otro modelo antes": ("Audita a un hilo Sonnet; va en Opus. Reparto: ninguno", "no empieza con"),
            "modelo sólo en la tabla": ("Alto." + tabla(self.hilo), "no empieza con"),
            "ninguno con hasta N": ("Hilo: Sonnet; hasta 3 sub-agentes. Reparto: ninguno", "«hasta N» no es un reparto"),
            "delegación negada": ("Hilo: Opus." + tabla("| Leer el cambio | El hilo, sin script ni sub-agente | Opus | Salida |"),
                                  "todas las partes las hace el hilo"),
            "opus pendiente": ("Hilo: Fable. Reparto: ninguno: pendiente", "va `Reparto: ninguno: <motivo>`"),
            "sin tabla": ("Hilo: Sonnet; permitidos: a.py", "falta la tabla"),
            "fila tras un renglón en blanco": ("Hilo: Opus." + tabla(self.script) + "\n\n| Contar | Script | No lleva | |", "fila 2 de la tabla: celda vacía"),
            "motivo sin completar": ("Hilo: Opus. Reparto: ninguno: <el motivo va acá>", "va `Reparto: ninguno: <motivo>`"),
            "hasta N": ("Hilo: Sonnet; hasta tres sub-agentes", "«hasta N» no es un reparto"),
            "barra sin escapar": (fila("| Contar | Script | No lleva | `ls | wc` |"), "fila 2 de la tabla: tiene 5"),
            "celda vacía": (fila("| Contar | Script | No lleva | |"), "celda vacía"),
            "celda sin completar": (fila("| <qué> | Script | No lleva | Salida |"), "celda vacía"),
            "quién desconocido": (fila("| Contar | Alguien | Sonnet | Salida |"), "«Quién» tiene que empezar"),
            "sin modelo": (fila("| Contar | Sub-agente | No lleva | Salida |"), "falta en «Modelo»"),
            "hasta en quién": (fila("| Contar | Sub-agente (hasta 3) | Sonnet | Salida |"), "«Quién» dice «hasta»"),
            "hasta en parte": (fila("| Hasta 4 sub-agentes | Sub-agente | Sonnet | Salida |"), "«Parte» dice «hasta N»"),
            "opus no delega": ("Hilo: Opus." + tabla(self.hilo), "todas las partes las hace el hilo"),
        }
        for nombre, (ejecucion, falla) in casos.items():
            with self.subTest(nombre):
                codigo, salida = self.contrato("auditoria", despacho(ejecucion))
                self.assertEqual(codigo, 1, salida)
                self.assertIn(falla, salida)

    def test_anterior(self):
        viejo = despacho(None)
        impl = bloque("encargo-construccion", {"Ejecución": "Hilo: Sonnet; ninguno"}) + viejo
        for tipo, texto in (("auditoria", viejo), ("implementacion", impl), ("auditoria", despacho("texto libre"))):
            with self.subTest(tipo):
                codigo, salida = self.contrato(tipo, texto, "--anterior")
                self.assertEqual(codigo, 0, salida)
                self.assertIn("REPARTO NO COMPROBADO · contrato anterior al 2026-12-26", salida)
        codigo, salida = self.contrato("auditoria", viejo)
        self.assertEqual(codigo, 1, salida)
        self.assertIn("falta el campo «Ejecución»", salida)
        codigo, salida = self.contrato("auditoria", despacho(None, Presupuesto=None), "--anterior")
        self.assertEqual(codigo, 1, salida)
        self.assertIn("falta el campo «Presupuesto»", salida)
        codigo, salida = self.contrato("implementacion", viejo, "--anterior")
        self.assertEqual(codigo, 1, salida)
        self.assertIn("falta un bloque «encargo-construccion»", salida)


if __name__ == "__main__":
    unittest.main()

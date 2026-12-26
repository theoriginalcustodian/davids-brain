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

import subprocess, sys, shutil, time
from pathlib import Path
R = Path(r"/tmp/aud197/post")
AUD = "tests/test_agentes_vistas_auditoria.py"
IDI = "tests/test_agentes_formulario_idiomas.py"
M = [
 ("a recorte: sin except SystemExit", "agentes/recorte.py", "except SystemExit as exc:", "except KeyboardInterrupt as exc:", [AUD]),
 ("b1 imagen: sin UNIDAD", "scripts/vistas_previas.py", "or UNIDAD.search(t) or MEDIDA.search(t)", "or MEDIDA.search(t)", [AUD]),
 ("b2 imagen: sin MEDIDA", "scripts/vistas_previas.py", "or UNIDAD.search(t) or MEDIDA.search(t) or PAR_DMX.search(t)", "or UNIDAD.search(t) or PAR_DMX.search(t)", [AUD]),
 ("b3 imagen: sin PAR_DMX", "scripts/vistas_previas.py", "or MEDIDA.search(t) or PAR_DMX.search(t)\n", "or MEDIDA.search(t)\n", [AUD]),
 ("b4 imagen: sin control de numeros", "scripts/vistas_previas.py", "or any(m not in permitidas for m in CIFRA_SUELTA.findall(t))):\n            return [CONTROL_IMAGEN]", "):\n            return [CONTROL_IMAGEN]", [AUD]),
 ("b5 imagen: sin ids", "scripts/vistas_previas.py", "if (palabras & ids or any(len(i) >= 4 and i in t for i in ids) or UNIDAD", "if (UNIDAD", [AUD]),
 ("b6 imagen: sin leer SVG (textos [])", "scripts/vistas_previas.py", "    return [\" \".join(html.unescape(re.sub(r\"<[^>]+>\", \"\", t)).split()) for t in _TEXTO_SVG.findall(svg)]", "    return []", [AUD]),
 ("c camion en ocultos y no en nunca", "scripts/vistas_previas.py", "nunca |= _textos_de([[t[\"label\"] for t in plan[\"trucks\"]]], 4)", "ocultos = ocultos | _textos_de([[t[\"label\"] for t in plan[\"trucks\"]]], 4)", [AUD]),
 ("d NoAplica.motivo=sin_datos", "scripts/vistas_previas.py", "motivo = \"no_aplica\"", "motivo = \"sin_datos\"", [AUD]),
 ("e sin permitir cifras de nombres", "scripts/vistas_previas.py", "    permitidas |= {m for n in c.get(\"nombres\", []) for m in CIFRA_SUELTA.findall(n)}\n    if any(m not in permitidas and _es_oculta", "    if any(m not in permitidas and _es_oculta", ["tests/test_vistas_previas.py", "-k", "17_luces or numero_oculto"]),
 ("f _sin_internos identidad", "scripts/vistas_previas.py", "def _sin_internos(texto: str, internos: list[tuple[str, str]]) -> str:\n", "def _sin_internos(texto: str, internos: list[tuple[str, str]]) -> str:\n    return texto\n", [AUD]),
 ("g nunca del documento vacio", "scripts/vistas_previas.py", "nunca |= {i for i, _ in _internos_del_show(spec, cfg) if len(i) >= 3} |", "nunca |= set() |", [AUD]),
 ("h config ignora idioma", "scripts/vistas_previas.py", "return {**_resolver(rigspec.load_json(path), idioma), \"idioma\": idioma}", "return {**_resolver(rigspec.load_json(path), \"es\"), \"idioma\": \"es\"}", [AUD]),
 ("i convertir: listas sin convertir", "scripts/onboarding.py", "        if isinstance(v, list) and it[\"tipo\"] == \"varias\":", "        if False:", [IDI]),
 ("j mostrar_si subpreguntas sin error", "scripts/onboarding.py", "    if unico and (len(unico) != 1 or unico[0][\"sub\"] is not None):", "    if False:", ["tests/test_onboarding.py", "-k", "mostrar_si"]),
 ("k a_onboarding sin convertir", "agentes/expediente.py", "valor=ob.convertir_respuesta(ids[k], v.get(\"valor\"), plantilla))", "valor=v.get(\"valor\"))", [IDI]),
 ("l derivar planta siempre es", "agentes/derivar.py", "planta_cliente_png(rigspec.load_spec(sys.argv[1]),sys.argv[3])", "planta_cliente_png(rigspec.load_spec(sys.argv[1]),'es')", ["tests/test_agentes_derivar.py", "-k", "planta"]),
 ("m planta dibuja puntos de colgado (texto id)", "scripts/vista_ia.py", "    o += [insignia(*i) for i in insignias]\n", "    o += [insignia(*i) for i in insignias]\n    o.append(rotulo(5, 10, str(spec['rig_points'][0]['id']) if spec.get('rig_points') else 'x'))\n", [AUD]),
 ("n planta con escala (px/m)", "scripts/vista_ia.py", "    o.append(rotulo(pad, alto - 10, t[\"pie\"], 12, color=\"#5A6169\"))", "    o.append(rotulo(pad, alto - 10, t[\"pie\"] + ' ' + str(round(esc)) + ' px/m', 12, color=\"#5A6169\"))", [AUD]),
 ("o rigging sin NoAplica (hoja vacia)", "scripts/vistas_previas.py", "    if not spec.get(\"rig_points\") and not any(motor_de.values()):", "    if False:", [AUD]),
 ("p etiquetas: columna baul siempre", "scripts/vistas_previas.py", "sin=(\"baul\",) if sin_baul else ())", "sin=())", [AUD]),
 ("q mapa 'completo' siempre", "scripts/vistas_previas.py", "if len(filas) == len(todas)\n", "if True\n", [AUD]),
]
sel = sys.argv[1:]  # filtros por prefijo
for nombre, f, viejo, nuevo, tests in M:
    if sel and not any(nombre.startswith(s) for s in sel): continue
    p = R / f
    orig = p.read_text(encoding="utf-8")
    if viejo not in orig:
        print(f"{nombre:46} MUTANTE NO APLICA (texto no encontrado)"); continue
    p.write_text(orig.replace(viejo, nuevo, 1), encoding="utf-8")
    t = time.time()
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", *tests], cwd=R, capture_output=True, text=True, encoding="utf-8", timeout=900,
                           env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"})
        ult = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else r.stderr[-120:]
        estado = "MUERTO" if r.returncode != 0 else "SOBREVIVE"
    finally:
        p.write_text(orig, encoding="utf-8")
    print(f"{nombre:46} {estado:10} {time.time()-t:5.0f}s  {ult[:110]}", flush=True)

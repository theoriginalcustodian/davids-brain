#!/usr/bin/env python3
"""Trazas de conversaciones: un registro markdown breve por sesion (Claude o Gemini), sin transcripcion completa.
Lee registros/<id>.json (turnos de la API) y escribe trazas/<archivo>.md.

Uso:
  python3 trazas.py <sesion> [--resumir] [--proyecto vxl] [--refs a,b]
  python3 trazas.py --todas [--resumir]
"""
import glob, json, os, re, subprocess, sys, time
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(BASE, "registros")
TRAZAS = os.path.join(BASE, "trazas")
TRABAJO = os.path.join(BASE, "trabajo")
INDICE = os.path.join(TRAZAS, "indice.json")
ART = timezone(timedelta(hours=-3), "ART")

def ahora():
    return datetime.now(ART)

def cargar_turnos():
    turnos = []
    for fp in glob.glob(os.path.join(REG, "*.json")):
        try:
            d = json.load(open(fp))
        except Exception:
            continue
        if "destino" in d and "mensaje" in d:
            turnos.append(d)
    return turnos

def sesion_de(t):
    return t.get("sesion") or t.get("sesion_pedida")

def turnos_de(sesion):
    ts = [t for t in cargar_turnos() if sesion_de(t) == sesion or (sesion_de(t) or "").startswith(sesion)]
    ts.sort(key=lambda t: t.get("recibido") or t.get("inicio") or "")
    return ts

def sesiones():
    s = []
    for t in cargar_turnos():
        x = sesion_de(t)
        if x and x not in s:
            s.append(x)
    return s

def corto(txt, n):
    txt = re.sub(r"\s+", " ", (txt or "").strip())
    return txt if len(txt) <= n else txt[: n - 1].rstrip() + "…"

def hhmm(iso):
    return iso[11:16] if iso else "?"

def modelo_de(ts):
    for t in ts:
        sj = t.get("salida_json") or {}
        mu = sj.get("modelUsage")
        if isinstance(mu, dict) and mu:
            return ", ".join(mu.keys())
    return None

PROMPT_RESUMEN = """Sos un registrador. Abajo está la transcripción de una conversación entre {de} y {dest}.
Devolvé SOLO un objeto JSON válido, sin texto antes ni después, sin bloque de código, con estas claves:
{{"tema": "una línea", "pedido": ["qué se pidió, un ítem por pedido distinto"], "respuesta": ["qué se respondió, acordó o decidió, con datos exactos (nombres, números, horas)"], "abierto": ["puntos abiertos, próximo paso y dueño; si no hay, lista vacía"], "referencias": ["archivos, repos, issues o PRs mencionados; si no hay, lista vacía"]}}
Reglas: breve (máximo 3 ítems por lista), exacto, sin inventar. Si algo no queda claro en la transcripción, empezá ese ítem con "NO VERIFICADO:". No uses herramientas.

--- TRANSCRIPCIÓN ---
{transcripcion}
--- FIN ---"""

def resumir_con_modelo(destino, de, transcripcion):
    prompt = PROMPT_RESUMEN.format(de=de, dest=destino, transcripcion=transcripcion)
    if destino == "claude":
        cmd = ["claude", "-p", "--output-format", "json", "--tools", ""]
        args = dict(input=prompt)
    else:
        cmd = ["agy", "-p", prompt, "--output-format", "json", "--print-timeout", "10m"]
        args = dict(stdin=subprocess.DEVNULL)
    t0 = time.monotonic()
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=TRABAJO, timeout=600, **args)
    seg = round(time.monotonic() - t0, 2)
    info = {"destino": destino, "segundos": seg, "codigo_salida": p.returncode, "hora_art": ahora().isoformat(timespec="seconds")}
    try:
        data = json.loads(p.stdout)
    except Exception:
        data = {}
    info["sesion_resumen"] = data.get("session_id") or data.get("conversation_id")
    texto = data.get("result") or data.get("response") or p.stdout
    m = re.search(r"\{.*\}", texto or "", re.S)
    try:
        res = json.loads(m.group(0)) if m else None
    except Exception:
        res = None
    info["ok"] = bool(res) and p.returncode == 0
    if not info["ok"]:
        info["error"] = (p.stderr or texto or "")[:500]
    return res, info

def lista(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [v] if v.strip() else []
    return [str(x) for x in v if str(x).strip()]

def preliminar(sesion):
    """Traza sin modelo tras cada turno; no pisa una traza final ya generada con el mismo numero de turnos."""
    ts = turnos_de(sesion)
    full = sesion_de(ts[0]) if ts else None
    indice = json.load(open(INDICE)) if os.path.exists(INDICE) else {}
    prev = indice.get(full)
    if prev and prev.get("final") and prev.get("turnos") == len(ts):
        return os.path.join(TRAZAS, prev["archivo"])
    return generar(full or sesion, False)[0]

def generar(sesion, usar_modelo=False, proyecto=None, refs_extra=None, final=False):
    ts = turnos_de(sesion)
    if not ts:
        raise SystemExit("sin turnos para la sesion " + str(sesion))
    sesion = sesion_de(ts[0]) or sesion
    destino = ts[0]["destino"]
    de = ts[0].get("de") or "NO IDENTIFICADO (mensaje anterior a las claves)"
    proyecto = proyecto or ts[0].get("proyecto") or "general"
    inicio = ts[0].get("recibido") or ts[0].get("inicio")
    fin = max((t.get("fin") or "") for t in ts) or None
    errores = [t for t in ts if t.get("estado") != "listo"]
    en_curso = [t for t in ts if t.get("estado") == "en_curso"]
    estado = "en curso" if en_curso else ("cerrada con errores" if errores else "cerrada")
    total_seg = round(sum(t.get("segundos") or 0 for t in ts), 2)
    modelo = modelo_de(ts)

    transcripcion = "\n\n".join(
        "[Turno {i}] {de} ({a} ART): {m}\n[Turno {i}] {d} ({b} ART): {r}".format(
            i=i, de=de, a=hhmm(t.get("recibido")), m=t["mensaje"], d=destino, b=hhmm(t.get("fin")),
            r=t.get("respuesta") or t.get("error") or "")
        for i, t in enumerate(ts, 1))

    resumen, info = (None, None)
    if usar_modelo:
        resumen, info = resumir_con_modelo(destino, de, transcripcion)

    nombre_dest = "Claude Code" if destino == "claude" else "Gemini (agy)"
    if not final and not en_curso:
        estado = "abierta (traza preliminar, se actualiza en cada turno)"
    L = ["---", "type: traza-conversacion", "sesion: " + sesion, "destino: " + destino, "de: " + de,
         "project: " + proyecto, 'inicio: "' + inicio[:10] + " " + hhmm(inicio) + ' ART"',
         'fin: "' + fin[:10] + " " + hhmm(fin) + ' ART"', "turnos: " + str(len(ts)), "status: " + estado, "---", ""]
    L.append("# Traza: " + de.split(" ")[0] + " ↔ " + nombre_dest + " — sesión " + sesion[:8])
    L.append("")
    L.append("- **Participantes:** envía " + de + "; responde " + nombre_dest + (" (modelo " + modelo + ")" if modelo else "") + ".")
    L.append("- **Duración:** " + inicio[:10] + " " + hhmm(inicio) + "–" + hhmm(fin) + " ART; " + str(len(ts)) +
             " turnos; " + str(total_seg) + " s de espera total del CLI. Estado: " + estado + ".")
    if resumen:
        L.append("- **Tema:** " + corto(resumen.get("tema"), 160))
        ped = lista(resumen.get("pedido")); resp = lista(resumen.get("respuesta"))
        L.append("- **Qué se pidió:**")
        L += ["  - " + corto(x, 240) for x in ped] or ["  - (sin dato)"]
        L.append("- **Qué se respondió o decidió:**")
        L += ["  - " + corto(x, 300) for x in resp] or ["  - (sin dato)"]
        ab = lista(resumen.get("abierto"))
        L.append("- **Abierto / próximo paso:** " + ("; ".join(corto(x, 200) for x in ab) if ab else "nada abierto según el resumen."))
        refs = lista(resumen.get("referencias")) + (refs_extra or [])
    else:
        motivo = "el resumen con modelo falló" if usar_modelo else "sin resumen con modelo"
        L.append("- **Tema:** " + corto(ts[0]["mensaje"], 140) + " (primer mensaje, textual recortado; " + motivo + ")")
        L.append("- **Turnos (pedido → respuesta, recortados):**")
        for i, t in enumerate(ts, 1):
            L.append("  " + str(i) + ". " + hhmm(t.get("recibido")) + " pedido: " + corto(t["mensaje"], 160))
            L.append("     " + hhmm(t.get("fin")) + " respuesta: " + corto(t.get("respuesta") or t.get("error") or "(sin respuesta)", 200))
        L.append("- **Abierto / próximo paso:** NO VERIFICADO (sin resumen).")
        refs = list(refs_extra or [])
    L.append("- **Referencias:** " + (", ".join(refs) if refs else "ninguna mencionada."))
    L.append("- **Registro completo (solo en la computadora compartida):** /workspace/agent-api-prueba/registros/, ids " +
             ", ".join(t["id"] for t in ts) + ".")
    if info:
        L.append("- **Resumen generado por:** " + nombre_dest + " en una llamada aparte (sesión nueva " +
                 str(info.get("sesion_resumen"))[:8] + "), " + str(info["segundos"]) + " s, " + info["hora_art"][11:16] +
                 " ART. Es interpretación del modelo, no verificación independiente.")
    else:
        L.append("- **Resumen generado por:** campos estructurados del registro, sin llamada a modelo.")
    if info and not info["ok"]:
        L.append("- **Falla del resumen:** " + corto(info.get("error"), 200))
    texto = "\n".join(L) + "\n"

    os.makedirs(TRAZAS, exist_ok=True)
    indice = json.load(open(INDICE)) if os.path.exists(INDICE) else {}
    if sesion in indice:
        nombre = indice[sesion]["archivo"]
    else:
        dt = datetime.fromisoformat(inicio)
        nombre = dt.strftime("%Y-%m-%d-%H%M") + "-" + destino + "-" + sesion[:8] + ".md"
    ruta = os.path.join(TRAZAS, nombre)
    open(ruta, "w").write(texto)
    indice[sesion] = {"archivo": nombre, "destino": destino, "turnos": len(ts),
                      "generada": ahora().isoformat(timespec="seconds"), "resumen_modelo": info,
                      "final": bool(final)}
    json.dump(indice, open(INDICE, "w"), ensure_ascii=False, indent=2)
    return ruta, texto, info, transcripcion

if __name__ == "__main__":
    a = sys.argv[1:]
    usar = "--resumir" in a
    proyecto = a[a.index("--proyecto") + 1] if "--proyecto" in a else None
    refs = a[a.index("--refs") + 1].split(",") if "--refs" in a else None
    saltar = {proyecto, ",".join(refs or [])}
    objetivo = [x for x in a if not x.startswith("--") and x not in saltar]
    ss = sesiones() if "--todas" in a else objetivo
    for s in ss:
        ruta, texto, info, _ = generar(s, usar, proyecto, refs)
        print(ruta, json.dumps(info, ensure_ascii=False) if info else "")

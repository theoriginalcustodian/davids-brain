#!/usr/bin/env python3
"""Prueba minima: API local (solo 127.0.0.1) para enviar y leer mensajes a Claude Code y Gemini (agy)."""
import hashlib, hmac, json, os, subprocess, threading, time, uuid
import trazas
import publicar
from datetime import datetime, timezone, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(BASE, "registros")
TRABAJO = os.path.join(BASE, "trabajo")
LOG = os.path.join(REG, "intercambios.jsonl")
HASHES = os.path.join(BASE, "claves", "hashes.json")
ART = timezone(timedelta(hours=-3), "ART")
HOST, PORT = "127.0.0.1", 8765
TIMEOUT = 600
lock = threading.Lock()

def autenticar(headers):
    """Devuelve el usuario dueno de la clave, o None. Acepta 'Authorization: Bearer <clave>' o 'X-API-Key: <clave>'."""
    clave = None
    a = headers.get("Authorization") or ""
    if a.lower().startswith("bearer "):
        clave = a[7:].strip()
    elif headers.get("X-API-Key"):
        clave = headers.get("X-API-Key").strip()
    if not clave:
        return None
    try:
        hashes = json.load(open(HASHES))
    except Exception:
        return None
    h = hashlib.sha256(clave.encode()).hexdigest()
    usuario = None
    for hh, u in hashes.items():
        if hmac.compare_digest(hh, h):
            usuario = u
    return usuario
jobs = {}

def ahora():
    return datetime.now(ART).isoformat(timespec="seconds")

def log(ev):
    with lock:
        with open(LOG, "a") as f:
            f.write(json.dumps(ev, ensure_ascii=False) + "\n")

def guardar(job):
    with open(os.path.join(REG, job["id"] + ".json"), "w") as f:
        json.dump(job, f, ensure_ascii=False, indent=2)

def comando(destino, mensaje, sesion):
    if destino == "claude":
        # --tools "" desactiva todas las herramientas: solo conversacion.
        cmd = ["claude", "-p", "--output-format", "json", "--tools", ""]
        if sesion:
            cmd += ["--resume", sesion]
    else:
        cmd = ["agy", "-p", mensaje, "--output-format", "json", "--print-timeout", "10m"]
        if sesion:
            cmd += ["--conversation", sesion]
    return cmd

def buscar_sesion(obj):
    """Busca un id de sesion/conversacion en la salida JSON de forma tolerante."""
    claves = ("session_id", "conversation_id", "conversationId", "sessionId", "id")
    if isinstance(obj, dict):
        for k in claves:
            v = obj.get(k)
            if isinstance(v, str) and len(v) >= 8:
                return v
        for v in obj.values():
            r = buscar_sesion(v)
            if r:
                return r
    if isinstance(obj, list):
        for v in obj:
            r = buscar_sesion(v)
            if r:
                return r
    return None

def buscar_texto(obj):
    for k in ("result", "response", "text", "content", "output", "message"):
        if isinstance(obj, dict) and k in obj:
            v = obj[k]
            if isinstance(v, str):
                return v
            r = buscar_texto(v)
            if r:
                return r
    return None

def correr(job):
    destino, mensaje, sesion = job["destino"], job["mensaje"], job.get("sesion_pedida")
    cmd = comando(destino, mensaje, sesion)
    job["comando"] = cmd if destino == "claude" else cmd[:2] + ["<mensaje>"] + cmd[3:]
    job["inicio"] = ahora()
    t0 = time.monotonic()
    log({"evento": "inicio", "id": job["id"], "destino": destino, "sesion_pedida": sesion, "mensaje": mensaje, "hora_art": job["inicio"]})
    try:
        if destino == "claude":
            p = subprocess.run(cmd, input=mensaje, capture_output=True, text=True, cwd=TRABAJO, timeout=TIMEOUT)
        else:
            p = subprocess.run(cmd, capture_output=True, text=True, cwd=TRABAJO, timeout=TIMEOUT, stdin=subprocess.DEVNULL)
        job["codigo_salida"] = p.returncode
        job["stdout"] = p.stdout
        job["stderr"] = p.stderr
        try:
            data = json.loads(p.stdout)
        except Exception:
            data = None
            for line in reversed(p.stdout.strip().splitlines()):
                try:
                    data = json.loads(line); break
                except Exception:
                    pass
        job["salida_json"] = data
        if data is not None:
            job["respuesta"] = buscar_texto(data) or p.stdout.strip()
            job["sesion"] = buscar_sesion(data) or sesion
        else:
            job["respuesta"] = p.stdout.strip()
            job["sesion"] = sesion
        job["estado"] = "listo" if p.returncode == 0 else "error"
    except subprocess.TimeoutExpired:
        job["estado"] = "error"; job["error"] = f"timeout {TIMEOUT}s"
    except Exception as e:
        job["estado"] = "error"; job["error"] = repr(e)
    job["fin"] = ahora()
    job["segundos"] = round(time.monotonic() - t0, 2)
    guardar(job)
    try:
        if job.get("sesion"):
            job["traza_preliminar"] = trazas.preliminar(job["sesion"])
            guardar(job)
    except Exception as e:
        job["traza_error"] = repr(e)
    log({"evento": "fin", "id": job["id"], "destino": destino, "estado": job["estado"], "sesion": job.get("sesion"),
         "segundos": job["segundos"], "hora_art": job["fin"], "respuesta": job.get("respuesta"), "error": job.get("error")})

cierres = {}

def publicar_activo():
    return os.path.exists(os.path.join(BASE, "PUBLICAR_ACTIVO"))

def cerrar(cid, sesion, resumir, proyecto):
    c = cierres[cid]
    t0 = time.monotonic()
    try:
        ruta, texto, info, _ = trazas.generar(sesion, resumir, proyecto, None, final=True)
        c.update(estado="listo", archivo=ruta, resumen_modelo=info)
        if publicar_activo():
            try:
                c["publicacion"] = publicar.publicar(ruta)
            except Exception as e:
                c["publicacion"] = {"estado": "error", "error": str(e)[:500]}
        else:
            c["publicacion"] = {"estado": "desactivada"}
    except BaseException as e:
        c.update(estado="error", error=repr(e))
    c["segundos"] = round(time.monotonic() - t0, 2); c["fin"] = ahora()
    log({"evento": "cierre", "id": cid, "sesion": sesion, "estado": c["estado"], "archivo": c.get("archivo"), "publicacion": c.get("publicacion"), "hora_art": c["fin"]})

class H(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False, indent=2).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def _auth(self):
        u = autenticar(self.headers)
        if not u:
            log({"evento": "auth_rechazada", "metodo": self.command, "ruta": self.path.split("?")[0],
                 "origen": self.headers.get("CF-Connecting-IP") or self.client_address[0], "hora_art": ahora()})
            self._json(401, {"error": "no autorizado: falta o no coincide la clave (Authorization: Bearer <clave> o X-API-Key)"})
        return u

    def do_POST(self):
        usuario = self._auth()
        if not usuario:
            return
        self.usuario = usuario
        if self.path == "/cerrar":
            try:
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            except Exception:
                return self._json(400, {"error": "JSON invalido"})
            sesion = body.get("sesion")
            if not isinstance(sesion, str) or not trazas.turnos_de(sesion):
                return self._json(404, {"error": "sesion desconocida"})
            cid = uuid.uuid4().hex[:12]
            cierres[cid] = {"id": cid, "cerrado_por": self.usuario, "sesion": sesion, "estado": "en_curso", "recibido": ahora()}
            threading.Thread(target=cerrar, args=(cid, sesion, body.get("resumir", True) is not False, body.get("proyecto")), daemon=True).start()
            return self._json(202, {"id": cid, "estado": "en_curso"})
        if self.path != "/enviar":
            return self._json(404, {"error": "usar POST /enviar"})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except Exception:
            return self._json(400, {"error": "JSON invalido"})
        destino = body.get("destino"); mensaje = body.get("mensaje"); sesion = body.get("sesion")
        if destino not in ("claude", "gemini") or not isinstance(mensaje, str) or not mensaje.strip():
            return self._json(400, {"error": "destino debe ser claude|gemini y mensaje no vacio"})
        jid = uuid.uuid4().hex[:12]
        job = {"id": jid, "usuario": self.usuario, "destino": destino, "mensaje": mensaje, "sesion_pedida": sesion, "estado": "en_curso", "recibido": ahora()}
        if isinstance(body.get("de"), str) and body["de"] != self.usuario:
            job["de_declarado_ignorado"] = body["de"]
        job["de"] = self.usuario
        if isinstance(body.get("proyecto"), str): job["proyecto"] = body["proyecto"]
        jobs[jid] = job; guardar(job)
        threading.Thread(target=correr, args=(job,), daemon=True).start()
        self._json(202, {"id": jid, "estado": "en_curso", "recibido": job["recibido"]})

    def do_GET(self):
        usuario = self._auth()
        if not usuario:
            return
        self.usuario = usuario
        if self.path == "/yo":
            return self._json(200, {"usuario": usuario, "hora_art": ahora()})
        if self.path.startswith("/cierres/"):
            c = cierres.get(self.path.split("/cierres/", 1)[1].strip("/"))
            return self._json(200 if c else 404, c or {"error": "id desconocido"})
        if self.path.startswith("/trazas/"):
            s = self.path.split("/trazas/", 1)[1].strip("/")
            ts = trazas.turnos_de(s) if s else []
            ind = json.load(open(trazas.INDICE)) if os.path.exists(trazas.INDICE) else {}
            full = trazas.sesion_de(ts[0]) if ts else None
            if full and full in ind:
                fp = os.path.join(trazas.TRAZAS, ind[full]["archivo"])
                b = open(fp, "rb").read()
                self.send_response(200); self.send_header("Content-Type", "text/markdown; charset=utf-8")
                self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b); return
            return self._json(404, {"error": "sin traza"})
        if self.path == "/salud":
            return self._json(200, {"ok": True, "hora_art": ahora(), "publicar_en_github": publicar_activo()})
        if self.path.startswith("/mensajes/"):
            jid = self.path.split("/mensajes/", 1)[1].strip("/")
            job = jobs.get(jid)
            if not job:
                fp = os.path.join(REG, jid + ".json")
                if os.path.exists(fp):
                    job = json.load(open(fp))
            if not job:
                return self._json(404, {"error": "id desconocido"})
            campos = ("id", "de", "usuario", "de_declarado_ignorado", "destino", "estado", "mensaje", "sesion_pedida", "sesion", "respuesta", "segundos",
                      "recibido", "inicio", "fin", "codigo_salida", "stderr", "error", "traza_preliminar", "traza_error")
            return self._json(200, {k: job.get(k) for k in campos if k in job})
        self._json(404, {"error": "usar GET /mensajes/<id>"})

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    ThreadingHTTPServer((HOST, PORT), H).serve_forever()

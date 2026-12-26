#!/usr/bin/env bash
# Valida un contrato o un cierre. Uso: validar-contrato.sh implementacion|mecanica|auditoria|handoff-sprint|cierre-sprint <archivo.md> [--repo DIR] [--anterior]
# Usa las plantillas de este repo, así funciona igual en la nube y en la PC.
set -euo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"
export PLANTILLAS_PATRONES_DIR="$aqui/../references/plantillas-patrones"
tipo="${1:-}"; archivo="${2:-}"
[ -n "$archivo" ] || { sed -n 2p "$0"; exit 2; }
shift 2
py="$(command -v python3 || true)"; "${py:-python}" -c '' 2>/dev/null || py=python
py="${py:-python}"
plantilla() { "$py" -X utf8 "$aqui/validar_plantilla.py" --plantillas "$PLANTILLAS_PATRONES_DIR" --exigir "$1" "$archivo"; }
despacho() { "$py" -X utf8 "$aqui/validar_despacho.py" "$archivo" --config "$PLANTILLAS_PATRONES_DIR/niveles_riesgo.json" "$@"; }
case "$tipo" in
  implementacion) despacho --exigir encargo-construccion "$@" ;;
  mecanica)       plantilla tarea-mecanica ;;
  auditoria)      despacho "$@" ;;
  handoff-sprint) plantilla handoff-sprint ;;
  cierre-sprint)  plantilla handoff-sprint; plantilla informe-sprint ;;
  *) sed -n 2p "$0"; exit 2 ;;
esac

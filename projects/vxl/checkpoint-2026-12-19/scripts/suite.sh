#!/usr/bin/env bash
# Suite completa de vxl-lighting, un archivo de tests por proceso. Uso, desde la raíz del repo y con el árbol limpio: suite.sh [procesos]
# En la PC, con 9 procesos, tarda unos 17 minutos. En la nube, empezar con tantos procesos como núcleos (nproc).
O=$(mktemp -d); I=$SECONDS; echo "sha $(git rev-parse --short HEAD) · salidas en $O"
ls tests/test_*.py | xargs -P "${1:-$(nproc)}" -I{} bash -c 'b=$(basename {} .py); python -m pytest -q {} -p no:cacheprovider > '"$O"'/$b.txt 2>&1; echo $? > '"$O"'/$b.rc'
mal=0; for f in "$O"/*.rc; do [ "$(cat "$f")" = 0 ] || { mal=1; echo "FALLA $(basename "$f" .rc)"; tail -12 "${f%.rc}.txt"; }; done
grep -hoE "[0-9]+ passed" "$O"/*.txt | awk '{s+=$1} END {print s" passed"}'; grep -hoE "[0-9]+ (failed|error)" "$O"/*.txt | sort | uniq -c
echo "archivos $(ls "$O"/*.rc | wc -l) · $((SECONDS-I)) s · sucio: $(git status --porcelain | wc -l)"; exit $mal

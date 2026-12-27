#!/bin/bash
# lanza.sh <carpeta> <ancho> <alto> <muestras> <paso> <procesos> [planos...]: reintenta cada plano hasta tenerlo completo
D=$(cd "$(dirname "$0")" && pwd); PY=${PY:-python3}; o=$1 W=$2 H=$3 s=$4 k=$5 n=$6; shift 6; mkdir -p "$o/logs"
[ $# -eq 0 ] && set -- $($PY -c "import json;print(*[p['id'] for p in json.load(open('$D/../${VID:+videos/$VID/}planos.json'))['planos']])")
export D PY o W H s k
printf '%s\n' "$@" | xargs -P "$n" -I{} bash -c 'for i in $(seq 60); do $PY $D/render.py {} $o $W $H $s $k >> $o/logs/{}.log 2>&1 && break; echo "REINTENTO $i" >> $o/logs/{}.log; done'

#!/bin/bash
# Doble clic para ver la web en tu ordenador. Cierra esta ventana para pararla.
cd "$(dirname "$0")"
PUERTO=8123
( sleep 1; open "http://localhost:$PUERTO/it" ) &
python3 -m http.server $PUERTO

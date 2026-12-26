#!/bin/bash
# uso: f5.sh prefixo lote...
p=$1; shift
for i in $*; do ferramentas/venv/Scripts/python -W ignore ferramentas/lotes5.py aplica trabalho/lotes5/t$i.txt | grep -v "^ok" | tail -3; done
ferramentas/venv/Scripts/python ferramentas/roteiro5.py monta $p

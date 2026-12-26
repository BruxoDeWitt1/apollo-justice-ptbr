#!/bin/bash
# uso: f6.sh prefixo lote...   (avisos: 3 LINHAS = passa de 2 linhas na caixa; corrigir com fix.txt)
export JOGO=gs6 PYTHONIOENCODING=utf-8; p=$1; shift
for i in $*; do ferramentas/venv/Scripts/python -W ignore ferramentas/lotes6.py aplica trabalho/lotes6/t$i.txt | grep -v "^ok" | tail -3; done
ferramentas/venv/Scripts/python ferramentas/roteiro5.py monta $p | grep -v FALTA | sed 's/ LINHAS//'

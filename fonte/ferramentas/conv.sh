# converte tudo o que mudou, em 4 partes, e confere que nada ficou pendente
export PYTHONIOENCODING=utf-8; P=venv/Scripts/python; T=${S:-.}
for i in 0 1 2 3; do (timeout 118 $P nomes_tex.py $i/4 > $T/nt$i.txt 2>&1; echo "rc=$?" >> $T/nt$i.txt) & done; wait
cat $T/nt[0-3].txt | grep -c OK; grep -hE "VERIFICAR|Error|rc=[^0]" $T/nt[0-3].txt
$P - <<'Q'
from pathlib import Path
B=Path('..'); R=B/'ref_nomes/natives'; L={p.relative_to(R/'stm').as_posix().replace('/','__').replace('.tex.719230324',''):p for p in [*R.rglob('*.en'),*R.rglob('*.719230324')]}; n=0
for f in sorted((B/'traducao/imagens/nomes').glob('*.png')):
    o=B/'mod/natives'/L[f.stem].relative_to(R)
    if not o.exists() or o.stat().st_mtime<f.stat().st_mtime: n+=1; print('PENDENTE',f.stem)
print('pendentes',n)
Q

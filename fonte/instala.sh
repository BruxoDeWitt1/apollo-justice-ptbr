#!/bin/bash
# instala o mod se o jogo estiver fechado (nunca toca no patch_001)
cd "$(dirname "$0")"; G="/c/Program Files (x86)/Steam/steamapps/common/Apollo Justice Ace Attorney Trilogy"; F=re_chunk_000.pak.patch_002.pak
if tasklist | grep -qi GS456; then echo "JOGO ABERTO: nao instalei"; else cp mod/$F "$G/$F" && cmp mod/$F "$G/$F" && echo INSTALADO; fi

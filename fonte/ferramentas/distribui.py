# gera distribuicao/Apollo-Justice-PT-BR.zip a partir do pak de mod/.  uso: python distribui.py 0.9
import sys,hashlib,zipfile
from pathlib import Path
B=Path(__file__).resolve().parent.parent; D=B/'distribuicao'; P=D/'pacote'
PAK=B/'mod/re_chunk_000.pak.patch_002.pak'; versao=sys.argv[1]
h=hashlib.sha256(PAK.read_bytes()).hexdigest()
def crlf(t): return t.replace('\r\n','\n').replace('\n','\r\n')
with zipfile.ZipFile(D/'Apollo-Justice-PT-BR.zip','w',zipfile.ZIP_DEFLATED) as z:
    # o PowerShell 5.1 e o Bloco de Notas precisam do BOM para ler os acentos
    z.writestr('LEIA-ME.txt',crlf((P/'LEIA-ME.txt').read_text('utf-8')).encode('utf-8-sig'))
    for n in ('Instalar.bat','Desinstalar.bat'): z.writestr(n,crlf((P/n).read_text('ascii')).encode('ascii'))
    z.writestr('arquivos/instalador.ps1',crlf((P/'arquivos/instalador.ps1').read_text('utf-8')).encode('utf-8-sig'))
    z.writestr('arquivos/versao.txt',f'{versao}\r\n{h}\r\n')
    z.write(PAK,'arquivos/'+PAK.name,zipfile.ZIP_STORED)
print('versao',versao,h,(D/'Apollo-Justice-PT-BR.zip').stat().st_size)

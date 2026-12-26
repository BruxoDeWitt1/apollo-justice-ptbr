# Apollo Justice em português

Tradução PT-BR de *Apollo Justice: Ace Attorney Trilogy* (Steam), por **Bruxo DeWitt**.

**[Baixar e ver como instalar](https://bruxodewitt1.github.io/apollo-justice-ptbr/)** · [Todas as versões](https://github.com/BruxoDeWitt1/apollo-justice-ptbr/releases) · [Relatar um erro](https://github.com/BruxoDeWitt1/apollo-justice-ptbr/issues)

> **Versão de testes.** Os três jogos estão traduzidos, mas ainda não foram jogados do começo ao fim com a tradução. Pode haver frases cortadas ou imagens fora do lugar.

## O que está traduzido

- Falas de todos os episódios dos três jogos, incluindo os extras.
- Menus, provas, gritos e letreiros.
- A maior parte das placas e dos cartazes dos cenários.

Continuam em inglês as vozes, o museu (ilustrações e músicas) e alguns detalhes pequenos dos cenários.

## Instalação rápida

1. Baixe o `Apollo-Justice-PT-BR.zip` e extraia tudo.
2. Com o jogo fechado, abra o `Instalar.bat`. Se preferir fazer à mão, copie o `re_chunk_000.pak.patch_002.pak` da pasta `arquivos` para a pasta do jogo.
3. No jogo, deixe o texto em **English**. A tradução ocupa o lugar do inglês.

Para remover, apague **somente** o `re_chunk_000.pak.patch_002.pak`. Os outros `.pak` são do jogo.

## Código-fonte

> **Cuidado com spoilers:** os textos em `fonte/traducao/` e o glossário revelam a história dos três jogos.

| Pasta ou arquivo | O que tem |
| --- | --- |
| `fonte/traducao/gs4`, `gs5`, `gs6` | Falas do primeiro, segundo e terceiro jogo |
| `fonte/traducao/msg` | Menus, provas e outros textos de interface |
| `fonte/GLOSSARIO.md` | Nomes e termos adotados |
| `fonte/ferramentas` | Scripts em Python que extraem, montam e empacotam |
| `fonte/distribuicao/pacote` | Instalador que vai no .zip |

Cada linha dos textos é `número=fala traduzida`. Mantenha o número e as marcas: `/`, `^` e `[n]` no primeiro jogo; `[ ]`, `§` e `|` nos outros dois.

### O que não está aqui

Os arquivos do jogo (roteiro original, fontes e imagens) não são distribuídos. Os scripts extraem os textos e as fontes da sua própria cópia. As imagens traduzidas também ficaram de fora, porque são feitas sobre a arte da Capcom, então o pacote gerado por estes passos traduz **só os textos**. Os scripts de imagem estão incluídos como referência. O mod completo está em [Releases](https://github.com/BruxoDeWitt1/apollo-justice-ptbr/releases).

### Refazer os textos

Você precisa do jogo na Steam, no Windows, do Python 3.12 e do Git. Se o jogo não estiver em `C:\Program Files (x86)\Steam`, corrija o caminho em `extrair.py` e `pacote.py`. No PowerShell:

```powershell
git clone https://github.com/BruxoDeWitt1/apollo-justice-ptbr.git
cd apollo-justice-ptbr\fonte
git clone https://github.com/Aclios/AJT-Tools.git ferramentas\AJT-Tools
git -C ferramentas\AJT-Tools checkout 86e8ddac0ea26102e88adef5d043051f95daa58a
curl.exe -L -o ferramentas\AJT-Tools\AJ_AAT_STM_Release.list https://raw.githubusercontent.com/Ekey/REE.PAK.Tool/ad05ce82c9e7412b95d410ae46be44416b23bef4/Projects/AJ_AAT_STM_Release.list
python -m venv ferramentas\venv
ferramentas\venv\Scripts\python -m pip install -r requirements.txt
$env:PYTHONIOENCODING = 'utf-8'

# 1. Extrai os textos e as fontes do jogo (só leitura)
mkdir trabalho\msg, trabalho\gs4, mod\natives\stm
ferramentas\venv\Scripts\python ferramentas\extrair.py
ferramentas\venv\Scripts\python ferramentas\medir.py
ferramentas\venv\Scripts\python ferramentas\medir2.py
ferramentas\venv\Scripts\python ferramentas\mensagens.py exporta

# 2. Monta os textos em português
ferramentas\venv\Scripts\python ferramentas\roteiro4.py monta
$env:JOGO = 'gs5'; ferramentas\venv\Scripts\python ferramentas\roteiro5.py monta
$env:JOGO = 'gs6'; ferramentas\venv\Scripts\python ferramentas\roteiro5.py monta
ferramentas\venv\Scripts\python ferramentas\mensagens.py monta

# 3. Gera mod\re_chunk_000.pak.patch_002.pak
ferramentas\venv\Scripts\python ferramentas\pacote.py
```

O resultado fica em `fonte\mod`. Nada é instalado no jogo sozinho.

## Como ajudar

Achou um erro? Abra uma [issue](https://github.com/BruxoDeWitt1/apollo-justice-ptbr/issues) com um print e o nome do episódio, sem spoilers no título. Para corrigir direto, edite o arquivo em `fonte/traducao/` e mande um pull request.

## Créditos

- **Tradução e projeto:** Bruxo DeWitt
- **Ferramentas para os arquivos do jogo:** [AJT-Tools](https://github.com/Aclios/AJT-Tools), de Aclios
- **Lista de nomes dos arquivos do jogo:** [REE.PAK.Tool](https://github.com/Ekey/REE.PAK.Tool), de Ekey

## Licença

Código em MIT e textos da tradução em CC BY-NC-SA 4.0. Veja os detalhes em [LICENSE.md](LICENSE.md).

Projeto de fãs, gratuito e sem ligação com a Capcom. *Ace Attorney* e seus personagens pertencem à Capcom. É preciso ter o jogo original.

# Instalador da tradução PT-BR de Apollo Justice: Ace Attorney Trilogy (Steam)
# Copia UM arquivo para a pasta do jogo. Não altera nenhum arquivo original nem os saves.
param([ValidateSet('instalar','remover')][string]$Acao = 'instalar', [string]$Pasta = '')
$ErrorActionPreference = 'Stop'
$Nome   = 'Apollo Justice Ace Attorney Trilogy'
$Mod    = 're_chunk_000.pak.patch_002.pak'
$Marca  = 'traducao_ptbr.txt'
$Guarda = "$Mod.antes-da-traducao"

function Get-Resumo($arquivo) { (Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash.ToLower() }
function Test-Jogo($p) { $p -and (Test-Path -LiteralPath (Join-Path $p 'GS456.exe')) -and (Test-Path -LiteralPath (Join-Path $p 're_chunk_000.pak')) }
function Find-Jogo {
    $steam = @()
    foreach ($r in @(@('HKCU:\Software\Valve\Steam','SteamPath'), @('HKLM:\SOFTWARE\WOW6432Node\Valve\Steam','InstallPath'))) {
        try { $steam += (Get-ItemProperty -Path $r[0] -ErrorAction Stop).($r[1]) } catch {}
    }
    foreach ($s in ($steam | Where-Object { $_ } | ForEach-Object { $_.Replace('/','\') })) {
        $bibliotecas = @($s)
        $lista = Join-Path $s 'steamapps\libraryfolders.vdf'
        if (Test-Path -LiteralPath $lista) {
            foreach ($linha in (Get-Content -LiteralPath $lista -Encoding UTF8)) {
                if ($linha -match '"path"\s+"(.+)"') { $bibliotecas += $Matches[1].Replace('\\','\') }
            }
        }
        foreach ($b in $bibliotecas) {
            $p = "$b\steamapps\common\$Nome"
            if (Test-Jogo $p) { return $p }
        }
    }
}

try {
    Write-Host ''
    Write-Host '  Apollo Justice: Ace Attorney Trilogy em português' -ForegroundColor Yellow
    Write-Host '  Tradução de Bruxo DeWitt'
    Write-Host ''
    $versao, $esperado = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'versao.txt') -Encoding UTF8

    # 1. Achar o jogo
    if (-not $Pasta) { $Pasta = Find-Jogo }
    if (-not (Test-Jogo $Pasta)) {
        Write-Host 'Não achei o jogo sozinho.'
        Write-Host 'Na Steam: clique com o botão direito no jogo > Gerenciar > Ver arquivos locais.'
        $Pasta = (Read-Host 'Copie o endereço da pasta que abriu, cole aqui e aperte Enter').Trim().Trim('"')
        if (-not (Test-Jogo $Pasta)) { throw 'Essa pasta não é a do jogo (o arquivo GS456.exe não está nela).' }
    }
    Write-Host "Jogo encontrado em: $Pasta"
    if (Get-Process -Name 'GS456' -ErrorAction SilentlyContinue) { throw 'O jogo está aberto. Feche o jogo e tente de novo.' }

    $destino = Join-Path $Pasta $Mod
    $marca   = Join-Path $Pasta $Marca
    $guarda  = Join-Path $Pasta $Guarda
    $atual = $null; $nosso = $false
    if (Test-Path -LiteralPath $destino) {
        $atual = Get-Resumo $destino
        $anterior = if (Test-Path -LiteralPath $marca) { (Get-Content -LiteralPath $marca -Encoding UTF8)[1] }
        $nosso = ($atual -eq $esperado) -or ($atual -eq $anterior)
    }

    if ($Acao -eq 'remover') {
        if (-not $atual) { Write-Host 'A tradução não está instalada. Nada a fazer.' -ForegroundColor Green; exit 0 }
        if (-not $nosso) {
            Write-Host "O arquivo $Mod não é desta versão da tradução."
            Write-Host 'Pode ser outra versão dela, outro mod ou uma atualização oficial do jogo.'
            if ((Read-Host 'Apagar mesmo assim? (S/N)') -notmatch '^\s*s') { Write-Host 'Nada foi alterado.'; exit 0 }
        }
        Remove-Item -LiteralPath $destino -Force
        if (Test-Path -LiteralPath $marca) { Remove-Item -LiteralPath $marca -Force }
        if (Test-Path -LiteralPath $guarda) {
            Move-Item -LiteralPath $guarda -Destination $destino
            Write-Host 'O arquivo que existia antes da tradução foi devolvido ao lugar.'
        }
        Write-Host 'Pronto! A tradução foi removida e o jogo voltou ao que era.' -ForegroundColor Green
        exit 0
    }

    # 2. Conferir o pacote baixado
    $origem = Join-Path $PSScriptRoot $Mod
    if (-not (Test-Path -LiteralPath $origem)) { throw 'Falta o arquivo da tradução. Extraia o .zip inteiro (Extrair tudo) e tente de novo.' }
    Write-Host 'Conferindo o arquivo baixado...'
    if ((Get-Resumo $origem) -ne $esperado) { throw 'O arquivo da tradução está incompleto ou corrompido. Baixe o .zip novamente.' }
    if (-not (Test-Path -LiteralPath (Join-Path $Pasta 're_chunk_000.pak.patch_001.pak'))) { throw 'O jogo parece incompleto (falta o patch_001). Na Steam: Propriedades > Arquivos instalados > Verificar integridade.' }

    # 3. Copiar com segurança
    if ($atual -and -not $nosso) {
        Write-Host "Já existe um arquivo $Mod na pasta do jogo."
        Write-Host 'Pode ser outra versão da tradução, outro mod ou uma atualização oficial do jogo.'
        if ((Read-Host 'Guardar uma cópia dele e instalar a tradução? (S/N)') -notmatch '^\s*s') { Write-Host 'Nada foi alterado.'; exit 0 }
        if (Test-Path -LiteralPath $guarda) { throw "Já existe uma cópia guardada ($Guarda). Mova esse arquivo para outra pasta e tente de novo." }
    }
    if ($atual -ne $esperado) {
        Write-Host 'Copiando a tradução...'
        $temp = "$destino.tmp"
        try {
            Copy-Item -LiteralPath $origem -Destination $temp -Force
            if ((Get-Resumo $temp) -ne $esperado) { throw 'A cópia saiu com erro. Confira o espaço livre no disco e tente de novo.' }
            if ($atual -and -not $nosso) { Move-Item -LiteralPath $destino -Destination $guarda }
            Move-Item -LiteralPath $temp -Destination $destino -Force
        } finally { if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Force } }
    }
    Set-Content -LiteralPath $marca -Value $versao, $esperado -Encoding UTF8
    Write-Host ''
    Write-Host "Pronto! Tradução $versao instalada." -ForegroundColor Green
    Write-Host 'Abra o jogo pela Steam e deixe o idioma do texto em inglês (English):'
    Write-Host 'a tradução ocupa o lugar do inglês.'
    exit 0
} catch [System.UnauthorizedAccessException] {
    Write-Host 'O Windows não deixou alterar a pasta do jogo.' -ForegroundColor Red
    Write-Host 'Clique com o botão direito no arquivo .bat e escolha "Executar como administrador".'
    exit 1
} catch {
    Write-Host "Não deu certo: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

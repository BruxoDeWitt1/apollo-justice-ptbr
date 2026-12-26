@echo off
title Apollo Justice PT-BR
if not exist "%~dp0arquivos\instalador.ps1" (
  echo.
  echo  Extraia o .zip antes: botao direito nele, "Extrair tudo".
  echo  Depois abra este arquivo na pasta extraida.
  echo.
  pause
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0arquivos\instalador.ps1" -Acao instalar
echo.
pause

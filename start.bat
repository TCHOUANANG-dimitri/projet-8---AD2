@echo off
chcp 65001 > nul
title Commerce Extérieur Cameroun — Projet 8 AD2

echo ============================================
echo  Commerce Exterieur Cameroun — Projet AD2
echo  Backend FastAPI + Machine Learning
echo ============================================
echo.

cd /d "%~dp0app"

echo Demarrage du serveur...
echo Ouvrir dans le navigateur : http://localhost:8000
echo Appuyer sur Ctrl+C pour arreter.
echo.

python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause

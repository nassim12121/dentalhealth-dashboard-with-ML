@echo off
REM 🦷 SCRIPT LANCEMENT DASHBOARD DENTAIRE
REM Double-clic pour lancer automatiquement!

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  🦷 DASHBOARD DENTAIRE + MODELE ML                     ║
echo ║  Lancement automatique...                              ║
echo ╚════════════════════════════════════════════════════════╝
echo.

cd c:\hackathon

echo [1/3] Verification des fichiers du modele...
if not exist "models\xgboost_dental_classifier.pkl" (
    echo.
    echo ❌ ERREUR: Fichier manquant!
    echo.
    echo Assure-toi que tu as:
    echo   - Téléchargé les 3 fichiers depuis Kaggle
    echo   - Les as placés dans c:\hackathon\models\
    echo.
    echo Fichiers attendus:
    echo   - xgboost_dental_classifier.pkl
    echo   - scaler.pkl
    echo   - model_metadata.json
    echo.
    pause
    exit /b 1
)

if not exist "models\scaler.pkl" (
    echo ❌ Manquant: scaler.pkl
    pause
    exit /b 1
)

if not exist "models\model_metadata.json" (
    echo ❌ Manquant: model_metadata.json
    pause
    exit /b 1
)

echo ✅ Tous les fichiers du modele sont en place!
echo.

echo [2/3] Verification de Python et Streamlit...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERREUR: Python n'est pas installé!
    pause
    exit /b 1
)
echo ✅ Python est installé!
echo.

echo [3/3] Lancement du dashboard...
echo.
echo ⏳ Attends quelques secondes...
echo Le dashboard va s'ouvrir dans ton navigateur à:
echo   → http://localhost:8501
echo.

timeout /t 2

python RUN_DASHBOARD.py

pause

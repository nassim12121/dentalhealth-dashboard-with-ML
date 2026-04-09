@echo off
REM 🦷 LANCER LE DASHBOARD PROFESSIONNEL POUR DENTISTES

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  🦷 CABINET DENTAIRE - SYSTÈME D'ANALYSE DE RISQUE     ║
echo ║  Dashboard Professionnel pour Dentistes                ║
echo ╚════════════════════════════════════════════════════════╝
echo.

cd c:\hackathon

echo Verification des fichiers du modele...
if not exist "models\xgboost_dental_classifier.pkl" (
    echo.
    echo ❌ ERREUR: Fichiers du modele manquants!
    echo.
    echo Place les 3 fichiers dans c:\hackathon\models\:
    echo   - xgboost_dental_classifier.pkl
    echo   - scaler.pkl
    echo   - model_metadata.json
    echo.
    pause
    exit /b 1
)

echo ✅ Fichiers verifies!
echo.

echo Lancement du dashboard professionnel...
echo ⏳ Attends quelques secondes...
echo.

timeout /t 2

python -c "import subprocess; subprocess.run(['streamlit', 'run', 'dashboard_professionnel.py'])"

pause

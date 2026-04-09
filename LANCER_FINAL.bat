@echo off
REM 🦷 DASHBOARD FINALE - CABINET DENTAIRE PREMIUM

cls
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  🦷 CABINET DENTAIRE PREMIUM                           ║
echo ║  Dashboard Patient & Dentiste - Version 2.0            ║
echo ╚════════════════════════════════════════════════════════╝
echo.

cd c:\hackathon

if not exist "models\xgboost_dental_classifier.pkl" (
    echo ❌ ERREUR: Fichiers du modele manquants!
    echo.
    echo Place les fichiers dans: c:\hackathon\models\
    pause
    exit /b 1
)

echo ✅ Verification OK
echo Lancement du dashboard...
echo.

timeout /t 2

streamlit run dashboard_final.py

pause

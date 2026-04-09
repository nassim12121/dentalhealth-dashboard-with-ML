@echo off
REM ============================================
REM  🦷 CABINET DENTAIRE PREMIUM v3.0 LAUNCHER
REM ============================================

echo.
echo ========================================
echo   🦷 Cabinet Dentaire Premium v3.0
echo ========================================
echo.

REM Vérifier les fichiers modèles
if not exist "models\xgboost_dental_classifier.pkl" (
    echo ❌ ERREUR: Fichier modèle manquant!
    echo.
    echo Assurez-vous que ces fichiers existent:
    echo   - models\xgboost_dental_classifier.pkl
    echo   - models\scaler.pkl
    echo   - models\model_metadata.json
    echo.
    pause
    exit /b 1
)

echo ✅ Fichiers modèles trouvés
echo ✅ Lancement du dashboard...
echo.

REM Lancer Streamlit
streamlit run dashboard_premium.py

pause

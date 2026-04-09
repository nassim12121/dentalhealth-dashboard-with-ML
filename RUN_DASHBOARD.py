"""
🦷 SCRIPT DE LANCEMENT AUTOMATIQUE DU DASHBOARD
Lance le dashboard avec le modèle depuis c:\hackathon\models\
"""

import os
import sys
import subprocess
from pathlib import Path

print("""
╔═══════════════════════════════════════════════════════════╗
║  🦷 LANCEMENT DASHBOARD DENTAIRE + ML MODEL               ║
║  Vérifie les fichiers et lance Streamlit                  ║
╚═══════════════════════════════════════════════════════════╝
""")

# ==================== ÉTAPE 1: VÉRIFIER LES FICHIERS ====================

print("\n📂 ÉTAPE 1: Vérification des fichiers du modèle...")
print("="*60)

hackathon_path = Path("c:/hackathon").resolve()
models_path = hackathon_path / "models"

required_files = {
    'xgboost_dental_classifier.pkl': 'Modèle XGBoost',
    'scaler.pkl': 'Scaleur (normalisation)',
    'model_metadata.json': 'Métadatas du modèle',
}

print(f"\n🔍 Recherche dans: {models_path}")

all_present = True
for filename, desc in required_files.items():
    filepath = models_path / filename
    if filepath.exists():
        size_kb = filepath.stat().st_size / 1024
        print(f"  ✅ {filename:40} ({size_kb:8.1f} KB) - {desc}")
    else:
        print(f"  ❌ {filename:40} MANQUANT!")
        all_present = False

if not all_present:
    print("\n⚠️  FICHIERS MANQUANTS!")
    print("\nVérifie que tu as bien:")
    print("  1. Téléchargé les 3 fichiers depuis Kaggle")
    print("  2. Placé dans c:\\hackathon\\models\\")
    print("\nFichiers attendus:")
    for f in required_files.keys():
        print(f"  - {f}")
    sys.exit(1)

print("\n✅ Tous les fichiers du modèle sont en place!")

# ==================== ÉTAPE 2: VÉRIFIER LES LIBRAIRIES ====================

print("\n📦 ÉTAPE 2: Vérification des librairies Python...")
print("="*60)

required_libs = ['streamlit', 'pandas', 'numpy', 'joblib', 'xgboost', 'plotly']
missing_libs = []

for lib in required_libs:
    try:
        __import__(lib)
        print(f"  ✅ {lib:20}")
    except ImportError:
        print(f"  ❌ {lib:20} MANQUANT!")
        missing_libs.append(lib)

if missing_libs:
    print(f"\n⚠️  LIBRAIRIES MANQUANTES: {', '.join(missing_libs)}")
    print("\nInstalle-les avec:")
    print(f"  pip install {' '.join(missing_libs)}")
    sys.exit(1)

print("\n✅ Toutes les librairies sont installées!")

# ==================== ÉTAPE 3: TESTER LE MODÈLE ====================

print("\n🤖 ÉTAPE 3: Test de chargement du modèle...")
print("="*60)

try:
    import joblib
    import json
    
    model = joblib.load(models_path / 'xgboost_dental_classifier.pkl')
    scaler = joblib.load(models_path / 'scaler.pkl')
    
    with open(models_path / 'model_metadata.json', 'r') as f:
        metadata = json.load(f)
    
    print(f"\n  ✅ Modèle XGBoost chargé")
    print(f"  ✅ Scaler chargé")
    print(f"  ✅ Métadatas chargées")
    
    print(f"\n  📊 Infos du modèle:")
    print(f"     • Features: {metadata['n_features']}")
    print(f"     • Classes: {metadata['n_classes']}")
    print(f"     • Accuracy: {metadata['accuracy_test']:.2%}")
    print(f"     • F1-Score: {metadata['f1_score_test']:.2%}")
    
except Exception as e:
    print(f"\n  ❌ Erreur de chargement: {e}")
    sys.exit(1)

# ==================== ÉTAPE 4: LANCER LE DASHBOARD ====================

print("\n" + "="*60)
print("✨ TOUS LES TESTS RÉUSSIS!")
print("="*60)

print("""
🚀 Lancement de Streamlit...

Le dashboard va s'ouvrir dans ton navigateur à:
  → http://localhost:8501

Pages disponibles:
  1️⃣  Dashboard - Info du modèle
  2️⃣  Prédiction - Rentre patient → Vois le risque
  3️⃣  Analyse - Vois les features importantes
  4️⃣  Batch - Upload CSV → Export prédictions

⏳ Attends quelques secondes pour le lancement...
""")

# Lancer Streamlit
os.chdir(hackathon_path)

try:
    subprocess.run(['streamlit', 'run', 'dashboard_with_ml_model.py'], check=False)
except Exception as e:
    print(f"\n❌ Erreur: {e}")
    print("\nEssaie manuellement:")
    print("  cd c:\\hackathon")
    print("  streamlit run dashboard_with_ml_model.py")

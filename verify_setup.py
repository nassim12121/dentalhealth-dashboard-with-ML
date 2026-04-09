"""
🦷 Script de vérification du setup local
Vérifie que tous les fichiers sont en place avant de lancer le dashboard
"""

import os
import sys
from pathlib import Path

print("""
╔═══════════════════════════════════════════════════════════╗
║  🔍 VÉRIFICATION DU SETUP LOCAL                           ║
║  Contrôle que le modèle est bien configuré                ║
╚═══════════════════════════════════════════════════════════╝
""")

# ==================== VÉRIFICATIONS ====================

hackathon_path = Path("c:/hackathon")
models_path = hackathon_path / "models"

print("\n📂 Vérification des dossiers...")
print("="*60)

# 1. Dossier hackathon
if hackathon_path.exists():
    print(f"✅ Dossier c:\\hackathon existe")
else:
    print(f"❌ Dossier c:\\hackathon NOT FOUND!")
    sys.exit(1)

# 2. Dossier models
if models_path.exists():
    print(f"✅ Dossier c:\\hackathon\\models existe")
else:
    print(f"❌ Dossier c:\\hackathon\\models NOT FOUND!")
    print(f"   → Crée-le: mkdir c:\\hackathon\\models")
    sys.exit(1)

# ==================== FICHIERS OBLIGATOIRES ====================

print("\n📄 Vérification des fichiers du modèle...")
print("="*60)

required_files = {
    'xgboost_dental_classifier.pkl': '🤖 Modèle XGBoost (OBLIGATOIRE)',
    'scaler.pkl': '📏 Scaleur (OBLIGATOIRE - très important!)',
    'model_metadata.json': '📋 Métadatas (OBLIGATOIRE)',
}

all_present = True
for filename, desc in required_files.items():
    filepath = models_path / filename
    if filepath.exists():
        size_kb = filepath.stat().st_size / 1024
        print(f"✅ {filename:40} ({size_kb:.1f} KB) - {desc}")
    else:
        print(f"❌ {filename:40} MANQUANT! - {desc}")
        all_present = False

if not all_present:
    print("\n⚠️  FICHIERS MANQUANTS!")
    print("   → Télécharge depuis Kaggle:")
    print("      1. Va sur ton Notebook Kaggle")
    print("      2. Clique sur le dossier 📁 à gauche")
    print("      3. Télécharge les fichiers manquants")
    print("      4. Place-les dans c:\\hackathon\\models\\")
    sys.exit(1)

# ==================== FICHIERS OPTIONNELS ====================

print("\n📄 Fichiers optionnels...")
print("="*60)

optional_files = {
    'feature_importance.csv': '💎 Importance des features',
    'xgboost_dental_classifier.json': '📝 Format XGBoost natif',
}

for filename, desc in optional_files.items():
    filepath = models_path / filename
    if filepath.exists():
        print(f"✅ {filename:40} - {desc}")
    else:
        print(f"⚠️  {filename:40} (optionnel)")

# ==================== VÉRIFIER LES IMPORTS ====================

print("\n📦 Vérification des librairies Python...")
print("="*60)

libraries = {
    'streamlit': '🌐 Interface web',
    'pandas': '📊 Manipulation données',
    'numpy': '🔢 Calculs numériques',
    'joblib': '💾 Chargement du modèle',
    'xgboost': '🤖 Model XGBoost',
    'sklearn': '🔬 Machine Learning',
    'plotly': '📈 Graphiques interactifs',
}

missing_libs = []
for lib, desc in libraries.items():
    try:
        __import__(lib)
        print(f"✅ {lib:20} - {desc}")
    except ImportError:
        print(f"❌ {lib:20} MANQUANT - {desc}")
        missing_libs.append(lib)

if missing_libs:
    print(f"\n⚠️  LIBRAIRIES MANQUANTES!")
    print("   → Installe-les:")
    print(f"      pip install {' '.join(missing_libs)}")
    sys.exit(1)

# ==================== TESTER LE CHARGEMENT DU MODÈLE ====================

print("\n🤖 Test de chargement du modèle...")
print("="*60)

try:
    import joblib
    import json
    
    # Charger le modèle
    model = joblib.load(models_path / 'xgboost_dental_classifier.pkl')
    print(f"✅ Modèle XGBoost chargé avec succès")
    
    # Charger le scaler
    scaler = joblib.load(models_path / 'scaler.pkl')
    print(f"✅ Scaleur chargé avec succès")
    
    # Charger les metadata
    with open(models_path / 'model_metadata.json', 'r') as f:
        metadata = json.load(f)
    print(f"✅ Métadatas chargées avec succès")
    
    # Afficher les infos
    print(f"\n📊 Infos du modèle:")
    print(f"   • Type: {metadata['model_type']}")
    print(f"   • Features: {metadata['n_features']}")
    print(f"   • Classes: {metadata['n_classes']}")
    print(f"   • Accuracy test: {metadata['accuracy_test']:.4f}")
    print(f"   • F1-Score test: {metadata['f1_score_test']:.4f}")
    
except Exception as e:
    print(f"❌ Erreur lors du chargement: {e}")
    sys.exit(1)

# ==================== RÉSUMÉ ====================

print("\n" + "="*60)
print("✨ SETUP COMPLET ET VALIDÉ!")
print("="*60)

print("""
✅ Tous les fichiers sont en place
✅ Toutes les librairies sono installées  
✅ Le modèle se charge correctement

📚 PROCHAINE ÉTAPE:

   Ouvre PowerShell et execute:
   
   cd c:\\hackathon
   streamlit run dashboard_with_ml_model.py
   
   Puis ouvre: http://localhost:8501

""")

print("🎉 Le dashboard sera actif en quelques secondes!")

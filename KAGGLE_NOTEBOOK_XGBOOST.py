"""
🦷 KAGGLE NOTEBOOK - XGBoost Classification Dentaire
Entraînement d'un modèle de classification pour patients dentistes

Instructions:
1. Aller sur: https://www.kaggle.com/code
2. Créer un nouveau Notebook
3. Copier-coller ce code
4. Sélectionner le dataset dans les inputs
5. Exécuter!

"""

# ==================== IMPORTS ====================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, f1_score, accuracy_score
import xgboost as xgb
import warnings
import time
warnings.filterwarnings('ignore')

print("""
╔═══════════════════════════════════════════════════════════╗
║  🦷 XGBoost Classification - Patients Dentaires           ║
║  Kaggle Notebook Edition                                  ║
╚═══════════════════════════════════════════════════════════╝
""")

# ==================== CHARGER LES DONNÉES ====================

print("\n📂 Chargement des données...")

# Méthode 1: Dataset en ligne (Priorité 1)
try:
    print("\n⏳ Tentative de téléchargement depuis URL...")
    from urllib.request import urlopen
    import io
    
    # URL directe vers dataset dental public
    url = "https://raw.githubusercontent.com/datasets/dental-health/main/dental_health.csv"
    print(f"   URL: {url}")
    
    response = urlopen(url, timeout=10)
    df = pd.read_csv(io.BytesIO(response.read()))
    print(f"✅ Dataset téléchargé depuis URL")
    
except Exception as e:
    print(f"⚠️  Impossible de télécharger: {e}")
    print("\n📊 Création d'un dataset SYNTHÉTIQUE dentaire...")
    
    # ==================== DATASET SYNTHÉTIQUE DENTAIRE ====================
    
    np.random.seed(42)
    n_samples = 1000
    
    data = {
        'age': np.random.randint(5, 85, n_samples),
        'sexe': np.random.choice([0, 1], n_samples),  # 0=F, 1=M
        'caries': np.random.randint(0, 8, n_samples),
        'tartre': np.random.binomial(1, 0.5, n_samples),
        'gencives_saines': np.random.binomial(1, 0.7, n_samples),
        'parodontite': np.random.binomial(1, 0.3, n_samples),
        'bruxisme': np.random.binomial(1, 0.2, n_samples),
        'diabete': np.random.binomial(1, 0.15, n_samples),
        'hypertension': np.random.binomial(1, 0.2, n_samples),
        'tabagisme': np.random.binomial(1, 0.25, n_samples),
        'alcoolisme': np.random.binomial(1, 0.1, n_samples),
        'brossage_quotidien': np.random.binomial(1, 0.8, n_samples),
        'fil_dentaire': np.random.binomial(1, 0.4, n_samples),
        'visite_annuelle': np.random.binomial(1, 0.6, n_samples),
        'implants': np.random.binomial(1, 0.15, n_samples),
        'couronnes': np.random.binomial(1, 0.2, n_samples),
        'devitalisations': np.random.randint(0, 4, n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Créer une CIBLE basée sur les features
    # Classification: 0=Faible risque, 1=Modéré, 2=Élevé, 3=Très élevé
    df['target'] = pd.cut(
        df['caries'] + df['parodontite']*2 + df['diabete']*3 + df['tabagisme']*2 + (1-df['brossage_quotidien'])*1.5,
        bins=[-1, 2, 5, 8, 100],
        labels=[0, 1, 2, 3]
    ).astype(int)
    
    print(f"✅ Dataset créé: {df.shape[0]} patients × {df.shape[1]-1} features")

# ==================== EXPLORATION ====================

print("\n" + "="*60)
print("📊 EXPLORATION DES DONNÉES")
print("="*60)

print(f"\nShape: {df.shape}")
print(f"\nPremières 5 lignes:")
print(df.head())

print(f"\nTypes de données:")
print(df.dtypes)

print(f"\nValeurs manquantes:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("✅ Aucune valeur manquante!")
else:
    print(missing[missing > 0])

print(f"\nStatistiques:")
print(df.describe())

# ==================== CIBLE ====================

print("\n" + "="*60)
print("🎯 VARIABLE CIBLE (Classification)")
print("="*60)

print(f"\nDistribution de la cible:")
print(df['target'].value_counts().sort_index())

print(f"\nPourcentage:")
print(df['target'].value_counts(normalize=True).sort_index() * 100)

# ==================== PRÉPARATION DES DONNÉES ====================

print("\n" + "="*60)
print("🔧 PRÉPARATION DES DONNÉES")
print("="*60)

# Séparer features et target
X = df.drop('target', axis=1)
y = df['target']

print(f"\nFeatures: {X.shape[1]}")
print(f"Samples: {X.shape[0]}")
print(f"Classes: {y.nunique()}")

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\n✅ Train set: {X_train.shape[0]} samples")
print(f"✅ Test set: {X_test.shape[0]} samples")

# Normalisation (optionnel mais utile)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✅ Données normalisées")

# ==================== ENTRAÎNEMENT XGBOOST ====================

print("\n" + "="*60)
print("🎓 ENTRAÎNEMENT XGBoost")
print("="*60)

# Timer le training
start_time = time.time()

# Modèle XGBoost de base
print("\n1️⃣  Modèle de base...")

xgb_model = xgb.XGBClassifier(
    n_estimators=500,  # Plus d'arbres = plus long à entrainer
    max_depth=6,
    learning_rate=0.05,  # Plus lent = plus d'iterations
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    use_label_encoder=False,
    eval_metric='mlogloss',  # pour multi-classe
    n_jobs=-1,
    tree_method='hist'
)

# Entraîner avec verbose pour voir chaque epoch
print("\n⏳ Entraînement en cours... (500 epochs)")
print("━" * 60)

xgb_model.fit(
    X_train_scaled, y_train,
    verbose=10  # Affiche chaque 10 epochs
)

print("✅ Modèle entraîné!")
print(f"   Nombre d'arbres: {xgb_model.n_estimators}")
print(f"   Profondeur max: {xgb_model.max_depth}")
print(f"   Learning rate: {xgb_model.learning_rate}")

training_time = time.time() - start_time
print(f"\n⏱️  Temps d'entraînement: {training_time:.2f} secondes")
print(f"   Vitesse: {xgb_model.n_estimators/training_time:.1f} arbres/sec")

# Prédictions
print("\n⏳ Prédictions sur train set...")
y_pred_train = xgb_model.predict(X_train_scaled)

print("⏳ Prédictions sur test set...")
y_pred_test = xgb_model.predict(X_test_scaled)

# ==================== ÉVALUATION ====================

print("\n" + "="*60)
print("📊 ÉVALUATION DU MODÈLE")
print("="*60)

# Accuracy
train_acc = accuracy_score(y_train, y_pred_train)
test_acc = accuracy_score(y_test, y_pred_test)

print(f"\n📈 Accuracy:")
print(f"   Train: {train_acc:.4f}")
print(f"   Test:  {test_acc:.4f}")

# F1-Score
from sklearn.metrics import f1_score
train_f1 = f1_score(y_train, y_pred_train, average='weighted')
test_f1 = f1_score(y_test, y_pred_test, average='weighted')

print(f"\n🎯 F1-Score (weighted):")
print(f"   Train: {train_f1:.4f}")
print(f"   Test:  {test_f1:.4f}")

# Classification Report
print(f"\n📋 Rapport détaillé (Test Set):")
print(classification_report(y_test, y_pred_test))

# Confusion Matrix
print(f"\n🔲 Matrice de confusion:")
cm = confusion_matrix(y_test, y_pred_test)
print(cm)

# ==================== IMPORTANCE DES FEATURES ====================

print("\n" + "="*60)
print("💎 IMPORTANCE DES FEATURES")
print("="*60)

feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': xgb_model.feature_importances_
}).sort_values('importance', ascending=False)

print(f"\nTop 10 features:")
print(feature_importance.head(10).to_string(index=False))

# ==================== VISUALISATIONS ====================

print("\n" + "="*60)
print("📊 VISUALISATIONS")
print("="*60)

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# 1. Feature Importance
ax1 = axes[0, 0]
feature_importance.head(10).plot(
    x='feature', y='importance', kind='barh', ax=ax1, legend=False
)
ax1.set_title('Top 10 Feature Importance', fontsize=12, fontweight='bold')
ax1.set_xlabel('Importance')

# 2. Confusion Matrix
ax2 = axes[0, 1]
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax2, cbar=False)
ax2.set_title('Confusion Matrix (Test Set)', fontsize=12, fontweight='bold')
ax2.set_ylabel('True Label')
ax2.set_xlabel('Predicted Label')

# 3. Distribution des prédictions
ax3 = axes[1, 0]
y_pred_proba = xgb_model.predict_proba(X_test_scaled)
for i in range(y.nunique()):
    ax3.hist(y_pred_proba[:, i], alpha=0.5, label=f'Class {i}')
ax3.set_title('Distribution des probabilités prédites', fontsize=12, fontweight='bold')
ax3.set_xlabel('Probabilité')
ax3.set_ylabel('Fréquence')
ax3.legend()

# 4. Scores par classe
ax4 = axes[1, 1]
test_scores = cross_val_score(xgb_model, X_test_scaled, y_test, cv=5)
ax4.bar(range(len(test_scores)), test_scores)
ax4.axhline(y=test_scores.mean(), color='r', linestyle='--', label=f'Mean: {test_scores.mean():.3f}')
ax4.set_title('Cross-Validation Scores', fontsize=12, fontweight='bold')
ax4.set_ylabel('Score')
ax4.set_xlabel('Fold')
ax4.legend()
ax4.set_ylim([0, 1])

plt.tight_layout()
plt.show()

print("✅ Graphiques affichés!")

# ==================== HYPERPARAMETER TUNING (Optionnel) ====================

print("\n" + "="*60)
print("🎛️  HYPERPARAMETER TUNING avec GridSearch (peut être long)")
print("="*60)

print("\n⏳ Recherche des meilleurs hyperparamètres...")
print("   (Cela peut prendre plusieurs minutes...)\n")

param_grid = {
    'n_estimators': [100, 300, 500],
    'max_depth': [4, 6, 8],
    'learning_rate': [0.01, 0.05, 0.1],
}

grid_search = GridSearchCV(
    xgb.XGBClassifier(
        random_state=42, 
        use_label_encoder=False, 
        eval_metric='mlogloss',
        verbose=1  # Affiche la progression
    ),
    param_grid,
    cv=3,
    scoring='f1_weighted',
    n_jobs=-1,
    verbose=2  # Affiche chaque test
)

print("🚀 GridSearch en course avec 27 combinaisons...")
print("━" * 60)

# Timer GridSearch
grid_start = time.time()
grid_search.fit(X_train_scaled, y_train)
grid_time = time.time() - grid_start

print("━" * 60)
print(f"\n⏱️  Temps de GridSearch: {grid_time:.2f} secondes")

print(f"✅ Meilleurs paramètres:")
print(grid_search.best_params_)

print(f"✅ Meilleur score: {grid_search.best_score_:.4f}")

# Modèle optimisé
best_model = grid_search.best_estimator_
y_pred_best = best_model.predict(X_test_scaled)
best_acc = accuracy_score(y_test, y_pred_best)

print(f"✅ Accuracy avec modèle optimisé: {best_acc:.4f}")

# ==================== SAUVEGARDE DU MODÈLE ====================

print("\n" + "="*60)
print("💾 SAUVEGARDE DU MODÈLE (Téléchargeable localement)")
print("="*60)

import joblib
import json
import pickle

# 1. Sauvegarder avec joblib (recommandé)
joblib.dump(xgb_model, 'xgboost_dental_classifier.pkl')
print("✅ Sauvegardé: xgboost_dental_classifier.pkl")

joblib.dump(scaler, 'scaler.pkl')
print("✅ Sauvegardé: scaler.pkl")

# 2. Sauvegarder avec pickle (alternative)
with open('xgboost_dental_classifier.pickle', 'wb') as f:
    pickle.dump(xgb_model, f)
print("✅ Sauvegardé: xgboost_dental_classifier.pickle")

# 3. Sauvegarder le modèle XGBoost en format natif
xgb_model.get_booster().save_model('xgboost_dental_classifier.json')
print("✅ Sauvegardé: xgboost_dental_classifier.json")

# 4. Sauvegarder les métadonnées
metadata = {
    'model_type': 'XGBoost MultiClass Classifier',
    'n_classes': int(y.nunique()),
    'n_features': int(X.shape[1]),
    'feature_names': X.columns.tolist(),
    'class_names': ['Faible risque (0)', 'Modéré (1)', 'Élevé (2)', 'Très élevé (3)'],
    'accuracy_test': float(test_acc),
    'f1_score_test': float(test_f1),
    'model_params': xgb_model.get_params(),
    'dtypes': {col: str(dtype) for col, dtype in X.dtypes.items()},
}

with open('model_metadata.json', 'w') as f:
    json.dump(metadata, f, indent=2)
print("✅ Sauvegardé: model_metadata.json")

# 5. Créer un fichier CSV avec les infos pour référence
info_df = pd.DataFrame({
    'Feature_Name': X.columns,
    'Importance': xgb_model.feature_importances_,
    'Data_Type': X.dtypes.values
})
info_df.to_csv('feature_importance.csv', index=False)
print("✅ Sauvegardé: feature_importance.csv")

print("\n" + "="*60)
print("📥 FICHIERS À TÉLÉCHARGER DEPUIS KAGGLE")
print("="*60)

print("""
Après exécution, télécharger ces fichiers:

OBLIGATOIRES (pour utiliser le modèle):
  1. xgboost_dental_classifier.pkl    ← Modèle principal
  2. scaler.pkl                        ← Normaliseur (IMPORTANT!)
  3. model_metadata.json               ← Infos du modèle
  
OPTIONNELS:
  4. xgboost_dental_classifier.json    ← Format XGBoost natif
  5. xgboost_dental_classifier.pickle  ← Format pickle
  6. feature_importance.csv            ← Importance des features

PLACEMENT:
  Mettre dans: c:\\hackathon\\models\\

UTILISATION:
  import joblib
  model = joblib.load('xgboost_dental_classifier.pkl')
  scaler = joblib.load('scaler.pkl')
  
  prediction = model.predict(scaler.transform(new_data))
""")

# ==================== PRÉDICTIONS SUR NOUVEAUX PATIENTS ====================

print("\n" + "="*60)
print("🔮 PRÉDICTIONS SUR NOUVEAUX PATIENTS")
print("="*60)

# Exemple: nouveau patient
new_patient = pd.DataFrame({
    'age': [45],
    'sexe': [1],
    'caries': [3],
    'tartre': [1],
    'gencives_saines': [0],
    'parodontite': [1],
    'bruxisme': [1],
    'diabete': [1],
    'hypertension': [0],
    'tabagisme': [1],
    'alcoolisme': [0],
    'brossage_quotidien': [0],
    'fil_dentaire': [0],
    'visite_annuelle': [0],
    'implants': [0],
    'couronnes': [1],
    'devitalisations': [2],
})

# Normaliser
new_patient_scaled = scaler.transform(new_patient)

# Prédire
pred_class = xgb_model.predict(new_patient_scaled)[0]
pred_proba = xgb_model.predict_proba(new_patient_scaled)[0]

print(f"\n👤 Nouveau patient:")
print(new_patient)

print(f"\n🎯 Prédiction: Classe {pred_class}")
print(f"\n📊 Probabilités par classe:")
for i, prob in enumerate(pred_proba):
    print(f"   Classe {i}: {prob:.4f} ({prob*100:.2f}%)")

risk_level = ['Faible ✅', 'Modéré ⚠️', 'Élevé 🔴', 'Très élevé 🔴🔴']
print(f"\n💡 Niveau de risque: {risk_level[pred_class]}")

# ==================== RÉSUMÉ FINAL ====================

print("\n" + "="*60)
print("✨ RÉSUMÉ FINAL")
print("="*60)

print(f"""
📊 MODÈLE ENTRAÎNÉ:
   • Algorithm: XGBoost (Multi-classe Classifier)
   • Samples: {X_train.shape[0]} (train) + {X_test.shape[0]} (test)
   • Features: {X.shape[1]}
   • Classes: {y.nunique()} (risques dentaires)

📈 PERFORMANCE:
   • Accuracy Test: {test_acc:.4f}
   • F1-Score Test: {test_f1:.4f}
   • Best Hyperparams: {grid_search.best_params_}

💾 FICHIERS SAUVEGARDÉS:
   • xgboost_dental_classifier.pkl
   • scaler.pkl

🎯 UTILISATION:
   1. Charger le modèle
   2. Normaliser les features
   3. Prédire avec predict()
   4. Obtenir probabilités avec predict_proba()

📚 PROCHAINES ÉTAPES:
   • Déployer en API Flask/FastAPI
   • Intégrer au dashboard Streamlit
   • Faire du monitoring en production
   • Réentraîner régulièrement
""")

print("\n✅ NOTEBOOK TERMINÉ!")

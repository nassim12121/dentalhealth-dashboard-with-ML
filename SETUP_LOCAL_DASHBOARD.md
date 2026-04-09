# 🦷 GUIDE D'INSTALLATION - Dashboard Local avec Modèle Kaggle

## ✅ ÉTAPE 1: Télécharger les fichiers du modèle depuis Kaggle

### Sur ton Notebook Kaggle:
1. ✅ Le notebook a déjà généré les fichiers
2. Clique sur le dossier 📁 à gauche
3. Tu dois voir ces fichiers:
   - `xgboost_dental_classifier.pkl` ⭐ OBLIGATOIRE
   - `scaler.pkl` ⭐ OBLIGATOIRE (très important!)
   - `model_metadata.json` ⭐ OBLIGATOIRE
   - `feature_importance.csv` (optionnel)

### Comment télécharger:
1. Hover sur chaque fichier
2. Clique sur les 3 points ▮▮▮
3. Sélectionne "Download"

---

## ✅ ÉTAPE 2: Créer le dossier local `models`

### Sur ton PC (Windows PowerShell):

```powershell
cd c:\hackathon
mkdir models
```

Vérifie que le dossier est créé:
```powershell
ls -d models
```

---

## ✅ ÉTAPE 3: Placer les 3 fichiers téléchargés

### Déplace les fichiers téléchargés:

```
Dossier: c:\hackathon\models\
  ├── xgboost_dental_classifier.pkl
  ├── scaler.pkl
  └── model_metadata.json
```

### Comment vérifier sur Windows:

```powershell
cd c:\hackathon\models
ls  # Vérifie que tu vois les 3 fichiers
```

---

## ✅ ÉTAPE 4: Lancer le Dashboard

### Option A: Avec Streamlit (RECOMMANDÉ)

1. **Ouvre PowerShell** dans `c:\hackathon`

2. **Lance le dashboard**:
```powershell
streamlit run dashboard_with_ml_model.py
```

3. **Ouvre le navigateur** automatiquement:
```
http://localhost:8501
```

### Option B: Avec Python directement (test)

```powershell
python dashboard_with_ml_model.py
```

---

## 🎯 Qu'est-ce que tu vas voir dans le Dashboard?

### 📊 Page 1: Dashboard
- ✅ Info du modèle (XGBoost, 17 features, 4 classes)
- 📊 Top 10 features importantes
- 📈 Accuracy et F1-Score du modèle

### 🔮 Page 2: Prédiction Patient
- 📝 Entre les 17 informations du patient (age, caries, etc.)
- 🎯 Clique sur "PRÉDIRE"
- 📊 Voir:
  - Classe prédite
  - Niveau de risque (Faible ✅ / Modéré ⚠️ / Élevé 🔴 / Très élevé 🔴🔴)
  - Confiance en %
  - Graphique des probabilités
  - Recommandations médicales

### 📈 Page 3: Analyse Features
- 💎 Voir l'importance de chaque feature
- 🎯 Comprendre ce qui affecte les prédictions

### 📋 Page 4: Prédictions en Batch
- 📥 Upload un CSV avec plusieurs patients
- 🚀 Prédiction de tous les patients à la fois
- 📥 Télécharge les résultats en CSV

---

## ⚠️ PROBLÈMES COURANTS

### ❌ Error: "No module named 'streamlit'"
```powershell
pip install streamlit plotly
```

### ❌ Error: "No module named 'xgboost'"
```powershell
pip install xgboost scikit-learn joblib
```

### ❌ Error: "model_metadata.json not found"
- ✅ Vérifie que `model_metadata.json` est dans `c:\hackathon\models\`
- ✅ Assure-toi que le nom est exact (pas d'espace, bonne casse)

### ❌ Error: "Modèle ne charge pas"
- ✅ Tous les 3 fichiers doivent être là:
  - `xgboost_dental_classifier.pkl`
  - `scaler.pkl`
  - `model_metadata.json`

---

## 🚀 Résumé du Workflow

```
Kaggle Notebook (Cloud)
    ↓
Train 500 epochs XGBoost ⏱️ 2-5 minutes
    ↓
Accuracy: 97.50% ✅
    ↓
Télécharge 3 fichiers
    ↓
Local PC
    ├── Crée c:\hackathon\models\
    ├── Place 3 fichiers
    └── Runs: streamlit run dashboard_with_ml_model.py
        ↓
    Dashboard actif à http://localhost:8501
        ├── Page 1: Info modèle
        ├── Page 2: Prédire patient
        ├── Page 3: Analyse features
        └── Page 4: Batch predictions
```

---

## 📞 Besoin d'aide?

- ✅ Vérifie que le dossier `models` existe
- ✅ Lisse-toi que les 3 fichiers sont présents
- ✅ Reinstalle streamlit si problème
- ✅ Ouvre http://localhost:8501 dans le navigateur

---

**Bon modèle! Profite de tes prédictions! 🎉**

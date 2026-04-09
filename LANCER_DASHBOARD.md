# 🦷 LANCER LE DASHBOARD - GUIDE SIMPLE

## ✅ Les modèles sont en place!

Tu dis que les fichiers sont dans `c:\hackathon\models\` ✅

Vérifie que tu as:
```
c:\hackathon\models\
  ├── xgboost_dental_classifier.pkl
  ├── scaler.pkl
  └── model_metadata.json
```

---

## 🚀 LANCER LE DASHBOARD (1 SEULE COMMANDE!)

### Option 1: Avec le script automatique (RECOMMANDÉ)

**Ouvre PowerShell et execute:**

```powershell
cd c:\hackathon
python RUN_DASHBOARD.py
```

Ça va:
1. ✅ Vérifier que les fichiers du modèle sont là
2. ✅ Vérifier que les librairies sont installées
3. ✅ Charger et tester le modèle
4. ✅ Lancer Streamlit automatiquement
5. 🌐 Ouvrir le navigateur à http://localhost:8501

---

### Option 2: Manuellement (si Option 1 ne marche pas)

```powershell
cd c:\hackathon
streamlit run dashboard_with_ml_model.py
```

---

## 💡 Le Dashboard = Pas besoin de data!

Le dashboard ne demande **PAS de fichier CSV**. Tu peux:

### 1️⃣ **Saisir manuellement un patient**
- Page "Prédiction Patient"
- Rentre: age, caries, diabète, etc.
- Clique "PRÉDIRE"
- Vois le risque dentaire

### 2️⃣ **Tester avec des données synthétiques**
- Si tu veux charger un CSV
- Utilise le fichier: `c:\hackathon\data\patients.csv`
- Page "Batch Prédictions"
- Upload le CSV
- Exporte les résultats

### 3️⃣ **Test rapide**
- Juste regarde la Page 1 (Dashboard)
- Tu vois déjà les résultats du modèle

---

## 📊 CE QUE TU VERRAS

### Page 1: 📊 Dashboard
```
📈 Accuracy du modèle: 97.50% ✅
📈 F1-Score: 97.50% ✅
💎 Top 10 features importantes
📋 Tous les 17 features listés
```

### Page 2: 🔮 Prédiction Patient
```
📝 Entre les 17 infos du patient:
   - Age (slider)
   - Sexe (dropdown)
   - Nombre de caries (slider)
   - Caries dentaires (oui/non)
   - Tartre (oui/non)
   - Gencives (oui/non)
   - Parodontite (oui/non)
   - ... et 10 autres

🎯 Clique "PRÉDIRE"

📊 Voir:
   - Classe prédite: 0-3
   - Risque: Faible ✅ / Modéré ⚠️ / Élevé 🔴 / Très élevé 🔴🔴
   - Confiance: 97.5%
   - Probabilités pour chaque classe
   - Recommandation médicale
```

### Page 3: 📈 Analyse Features
```
💎 Graphique: Quelle feature est la plus importante?
📊 Tableau: Liste toutes les 17 features
🎯 Comprendre ce qui affecte les prédictions
```

### Page 4: 📋 Batch Prédictions
```
📥 Upload un CSV avec plusieurs patients
🚀 Prédiction de tous les patients à la fois
📊 Voir les résultats
📥 Télécharge un CSV avec les prédictions
```

---

## ⚠️ SI ÇA NE MARCHE PAS

### Error: "No module named 'streamlit'"
```powershell
pip install streamlit
```

### Error: "xgboost_dental_classifier.pkl not found"
```
Vérifie le dossier c:\hackathon\models\
Assure-toi que le fichier est bien là
```

### Error: "model_metadata.json not found"
```
Même chose - vérifie que c:\hackathon\models\ a les 3 fichiers:
- xgboost_dental_classifier.pkl
- scaler.pkl
- model_metadata.json
```

### Le navigateur ne s'ouvre pas automatiquement
```
Va manuellement à: http://localhost:8501
```

---

## 🎯 RÉSUMÉ

1. **Ouvre PowerShell**
2. **Execute:** `cd c:\hackathon && python RUN_DASHBOARD.py`
3. **Attends** 5-10 secondes
4. **Dashboard s'ouvre** automatiquement
5. **Joue avec le modèle!** ✅

---

## 📞 Questions?

- ❓ **"Où je rentre mes données de patients?"**  
  → Page 2 (Prédiction) ou Page 4 (Batch) du dashboard

- ❓ **"Comment je vois les résultats?"**
  → Automátiquement dans le dashboard

- ❓ **"Je peux télécharger les prédictions?"**
  → Oui! Page 4, bouton "📥 Télécharger résultats (CSV)"

- ❓ **"Quel format pour le CSV?"**
  → Même format que `data/patients.csv` (17 colonnes)

---

**C'est tout! Enjoy le dashboard! 🎉**

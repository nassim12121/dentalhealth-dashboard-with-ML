# 🚀 DÉMARRAGE RAPIDE - 2 MINUTES

## 1️⃣ LANCER
Double-clic → `LANCER_FINAL.bat`

## 2️⃣ ACCÈS
Frontend: http://localhost:8501

## 3️⃣ UTILISER

### 📋 Créer Patient
- Nom, Âge, Sexe
- Cocher habitudes (brossage, floss, visite)
- Cocher conditions (diabète, hypertension, etc)
- Saisir examen (caries 0-8, détartrage, etc)
- 🔵 **ANALYSER CE PATIENT**

### 📊 Voir Résultats
- Niveau de risque (✅/⚠️/🔴/⛔)
- Graphique probabilités
- Score hygiène (0-100%)
- Facteurs de risque (0-5)
- Recommandations personnalisées

### 📁 Voir Dossiers
Page: "Dossiers Patients"
- Table de tous les patients
- Statistiques par niveau de risque

---

## 📊 NIVEAUX DE RISQUE

| Risque | Emoji | Signification | Action |
|--------|-------|---------------|--------|
| **Faible** | ✅ | Excellente santé | Visite annuelle |
| **Modéré** | ⚠️ | À surveiller | Consultation 6 mois |
| **Élevé** | 🔴 | Attention requise | Traitement urgent |
| **Critique** | ⛔ | URGENT | Intervention immédiate |

---

## 💾 FICHIERS CLÉS

```
c:\hackathon\
├── LANCER_FINAL.bat              ← RUN THIS
├── dashboard_final.py             ← Main app
├── models/
│   ├── xgboost_dental_classifier.pkl
│   ├── scaler.pkl
│   └── model_metadata.json
└── data/
    └── patients.csv
```

---

## ✅ CHECKLIST PRÉ-LANCEMENT

- ✅ Python 3.12 installé
- ✅ Fichiers modèles dans `models/`
- ✅ Streamlit installé
- ✅ Port 8501 libre

---

## 💡 ASTUCE

Remplissez le formulaire avec vos propres données ou:
- Patient type faible risque: Toutes cases ✅
- Patient type risque élevé: Pas de bonnes habitudes + plusieurs conditions

---

**C'est prêt! Lance l'app et teste! 🚀**

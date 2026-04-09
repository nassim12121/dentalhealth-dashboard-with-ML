# 🔧 DÉPANNAGE & FAQ

## ❌ Erreurs Courantes & Solutions

---

## 1. "Fichiers du modèle manquants"

**Erreur:** 
```
FileNotFoundError: models/xgboost_dental_classifier.pkl not found
```

**Cause:** Les fichiers modèles ne sont pas dans le dossier `models/`

**Solution:**
```powershell
# Vérifiez que ces 3 fichiers existent:
ls c:\hackathon\models\

# Vous devriez voir:
# - xgboost_dental_classifier.pkl
# - scaler.pkl
# - model_metadata.json
```

**Si manquant:**
- Téléchargez les fichiers provenant du dossier Kaggle
- Placez-les dans: `c:\hackathon\models\`
- Redémarrez l'app

---

## 2. "Streamlit n'ouvre pas"

**Erreur:**
```
streamlit: command not found
```

**Cause:** Streamlit n'est pas installé

**Solution:**
```powershell
pip install streamlit
```

**Puis relancez:**
```powershell
cd c:\hackathon
streamlit run dashboard_final.py
```

---

## 3. "Port 8501 déjà utilisé"

**Erreur:**
```
Address already in use: ('127.0.0.1', 8501)
```

**Cause:** L'app Streamlit est déjà ouverte

**Solution A:** Fermer l'instance précédente
```powershell
# Ctrl+C dans le terminal Streamlit
# Puis relancez
```

**Solution B:** Utiliser un autre port
```powershell
streamlit run dashboard_final.py --server.port 8502
```

---

## 4. "ModuleNotFoundError: pandas/numpy/etc"

**Erreur:**
```
ModuleNotFoundError: No module named 'pandas'
```

**Cause:** Dépendances manquantes

**Solution:**
```powershell
pip install pandas numpy scikit-learn xgboost plotly joblib
```

---

## 5. "L'application est très lente"

**Cause(s) possibles:**
- PC surchargé
- Connexion internet lente
- Trop de patients dans la base de données

**Solutions:**
1. Ferme les applications inutiles
2. Redémarrez PC
3. Vérifiez vitesse internet: `speedtest-cli`
4. Divise les données (supprime anciens patients)

---

## 6. "Les prédictions sont bizarres"

**Exemple:** Patient sans aucun risque reçoit "Risque Critique"

**Cause possible:** Données incohérentes

**Solution:**
- Vérifiez que vous remplissez TOUS les champs
- Vérifiez les valeurs:
  - Âge: 5-85 seulement
  - Caries: 0-8 maximum
  - Dévitalisations: 0-4 maximum
- Relancez l'analyse

---

## 7. "Erreur lors du chargement du modèle"

**Erreur:**
```
pickle.UnpicklingError: invalid load key
```

**Cause:** Fichier model corrompu

**Solution:**
- Téléchargez à nouveau le fichier .pkl
- Vérifiez l'intégrité (taille ~50-100 MB)
- Remplacez le fichier
- Redémarrez

---

## 8. "L'interface s'affiche mal"

**Problème:** Texte coupé, boutons mal alignés, etc.

**Cause(s):**
- Navigateur incompatible
- Cache du navigateur
- Zoom mal réglé

**Solutions:**
1. Essayez un autre navigateur (Chrome, Firefox, Edge)
2. Vider le cache: `Ctrl+Shift+Delete`
3. Réinitialiser zoom: `Ctrl+0`
4. Redémarrer l'app

---

## 9. "Les données ne sont pas sauvegardées"

**Problème:** Au refresh, les patients disparaissent

**Info:** C'est NORMAL par défaut!

Les données sont stockées en mémoire (session_state):
- ✅ Persistent pendant la session
- ❌ Perdu au refresh/redémarrage

**Pour sauvegarder permanemment:**
Voir section "Sauvegarder les données" ci-dessous

---

## 10. "Erreur de prédiction avec message d'erreur complexe"

**Solution pas-à-pas:**

1. Essayez **CAS 1** (patient très simple):
   ```
   Nom: Test
   Âge: 35
   Sexe: Homme
   Toutes cases cochées ✅
   Analysez
   ```

2. Si ça marche: Votre problème vient du patient
3. Si ça ne marche pas: Problème du système

---

## ✅ FAQ - Questions Fréquentes

---

### Q: Combien de patients max peut contenir l'app?
**A:** 
- En mémoire: 100-500 patients (selon RAM)
- Avec base de données: Illimité
- Actuellement: Pas de limite technique, juste RAM

### Q: Les données sont-elles confidentielles?
**A:** 
- Stockées en mémoire locale (pas envoyé en ligne)
- NON chiffrées
- Disparaissent au redémarrage
- **⚠️ Ne pas utiliser pour données réelles sans chiffrage**

### Q: Puis-je exporter les données?
**A:** 
Oui! (actuellement manuel):
- Copier-coller la table
- Sauvegarder en CSV
    
*Amélioration future: bouton "Exporter PDF"*

### Q: Puis-je modifier un diagnostic existant?
**A:** 
Non directement. Créez une nouvelle analyse avec les données modifiées.

### Q: Le modèle est-il régulièrement mis à jour?
**A:** 
Actuellement non. Le modèle date d'avril 2026 avec 97.5% accuracy.

For updates: réentraîner via Kaggle notebook.

### Q: Comment accéder de chez moi?
**A:** 
Actuellement: Local seulement (http://localhost:8501)

Pour accès web: Déployer sur Streamlit Cloud ou serveur web

### Q: Puis-je intégrer d'autres données?
**A:** 
Oui! Modifiez `dashboard_final.py`:
1. Ajouter nouveaux champs de saisie
2. Ajouter au vecteur de prédiction
3. Adapter le feature list (attention: doit rester 17)

### Q: Le ML donne toujours raison?
**A:** 
**NON!** C'est un outil d'assistance.
- Accuracy 97.5% = 1 erreur sur 40 env.
- Toujours vérifier cliniquement
- Décision finale = Dentiste

### Q: Peut-on entraîner sur d'autres données?
**A:** 
Oui! Code de réentraînement disponible:
```
KAGGLE_NOTEBOOK_XGBOOT.py
```
Modifiez et relancez sur Kaggle.

---

## 🔄 Procédures Courantes

---

### Redémarrer l'Application

```powershell
# Terminal: Ctrl+C (arrête l'app)
# Puis relancez:
cd c:\hackathon
streamlit run dashboard_final.py
```

### Vider la Mémoire (Supprimer Tous Patients)

```python
# Ouvrez Python:
python
import streamlit as st
del st.session_state['patients']
# Puis redémarrez l'app
```

### Vérifier que Tout Fonctionne

```powershell
# Test 1: Python
python --version  # ✅ Vérifier version

# Test 2: Modules
python -c "import pandas, streamlit, xgboost"  # ✅ Pas d'erreur?

# Test 3: Fichiers modèles
ls c:\hackathon\models\  # ✅ 3 fichiers présents?

# Test 4: Lancez l'app
cd c:\hackathon
streamlit run dashboard_final.py  # ✅ Ouvre à localhost:8501?
```

### Mettre à Jour Streamlit

```powershell
pip install --upgrade streamlit
```

### Nettoyer le Cache de Streamlit

```powershell
streamlit cache clear
cd c:\hackathon
streamlit run dashboard_final.py
```

---

## 💾 Sauvegarder les Données

**Option 1: Exporter manuellement (Rapide)**
- Copier la table HTML
- Coller dans Excel

**Option 2: Sauvegarder en CSV (Recommandé)**
```python
# Ajout au code dashboard_final.py:
import pandas as pd

if st.button("💾 Exporter en CSV"):
    csv = pd.DataFrame(patients_list).to_csv(index=False)
    st.download_button("patients.csv", csv)
```

**Option 3: Base de données SQLite (Professionnel)**
```python
import sqlite3

conn = sqlite3.connect('patients.db')
df.to_sql('patients', conn, if_exists='append')
```

---

## 🚀 Optimisations Possibles

Cas de 100+ patients / jour:

1. **Ajouter cache:**
   ```python
   @st.cache_resource
   def load_model():
       # Charger une fois seulement
   ```

2. **Compresser les données:**
   ```python
   df.to_parquet('patients.parquet')  # Plus léger
   ```

3. **Utiliser PostgreSQL:**
   ```python
   # Remplacer session_state par DB
   ```

---

## 📞 Quand Demander de l'Aide

Si vous avez essayé les solutions et:
- Erreur persiste
- Comportement inattendu
- Questions pas couverts ci-dessus

**Préparez:**
1. Message d'erreur exact (copy-paste)
2. Étapes pour reproduire
3. Fichiers logs (si disponible)
4. Version Python / OS

---

## 🎯 Résumé des Fichiers Essentiels

```
c:\hackathon\
├── 🟢 LANCER_FINAL.bat         ← Lancer d'ici
├── 📊 dashboard_final.py         ← L'application
├── 📚 GUIDE_COMPLET.md          ← Ces guides
├── ⚡ QUICK_START.md
├── ⛺ TEST_CASES.md
├── 🔧 TROUBLESHOOTING.md       ← Vous êtes ici
├── models/
│   ├── xgboost_dental_classifier.pkl  ← CRITIQUE
│   ├── scaler.pkl                      ← CRITIQUE
│   └── model_metadata.json
└── data/
    └── patients.csv
```

---

**Besoin d'aide? C'est là! 🆘**

Sinon → Amusez-vous avec l'app! 🦷✨

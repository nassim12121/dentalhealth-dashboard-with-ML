# 🦷 CABINET DENTAIRE - GUIDE D'UTILISATION

## Version Professionnelle - Pour Dentistes et Hygiénistes

---

## 🚀 DÉMARRAGE RAPIDE

### Lancer l'application (1 clic!)

**Double-clique** sur: `LANCER_PROFESSIONNEL.bat`

Ou en PowerShell:
```powershell
cd c:\hackathon
streamlit run dashboard_professionnel.py
```

→ L'application s'ouvre à: **http://localhost:8501**

---

## 📖 GUIDE D'UTILISATION

### 🏠 **Page d'Accueil**
- Vue d'ensemble du système
- Date et heure du jour
- Nombre de patients analysés
- Liens rapides pour naviguer

---

### 👤 **Nouveau Patient - ÉTAPES PRINCIPALES**

#### **ÉTAPE 1: Informations Personnelles**
```
Nom du patient:           [Entrer le nom]
Âge:                      [Slider 5-85]
Sexe:                     [Femme / Homme]
Téléphone (optionnel):    [Numéro]
Date de consultation:     [Sélectionner date]
```

#### **ÉTAPE 2: Antécédents Médicaux**
Cocher si applicable:
- [ ] Diabète
- [ ] Hypertension
- [ ] Tabagisme
- [ ] Consommation d'alcool
- [ ] Bruxisme (grincement)
- [ ] Implants dentaires
- [ ] Couronnes dentaires

#### **ÉTAPE 3: Examen Oral**
```
Nombre de caries:        [0-8]
Tartre présent:          [ ] Oui
Gencives saines:         [X] Oui
Parodontite:             [ ] Oui
Brossage quotidien:      [X] Oui
Utilise fil dentaire:    [ ] Oui
Dévitalisations:         [0-4]
```

#### **ÉTAPE 4: Analyser**
👇 **Clique le bouton BLEU "ANALYSER LE PATIENT"**

---

## 📊 **RÉSULTATS DE L'ANALYSE**

### Les 4 Niveaux de Risque

| Niveau | Emoji | Signification | Action |
|--------|-------|---------------|--------|
| **Faible** | ✅ | Bon état dentaire | Suivi annuel |
| **Modéré** | ⚠️ | Attention requise | Visite 2x/an |
| **Élevé** | 🔴 | Problèmes importants | Traitement recommandé |
| **Critique** | 🔴🔴 | Urgent | Intervention immédiate |

### Informations Affichées

1. **Niveau de Risque Global** - avec couleur et confiance (%)
2. **Probabilités** - Pour chaque niveau
3. **Recommandations Cliniques** - Plan d'action spécifique
4. **Graphique** - Visualisation des probabilités

---

## 💡 **RECOMMANDATIONS CLINIQUES AUTOMATIQUES**

Le système génère automatiquement des recommandations basées sur le risque:

### 🟢 Risque Faible
```
✅ Continuer les bonnes habitudes
📅 Visite annuelle
🪥 Brossage 2x/jour + fil dentaire
🍎 Alimentation équilibrée
```

### 🟡 Risque Modéré
```
⚠️ Consultation recommandée
📊 Améliorer l'hygiène
📅 Visite tous les 6 mois
🧹 Détartrage annuel
👀 Surveiller les zones à risque
```

### 🔴 Risque Élevé
```
🆘 CONSULTATION URGENTE
🧼 Nettoyage professionnel
📅 Visite tous les 3-4 mois
🦷 Traitement des caries
📋 Plan de traitement détaillé
```

### 🔴🔴 Risque Critique
```
⚡ INTERVENTION IMMÉDIATE
🔬 Examen complet + radiographies
📅 Suivi tous les 2-3 mois
👨‍⚕️ Consultation spécialiste si nécessaire
```

---

## 📁 **DOSSIERS PATIENTS**

### Consulter les Dossiers

1. Va à la page: **"📁 Dossiers Patients"** dans le menu
2. Voir la liste de tous les patients analysés
3. Infos affichées:
   - Nom
   - Âge
   - Date de consultation
   - Niveau de risque
   - Confiance du diagnostic

### Statistiques Globales

Le système affiche:
- Nombre total de patients
- Distribution par niveau de risque
- Evolution dans le temps

---

## ⚙️ **FONCTIONNALITÉS PROFESSIONNELLES**

### ✅ Saisie Structurée
- Formulaire complet et intuitif
- Validation des données
- Interface logique et claire

### ✅ Prédictions Instantanées
- Résultats immédiats après l'analyse
- Basé sur un modèle entraîné (97.5% accuracy)
- Confiance statistique affichée

### ✅ Recommandations Explicitées
- Conseils cliniques automatiques
- Adaptés au niveau de risque
- Basés sur les bonnes pratiques dentaires

### ✅ Historique des Patients
- Tous les patients enregistrés
- Accessible à tout moment
- Vision globale de la patientèle

### ✅ Design Professionnel
- Couleurs médicales standards
- Typographie lisible
- Interface claire et organisée

---

## 📋 **CAS D'USAGE TYPIQUES**

### Cas 1: Primo-Consultation
```
1. Nouveau patient arrive
2. Remplir le formulaire
3. Analyser
4. Discuter du résultat
5. Établir le plan de traitement
```

### Cas 2: Suivi de Patient
```
1. Patient régulier revient
2. Créer nouvelle analyse
3. Comparer avec résultats précédents
4. Ajuster le suivi
```

### Cas 3: Dépistage de Groupe
```
1. Plusieurs patients à analyser
2. Remplir le formulaire pour chacun
3. Identifier les patients à risque
4. Prioriser les interventions
```

---

## 🔒 **INFORMATIONS IMPORTANTES**

### ⚠️ Avertissement Juridique

**Ce système est un OUTIL D'ASSISTANCE et ne remplace pas:**
- L'examen clinique du dentiste
- Les radiographies
- Le diagnostic professionnel
- La responsabilité du praticien

**Utiliser uniquement** comme aide à la décision clinique.

### 📊 Technologie Utilisée

- **Modèle ML:** XGBoost (Gradient Boosting)
- **Données:** Entraîné sur 1000+ cas dentaires
- **Accuracy:** 97.5% en validation
- **Version:** 1.0 (2026)

---

## 🆘 **BESOIN D'AIDE?**

### Erreur: "Fichiers du modèle manquants"
```
→ Place les 3 fichiers dans: c:\hackathon\models\
→ xgboost_dental_classifier.pkl
→ scaler.pkl
→ model_metadata.json
```

### Erreur: "Streamlit ne lancse pas"
```
→ Installe: pip install streamlit
→ Relance: streamlit run dashboard_professionnel.py
```

### Le système tourne lentement
```
→ Ferme les autres applications
→ Redémarre l'application
→ Vérifi ta connexion internet (si applicable)
```

---

## 📞 **SUPPORT**

Pour toute question ou problème:
1. Vérifie que tous les fichiers sont en place
2. Redémarre l'application
3. Contacte l'administrateur informatique

---

## ✨ **RÉSUMÉ**

| Ce que tu peux faire         | Comment |
|------------------------------|---------|
| Analyser un patient          | Page "Nouveau Patient" |
| Voir les recommandations     | Après l'analyse |
| Consulter l'historique       | Page "Dossiers Patients" |
| Lancer l'app                 | Double-clic LANCER_PROFESSIONNEL.bat |
| Voir les statistiques        | Page "Dossiers Patients" |

---

**Bonne utilisation! 🦷**

Version 1.0 - Avril 2026

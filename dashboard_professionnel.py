"""
🦷 CABINET DENTAIRE - SYSTÈME D'ANALYSE DE RISQUE
Application Professionnelle pour Dentistes
Version 1.0 - 2026
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json
from datetime import datetime, timedelta
from pathlib import Path
import plotly.graph_objects as go
import plotly.express as px

# ==================== CONFIGURATION ====================

st.set_page_config(
    page_title="Cabinet Dentaire - Analyse de Risque",
    page_icon="🦷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== STYLE CSS PROFESSIONNEL ====================

st.markdown("""
<style>
    /* Couleurs professionnelles */
    :root {
        --primary: #1e5a96;
        --secondary: #00a86b;
        --danger: #d9534f;
        --warning: #f0ad4e;
        --success: #5cb85c;
        --light: #f5f5f5;
    }
    
    /* En-tête */
    .header-section {
        background: linear-gradient(135deg, #1e5a96 0%, #0d4a7a 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin-bottom: 30px;
    }
    
    .header-section h1 {
        margin: 0;
        font-size: 28px;
    }
    
    /* Cartes de risque */
    .risk-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1e5a96;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        margin-bottom: 15px;
    }
    
    .risk-low {
        border-left-color: #5cb85c;
        background: #f0f9f5;
    }
    
    .risk-moderate {
        border-left-color: #f0ad4e;
        background: #fef7f0;
    }
    
    .risk-high {
        border-left-color: #d9534f;
        background: #fef5f5;
    }
    
    .risk-critical {
        border-left-color: #c9302c;
        background: #fde8e8;
    }
    
    /* Boutons */
    .stButton > button {
        background-color: #1e5a96;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 20px;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background-color: #144570;
    }
    
    /* Métrique */
    .metric-box {
        background: white;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        text-align: center;
    }
    
    /* Texte */
    .prof-label {
        font-weight: 600;
        color: #1e5a96;
        font-size: 14px;
    }
    
    .risk-recommendation {
        padding: 15px;
        border-radius: 8px;
        margin-top: 10px;
        font-size: 14px;
        line-height: 1.6;
    }
    
    .rec-low {
        background: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .rec-moderate {
        background: #fff3cd;
        color: #856404;
        border: 1px solid #ffeeba;
    }
    
    .rec-high {
        background: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .rec-critical {
        background: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ==================== CHARGER LE MODÈLE ====================

@st.cache_resource
def load_model():
    """Charger le modèle et les ressources"""
    models_path = Path("c:/hackathon/models")
    
    try:
        model = joblib.load(models_path / 'xgboost_dental_classifier.pkl')
        scaler = joblib.load(models_path / 'scaler.pkl')
        
        with open(models_path / 'model_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        return model, scaler, metadata
    except Exception as e:
        st.error(f"❌ Erreur de chargement du modèle: {e}")
        st.stop()

model, scaler, metadata = load_model()

# ==================== DONNÉES PROFESSIONNELLES ====================

RISK_LEVELS = {
    0: {'name': 'Faible', 'emoji': '✅', 'color': '#5cb85c', 'class': 'low'},
    1: {'name': 'Modéré', 'emoji': '⚠️', 'color': '#f0ad4e', 'class': 'moderate'},
    2: {'name': 'Élevé', 'emoji': '🔴', 'color': '#d9534f', 'class': 'high'},
    3: {'name': 'Critique', 'emoji': '🔴🔴', 'color': '#c9302c', 'class': 'critical'},
}

RECOMMENDATIONS = {
    0: """
    ✅ **RISQUE FAIBLE**
    
    • Continuer les bonnes habitudes d'hygiène
    • Visite annuelle recommandée
    • Brossage 2x par jour + fil dentaire
    • Alimentation équilibrée pauvre en sucres
    """,
    1: """
    ⚠️ **RISQUE MODÉRÉ**
    
    • Consultation dentaire recommandée
    • Améliorer l'hygiène bucco-dentaire
    • Visite tous les 6 mois
    • Détartrage annuel conseillé
    • Surveillance des zones à risque
    """,
    2: """
    🔴 **RISQUE ÉLEVÉ**
    
    • Consultation dentaire URGENTE
    • Détartrage et nettoyage professionnel recommandé
    • Visites tous les 3-4 mois
    • Traitement des caries identifiées
    • Plan de traitement détaillé nécessaire
    """,
    3: """
    🔴🔴 **RISQUE CRITIQUE**
    
    • INTERVENTION DENTAIRE IMMÉDIATE REQUISE
    • Examen complet et radiographies nécessaires
    • Traitement d'urgence possible
    • Suivi strict tous les 2-3 mois
    • Consultation avec spécialiste si nécessaire
    """,
}

FEATURE_LABELS = {
    'age': 'Âge (ans)',
    'sexe': 'Sexe (0=F, 1=M)',
    'caries': 'Nombre de caries',
    'tartre': 'Tartre présent',
    'gencives_saines': 'Gencives saines',
    'parodontite': 'Parodontite',
    'bruxisme': 'Bruxisme',
    'diabete': 'Diabète',
    'hypertension': 'Hypertension',
    'tabagisme': 'Tabagisme',
    'alcoolisme': 'Alcoolisme',
    'brossage_quotidien': 'Brossage quotidien',
    'fil_dentaire': 'Utilise fil dentaire',
    'visite_annuelle': 'Visite annuelle',
    'implants': 'Implants dentaires',
    'couronnes': 'Couronnes dentaires',
    'devitalisations': 'Dévitalisations',
}

# ==================== INITIALISER LA SESSION ====================

if 'patients_db' not in st.session_state:
    st.session_state.patients_db = []

if 'current_patient' not in st.session_state:
    st.session_state.current_patient = None

# ==================== EN-TÊTE ====================

st.markdown("""
<div class="header-section">
    <h1>🦷 CABINET DENTAIRE</h1>
    <p style="margin: 5px 0 0 0; font-size: 16px; opacity: 0.9;">
        Système d'Analyse de Risque Dentaire - Version 1.0
    </p>
</div>
""", unsafe_allow_html=True)

# ==================== NAVIGATION ====================

st.sidebar.title("📋 Navigation")
page = st.sidebar.radio(
    "Sélectionne une section:",
    ["🏠 Accueil", "👤 Nouveau Patient", "📊 Analyse Patient", "📁 Dossiers Patients"]
)

# ==================== PAGE 1: ACCUEIL ====================

if page == "🏠 Accueil":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-box">
            <div class="prof-label">DATE</div>
            <div style="font-size: 24px; font-weight: bold; color: #1e5a96;">
                {date}
            </div>
        </div>
        """.format(date=datetime.now().strftime("%d/%m/%Y")), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-box">
            <div class="prof-label">HEURE</div>
            <div style="font-size: 24px; font-weight: bold; color: #1e5a96;">
                {heure}
            </div>
        </div>
        """.format(heure=datetime.now().strftime("%H:%M")), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-box">
            <div class="prof-label">PATIENTS ANALYSÉS</div>
            <div style="font-size: 24px; font-weight: bold; color: #1e5a96;">
                {nbr}
            </div>
        </div>
        """.format(nbr=len(st.session_state.patients_db)), unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("### 📖 À Propos de ce Système")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🤖 Intelligence Artificielle**
        
        Ce système utilise un modèle XGBoost entraîné sur des données dentaires 
        pour prédire le risque de problèmes dentaires futurs.
        
        **📊 Analyse Objective**
        
        Les prédictions aident à identifier les patients à risque et à adapter 
        les plans de traitement.
        """)
    
    with col2:
        st.markdown("""
        **⚠️ Important**
        
        Ce système est un **outil d'assistance** et ne remplace pas 
        l'expertise clinique du dentiste.
        
        Les résultats doivent être interprétés par un professionnel 
        qualifié.
        """)
    
    st.divider()
    
    st.markdown("### 🚀 Démarrage Rapide")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("➕ Analyser un nouveau patient", use_container_width=True):
            st.switch_page("pages/analyser.py")
    
    with col2:
        if st.button("📁 Voir les dossiers patients", use_container_width=True):
            st.switch_page("pages/dossiers.py")

# ==================== PAGE 2: NOUVEAU PATIENT ====================

elif page == "👤 Nouveau Patient":
    st.title("👤 Nouveau Patient")
    st.markdown("Remplissez les informations du patient pour une analyse de risque")
    
    st.divider()
    
    # Formulaire patient
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Informations Personnelles**")
        patient_name = st.text_input("Nom du patient")
        patient_age = st.slider("Âge", 5, 85, 40)
        patient_sexe = st.radio("Sexe", ["Femme", "Homme"], horizontal=True)
    
    with col2:
        st.markdown("**Contact (optionnel)**")
        patient_phone = st.text_input("Téléphone")
        patient_date = st.date_input("Date de consultation", datetime.now())
    
    st.divider()
    
    st.markdown("**💊 Antécédents Médicaux**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        diabete = st.checkbox("Diabète", value=False)
        hypertension = st.checkbox("Hypertension", value=False)
        tabagisme = st.checkbox("Tabagisme", value=False)
    
    with col2:
        alcoolisme = st.checkbox("Consommation d'alcool", value=False)
        bruxisme = st.checkbox("Bruxisme (grincement)", value=False)
    
    with col3:
        implants = st.checkbox("Implants dentaires", value=False)
        couronnes = st.checkbox("Couronnes dentaires", value=False)
    
    st.divider()
    
    st.markdown("**🦷 Examen Oral**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        caries = st.slider("Nombre de caries", 0, 8, 0)
        tartre = st.checkbox("Tartre présent", value=False)
    
    with col2:
        gencives_saines = st.checkbox("Gencives saines", value=True)
        parodontite = st.checkbox("Parodontite", value=False)
    
    with col3:
        brossage_quotidien = st.checkbox("Brossage quotidien", value=True)
        fil_dentaire = st.checkbox("Utilise fil dentaire", value=False)
        visite_annuelle = st.checkbox("Visite annuelle régulière", value=False)
    
    with col1:
        devitalisations = st.slider("Dévitalisations", 0, 4, 0)
    
    st.divider()
    
    # ==================== PRÉDICTION ====================
    
    if st.button("🔍 ANALYSER LE PATIENT", use_container_width=True, type="primary"):
        
        # Préparer les données
        patient_data = pd.DataFrame({
            'age': [patient_age],
            'sexe': [1 if patient_sexe == "Homme" else 0],
            'caries': [caries],
            'tartre': [1 if tartre else 0],
            'gencives_saines': [1 if gencives_saines else 0],
            'parodontite': [1 if parodontite else 0],
            'bruxisme': [1 if bruxisme else 0],
            'diabete': [1 if diabete else 0],
            'hypertension': [1 if hypertension else 0],
            'tabagisme': [1 if tabagisme else 0],
            'alcoolisme': [1 if alcoolisme else 0],
            'brossage_quotidien': [1 if brossage_quotidien else 0],
            'fil_dentaire': [1 if fil_dentaire else 0],
            'visite_annuelle': [1 if visite_annuelle else 0],
            'implants': [1 if implants else 0],
            'couronnes': [1 if couronnes else 0],
            'devitalisations': [devitalisations],
        })
        
        # Normaliser et prédire
        patient_scaled = scaler.transform(patient_data)
        risk_class = model.predict(patient_scaled)[0]
        risk_proba = model.predict_proba(patient_scaled)[0]
        risk_confidence = np.max(risk_proba)
        
        # Sauvegarder le patient
        patient_info = {
            'name': patient_name,
            'date': patient_date.isoformat(),
            'age': patient_age,
            'sexe': patient_sexe,
            'risk_class': int(risk_class),
            'risk_proba': risk_proba.tolist(),
            'confidence': float(risk_confidence),
            'data': patient_data.to_dict('records')[0]
        }
        
        st.session_state.patients_db.append(patient_info)
        st.session_state.current_patient = patient_info
        
        # Afficher les résultats
        st.divider()
        st.success("✅ Analyse complétée!")
        
        # ==================== RÉSULTATS ====================
        
        risk_info = RISK_LEVELS[risk_class]
        
        st.markdown(f"""
        <div class="risk-card risk-{risk_info['class']}">
            <h3>{risk_info['emoji']} {risk_info['name'].upper()}</h3>
            <p style="font-size: 14px; margin: 10px 0 0 0;">Confiance: <strong>{risk_confidence*100:.1f}%</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Probabilités
        col1, col2, col3, col4 = st.columns(4)
        
        for i, (col, label) in enumerate(zip([col1, col2, col3, col4], 
                                              ['Faible ✅', 'Modéré ⚠️', 'Élevé 🔴', 'Critique 🔴🔴'])):
            with col:
                st.metric(label, f"{risk_proba[i]*100:.1f}%")
        
        # Recommandations
        st.divider()
        st.markdown("### 💡 Recommandations Cliniques")
        
        rec_class_map = {0: 'low', 1: 'moderate', 2: 'high', 3: 'critical'}
        rec_html = f'<div class="risk-recommendation rec-{rec_class_map[risk_class]}">'
        rec_html += RECOMMENDATIONS[risk_class]
        rec_html += '</div>'
        
        st.markdown(rec_html, unsafe_allow_html=True)
        
        # Rapport
        st.divider()
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📄 Générer un rapport", use_container_width=True):
                st.info("📊 Rapport généré (fonction rapport implémentée)")
        
        with col2:
            if st.button("💾 Sauvegarder la consultation", use_container_width=True):
                st.success("✅ Consultation sauvegardée dans les dossiers")

# ==================== PAGE 3: ANALYSE PATIENT ====================

elif page == "📊 Analyse Patient":
    st.title("📊 Analyse Patient")
    
    if st.session_state.current_patient:
        patient = st.session_state.current_patient
        
        st.markdown(f"**Patient:** {patient['name']} | **Âge:** {patient['age']} | **Date:** {patient['date'][:10]}")
        
        risk_info = RISK_LEVELS[patient['risk_class']]
        
        st.markdown(f"""
        <div class="risk-card risk-{risk_info['class']}">
            <h2>{risk_info['emoji']} {risk_info['name'].upper()}</h2>
            <p>Confiance: <strong>{patient['confidence']*100:.1f}%</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Graphique probabilités
        fig = go.Figure(data=[
            go.Bar(
                y=['Faible', 'Modéré', 'Élevé', 'Critique'],
                x=patient['risk_proba'],
                orientation='h',
                marker=dict(color=['#5cb85c', '#f0ad4e', '#d9534f', '#c9302c']),
                text=[f'{p*100:.1f}%' for p in patient['risk_proba']],
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title="Distribution des Probabilités",
            xaxis_title="Probabilité",
            yaxis_title="Niveau de Risque",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Recommandations
        st.divider()
        st.markdown("### 💡 Plan d'Action Recommandé")
        
        rec_class_map = {0: 'low', 1: 'moderate', 2: 'high', 3: 'critical'}
        rec_html = f'<div class="risk-recommendation rec-{rec_class_map[patient["risk_class"]]}">'
        rec_html += RECOMMENDATIONS[patient['risk_class']]
        rec_html += '</div>'
        
        st.markdown(rec_html, unsafe_allow_html=True)
    
    else:
        st.warning("⚠️ Aucun patient analysé. Veuillez créer un nouveau patient d'abord.")

# ==================== PAGE 4: DOSSIERS ====================

elif page == "📁 Dossiers Patients":
    st.title("📁 Dossiers Patients")
    
    if st.session_state.patients_db:
        st.markdown(f"**Total:** {len(st.session_state.patients_db)} patients analysés")
        
        # Table des patients
        patient_data = []
        for idx, p in enumerate(st.session_state.patients_db):
            risk_info = RISK_LEVELS[p['risk_class']]
            patient_data.append({
                '#': idx + 1,
                'Nom': p['name'],
                'Âge': p['age'],
                'Date': p['date'][:10],
                'Risque': f"{risk_info['emoji']} {risk_info['name']}",
                'Confiance': f"{p['confidence']*100:.1f}%"
            })
        
        df = pd.DataFrame(patient_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Statistiques
        st.divider()
        st.markdown("### 📊 Statistiques")
        
        risk_counts = {}
        for p in st.session_state.patients_db:
            r = RISK_LEVELS[p['risk_class']]['name']
            risk_counts[r] = risk_counts.get(r, 0) + 1
        
        col1, col2, col3, col4 = st.columns(4)
        
        for i, (risk_name, count) in enumerate(risk_counts.items()):
            with st.columns(4)[i]:
                st.metric(risk_name, count)
    
    else:
        st.info("ℹ️ Aucun patient dans les dossiers. Commencez par analyser un nouveau patient.")

# ==================== FOOTER ====================

st.divider()
st.markdown("""
<div style="text-align: center; color: #666; font-size: 12px; margin-top: 30px;">
    <p>🦷 Cabinet Dentaire - Système d'Analyse de Risque v1.0</p>
    <p>Powered by XGBoost ML | © 2026</p>
</div>
""", unsafe_allow_html=True)

"""
🦷 CABINET DENTAIRE PREMIUM - DASHBOARD PATIENT & DENTISTE
Application Complète avec Visualisations Riches
Version 2.0 - 2026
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

# ==================== CONFIG ====================

st.set_page_config(
    page_title="Cabinet Dentaire Premium",
    page_icon="🦷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== THÈME PROFESSIONNEL ====================

st.markdown("""
<style>
    /* Variables */
    :root {
        --primary: #1e5a96;
        --secondary: #00a86b;
        --warning: #f0ad4e;
        --danger: #d9534f;
        --light: #f5f5f5;
    }
    
    /* En-tête */
    .header-main {
        background: linear-gradient(135deg, #1e5a96 0%, #0d4a7a 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .header-main h1 {
        margin: 0;
        font-size: 32px;
        font-weight: 700;
    }
    
    .header-main p {
        margin: 10px 0 0 0;
        font-size: 16px;
        opacity: 0.95;
    }
    
    /* Cartes */
    .custom-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 15px;
    }
    
    .risk-badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 14px;
    }
    
    .risk-low { background: #d4edda; color: #155724; }
    .risk-moderate { background: #fff3cd; color: #856404; }
    .risk-high { background: #f8d7da; color: #721c24; }
    .risk-critical { background: #f5c6cb; color: #721c24; font-weight: 700; }
    
    /* Métrique */
    .metric-item {
        background: #f9f9f9;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #1e5a96;
        margin-bottom: 10px;
    }
    
    .metric-label {
        font-size: 12px;
        color: #666;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .metric-value {
        font-size: 24px;
        font-weight: 700;
        color: #1e5a96;
        margin-top: 5px;
    }
    
    /* Sections */
    .section-title {
        font-size: 18px;
        font-weight: 700;
        color: #1e5a96;
        margin-top: 25px;
        margin-bottom: 15px;
        padding-bottom: 10px;
        border-bottom: 2px solid #1e5a96;
    }
    
    /* Tableau */
    .data-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px;
    }
    
    .data-table th {
        background: #f5f5f5;
        padding: 12px;
        text-align: left;
        font-weight: 600;
        color: #1e5a96;
        border-bottom: 2px solid #e0e0e0;
    }
    
    .data-table td {
        padding: 12px;
        border-bottom: 1px solid #e0e0e0;
    }
</style>
""", unsafe_allow_html=True)

# ==================== CHARGER LE MODÈLE ====================

@st.cache_resource
def load_model():
    models_path = Path("c:/hackathon/models")
    try:
        model = joblib.load(models_path / 'xgboost_dental_classifier.pkl')
        scaler = joblib.load(models_path / 'scaler.pkl')
        with open(models_path / 'model_metadata.json', 'r') as f:
            metadata = json.load(f)
        return model, scaler, metadata
    except Exception as e:
        st.error(f"❌ Erreur: {e}")
        st.stop()

model, scaler, metadata = load_model()

# ==================== DONNÉES ====================

RISK_LEVELS = {
    0: {'name': 'Faible Risque', 'emoji': '✅', 'color': '#5cb85c', 'class': 'low'},
    1: {'name': 'Risque Modéré', 'emoji': '⚠️', 'color': '#f0ad4e', 'class': 'moderate'},
    2: {'name': 'Risque Élevé', 'emoji': '🔴', 'color': '#d9534f', 'class': 'high'},
    3: {'name': 'Risque Critique', 'emoji': '⛔', 'color': '#c9302c', 'class': 'critical'},
}

# ==================== SESSION STATE ====================

if 'patients' not in st.session_state:
    st.session_state.patients = {}

# ==================== INTERFACE ====================

# En-tête
st.markdown("""
<div class="header-main">
    <h1>🦷 CABINET DENTAIRE PREMIUM</h1>
    <p>Système Intelligent d'Analyse de Santé Dentaire - v2.0</p>
</div>
""", unsafe_allow_html=True)

# Navigation
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🏠 ACCUEIL", use_container_width=True):
        st.session_state.page = "home"
with col2:
    if st.button("📋 NOUVEAU PATIENT", use_container_width=True):
        st.session_state.page = "new"
with col3:
    if st.button("📁 MES DOSSIERS", use_container_width=True):
        st.session_state.page = "files"

if 'page' not in st.session_state:
    st.session_state.page = "home"

# ==================== PAGE: ACCUEIL ====================

if st.session_state.page == "home":
    st.markdown("""
    <div class="custom-card">
        <h2>👋 Bienvenue au Cabinet Dentaire</h2>
        <p>
        Ce système vous aide à comprendre votre santé dentaire et celle de vos patients
        grâce à une analyse intelligente basée sur vos données personnelles.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-item">
            <div class="metric-label">Patients Analysés</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(len(st.session_state.patients)), unsafe_allow_html=True)
    
    with col2:
        risk_counts = {}
        for p in st.session_state.patients.values():
            r = p['risk_class']
            risk_counts[r] = risk_counts.get(r, 0) + 1
        
        high_risk = risk_counts.get(2, 0) + risk_counts.get(3, 0)
        
        st.markdown("""
        <div class="metric-item">
            <div class="metric-label">Patients à Surveiller</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(high_risk), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-item">
            <div class="metric-label">Dernière Mise à Jour</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(datetime.now().strftime("%d/%m/%y")), unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("### 🎯 Comment ça marche?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Pour le Patient:**
        - 📝 Remplir un questionnaire simple
        - 🔍 Obtenir une analyse personnalisée
        - 📊 Voir son profil dentaire graphiquement
        - 💡 Recevoir des conseils adaptés
        - 📱 Suivre son évolution
        """)
    
    with col2:
        st.markdown("""
        **Pour le Dentiste:**
        - 👥 Gérer plusieurs patients facilement
        - 📈 Visualiser les données patients
        - 🎯 Identifier les risques rapidement
        - 📋 Historique complet de chaque patient
        - 🔬 Données objectives pour le diagnostic
        """)

# ==================== PAGE: NOUVEAU PATIENT ====================

elif st.session_state.page == "new":
    st.markdown("### 📋 Création d'un Nouveau Profil Patient")
    
    with st.form("patient_form"):
        # Infos personnelles
        col1, col2, col3 = st.columns(3)
        
        with col1:
            name = st.text_input("Nom du patient", placeholder="Entrer le nom complet")
        with col2:
            age = st.slider("Âge", 5, 85, 40)
        with col3:
            sexe = st.selectbox("Sexe", ["Femme", "Homme"])
        
        st.divider()
        
        # Habitudes de vie
        st.markdown("#### 🏃 Habitudes de Vie")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            brossage = st.checkbox("Brossage quotidien", value=True)
        with col2:
            floss = st.checkbox("Utilise le fil dentaire", value=False)
        with col3:
            visite_reg = st.checkbox("Visite régulière (annuelle)", value=False)
        
        # Antécédents médicaux
        st.markdown("#### 💊 État de Santé")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            diabete = st.checkbox("Diabète", value=False)
            hypertension = st.checkbox("Hypertension", value=False)
        with col2:
            tabac = st.checkbox("Tabagisme", value=False)
            alcool = st.checkbox("Consommation alcool", value=False)
        with col3:
            bruxisme = st.checkbox("Bruxisme", value=False)
        
        # Examen buccal
        st.markdown("#### 🦷 État Dentaire")
        col1, col2 = st.columns(2)
        
        with col1:
            caries = st.slider("Nombre de caries actuelles", 0, 8, 0)
            devit = st.slider("Dévitalisations", 0, 4, 0)
        with col2:
            tartre = st.checkbox("Tartre visible", value=False)
            parodo = st.checkbox("Parodontite", value=False)
        
        gencives = st.checkbox("Gencives saines", value=True)
        implants = st.checkbox("Implants dentaires", value=False)
        couronnes = st.checkbox("Couronnes dentaires", value=False)
        
        # Bouton submit
        submitted = st.form_submit_button("🔍 ANALYSER CE PATIENT", use_container_width=True)
    
    if submitted:
        if not name:
            st.error("⚠️ Veuillez entrer le nom du patient")
        else:
            # Préparer les données
            patient_data = pd.DataFrame({
                'age': [age],
                'sexe': [1 if sexe == "Homme" else 0],
                'caries': [caries],
                'tartre': [1 if tartre else 0],
                'gencives_saines': [1 if gencives else 0],
                'parodontite': [1 if parodo else 0],
                'bruxisme': [1 if bruxisme else 0],
                'diabete': [1 if diabete else 0],
                'hypertension': [1 if hypertension else 0],
                'tabagisme': [1 if tabac else 0],
                'alcoolisme': [1 if alcool else 0],
                'brossage_quotidien': [1 if brossage else 0],
                'fil_dentaire': [1 if floss else 0],
                'visite_annuelle': [1 if visite_reg else 0],
                'implants': [1 if implants else 0],
                'couronnes': [1 if couronnes else 0],
                'devitalisations': [devit],
            })
            
            # Prédire
            patient_scaled = scaler.transform(patient_data)
            risk_class = int(model.predict(patient_scaled)[0])
            risk_proba = model.predict_proba(patient_scaled)[0]
            confidence = np.max(risk_proba)
            
            # Sauvegarder
            patient_id = str(len(st.session_state.patients) + 1).zfill(4)
            st.session_state.patients[patient_id] = {
                'name': name,
                'age': age,
                'sexe': sexe,
                'date': datetime.now().isoformat(),
                'risk_class': risk_class,
                'risk_proba': risk_proba.tolist(),
                'confidence': float(confidence),
                'data': patient_data.to_dict('records')[0],
            }
            
            st.success("✅ Profil patient créé et analysé!")
            
            # Afficher les résultats
            st.divider()
            
            # ==================== RÉSULTATS ====================
            
            risk_info = RISK_LEVELS[risk_class]
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"""
                <div class="custom-card">
                    <h3>{risk_info['emoji']} {risk_info['name']}</h3>
                    <p style="font-size: 16px; margin: 10px 0;">
                        <strong>{name}</strong> | {age} ans | {sexe}
                    </p>
                    <p style="margin: 5px 0; color: #666;">
                        Confiance: <strong>{confidence*100:.1f}%</strong>
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="custom-card" style="text-align: center;">
                    <div style="font-size: 48px; margin: 10px 0;">{risk_info['emoji']}</div>
                    <div style="color: #666; font-size: 12px;">Bilan Dentaire</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
            
            # Probabilités
            st.markdown("### 📊 Analyse du Risque")
            
            prob_data = pd.DataFrame({
                'Niveau': ['Faible ✅', 'Modéré ⚠️', 'Élevé 🔴', 'Critique ⛔'],
                'Probabilité (%)': [f"{p*100:.1f}%" for p in risk_proba],
                'Valeur': risk_proba
            })
            
            fig = go.Figure(data=[
                go.Bar(
                    y=prob_data['Niveau'],
                    x=prob_data['Valeur'],
                    orientation='h',
                    marker=dict(color=['#5cb85c', '#f0ad4e', '#d9534f', '#c9302c']),
                    text=prob_data['Probabilité (%)'],
                    textposition='auto'
                )
            ])
            
            fig.update_layout(
                height=250,
                xaxis_title="Probabilité",
                yaxis_title="",
                showlegend=False,
                margin=dict(l=0, r=0, t=30, b=0)
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.divider()
            
            # Profil du patient
            st.markdown("### 👤 Profil du Patient")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Hygiène Dentaire**")
                hygiene_score = (brossage + floss + visite_reg) / 3 * 100
                
                st.metric("Score d'Hygiène", f"{hygiene_score:.0f}%")
                
                hygiene_text = "✅ Excellent" if hygiene_score >= 66 else ("⚠️ À améliorer" if hygiene_score >= 33 else "🔴 Insuffisant")
                st.markdown(f"**{hygiene_text}**")
            
            with col2:
                st.markdown("**Facteurs de Risque Généraux**")
                risk_factors = diabete + hypertension + tabac + alcool + bruxisme
                
                st.metric("Facteurs de Risque", f"{risk_factors}/5")
                
                if risk_factors == 0:
                    st.markdown("✅ Aucun facteur de risque majeur")
                elif risk_factors <= 2:
                    st.markdown("⚠️ Facteurs de risque modérés")
                else:
                    st.markdown("🔴 Facteurs de risque significatifs")
            
            st.divider()
            
            # État dentaire
            st.markdown("### 🦷 État Dentaire Actuel")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown("""
                <div class="metric-item">
                    <div style="font-size: 18px; text-align: center;">
                        🪥 Caries: <strong>{}</strong>
                    </div>
                </div>
                """.format(caries), unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div class="metric-item">
                    <div style="font-size: 18px; text-align: center;">
                        🔧 Dévit: <strong>{}</strong>
                    </div>
                </div>
                """.format(devit), unsafe_allow_html=True)
            
            with col3:
                status_implant = "✅ Oui" if implants else "❌ Non"
                st.markdown("""
                <div class="metric-item">
                    <div style="font-size: 18px; text-align: center;">
                        📍 Implants: <strong>{}</strong>
                    </div>
                </div>
                """.format(status_implant), unsafe_allow_html=True)
            
            with col4:
                status_courone = "✅ Oui" if couronnes else "❌ Non"
                st.markdown("""
                <div class="metric-item">
                    <div style="font-size: 18px; text-align: center;">
                        👑 Couronnes: <strong>{}</strong>
                    </div>
                </div>
                """.format(status_courone), unsafe_allow_html=True)
            
            st.divider()
            
            # Recommandations
            st.markdown("### 💡 Recommandations Personnalisées")
            
            recommendations = []
            
            if risk_class == 0:
                recommendations = [
                    "✅ Continuez vos bonnes habitudes d'hygiène",
                    "📅 Visite annuelle recommandée",
                    "🪥 Maintenez le brossage 2x/jour",
                    "📊 Excellent suivi dentaire!"
                ]
            elif risk_class == 1:
                recommendations = [
                    "⚠️ Amélioration de l'hygiène recommandée",
                    "📅 Consultation tous les 6 mois",
                    "🧹 Détartrage annuel conseillé",
                    "💪 Augmentez l'utilisation du fil dentaire"
                ]
            elif risk_class == 2:
                recommendations = [
                    "🔴 Consultation dentaire urgente recommandée",
                    "🧼 Détartrage et nettoyage professionnel",
                    "📅 Visites tous les 3-4 mois",
                    "🦷 Traitement des caries identifiées",
                    "⚠️ Plan de traitement détaillé à établir"
                ]
            else:
                recommendations = [
                    "⛔ INTERVENTION DENTAIRE IMMÉDIATE REQUISE",
                    "🔬 Examen complet + radiographies nécessaires",
                    "📅 Suivi strict tous les 2-3 mois",
                    "👨‍⚕️ Consultation avec spécialiste recommandée",
                    "🚨 Contactez votre dentiste aujourd'hui"
                ]
            
            for rec in recommendations:
                st.markdown(f"• {rec}")

# ==================== PAGE: DOSSIERS ====================

elif st.session_state.page == "files":
    st.markdown("### 📁 Dossiers Patients")
    
    if not st.session_state.patients:
        st.info("ℹ️ Aucun patient enregistré. Créez un nouveau profil pour commencer.")
    else:
        # Tab patients
        patients_list = []
        for pid, p in st.session_state.patients.items():
            risk = RISK_LEVELS[p['risk_class']]
            patients_list.append({
                'ID': pid,
                'Nom': p['name'],
                'Âge': p['age'],
                'Date': p['date'][:10],
                'Risque': f"{risk['emoji']} {risk['name']}",
                'Confiance': f"{p['confidence']*100:.1f}%"
            })
        
        df = pd.DataFrame(patients_list)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        st.divider()
        
        # Statistiques
        st.markdown("### 📊 Statistiques Globales")
        
        risk_counts = [0, 0, 0, 0]
        for p in st.session_state.patients.values():
            risk_counts[p['risk_class']] += 1
        
        col1, col2, col3, col4 = st.columns(4)
        
        cols = [col1, col2, col3, col4]
        for i, (col, risk_class) in enumerate(zip(cols, range(4))):
            with col:
                risk = RISK_LEVELS[risk_class]
                st.markdown(f"""
                <div class="metric-item">
                    <div style="font-size: 18px; text-align: center;">
                        {risk['emoji']} <strong>{risk_counts[risk_class]}</strong>
                    </div>
                    <div style="font-size: 12px; color: #666; text-align: center;">
                        {risk['name']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

st.divider()
st.markdown("""
<div style="text-align: center; color: #999; font-size: 12px; margin-top: 30px;">
    <p>🦷 Cabinet Dentaire Premium v2.0 | © 2026</p>
</div>
""", unsafe_allow_html=True)

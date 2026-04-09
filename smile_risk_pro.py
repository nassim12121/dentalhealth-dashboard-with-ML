"""
🦷 SMILE RISK PRO - Système Intelligent d'Analyse Dentaire
Version Bimodale: Patient + Dentiste
Basé sur IA XGBoost - Approche Originale et Innovante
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
from PIL import Image
import io

# ==================== CONFIG ====================

st.set_page_config(
    page_title="SMILE RISK PRO - Santé Dentaire Intelligente",
    page_icon="😁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CSS PROFESSIONNEL & MODERNE ====================

st.markdown("""
<style>
    /* Thème moderne */
    :root {
        --primary: #00d4ff;
        --dark: #0a0e27;
        --accent: #ff6b6b;
        --success: #00ff88;
        --warning: #ffb300;
    }
    
    body {
        background: linear-gradient(135deg, #0a0e27 0%, #142843 100%);
        color: #ffffff;
    }
    
    /* Header */
    .main-header {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.2);
    }
    
    /* Cartes */
    .card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(0, 212, 255, 0.3);
        padding: 20px;
        border-radius: 12px;
        backdrop-filter: blur(10px);
        margin-bottom: 15px;
    }
    
    /* Cartes de risque */
    .risk-card {
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        font-weight: bold;
        font-size: 24px;
        margin: 15px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .risk-excellent {
        background: linear-gradient(135deg, #00ff88 0%, #00cc66 100%);
        color: white;
    }
    
    .risk-good {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        color: white;
    }
    
    .risk-caution {
        background: linear-gradient(135deg, #ffb300 0%, #ff8800 100%);
        color: white;
    }
    
    .risk-alert {
        background: linear-gradient(135deg, #ff6b6b 0%, #cc0000 100%);
        color: white;
    }
    
    /* Score visuel */
    .score-gauge {
        text-align: center;
        padding: 20px;
        border-radius: 10px;
        background: rgba(0, 212, 255, 0.1);
        border: 2px solid rgba(0, 212, 255, 0.3);
    }
    
    /* Recommandations */
    .recommendation-box {
        background: rgba(0, 255, 136, 0.1);
        border-left: 4px solid #00ff88;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    
    .alert-box {
        background: rgba(255, 107, 107, 0.1);
        border-left: 4px solid #ff6b6b;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    
    /* Boutons */
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
    }
    
    /* Badges */
    .badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
        margin: 5px;
    }
    
    .badge-success {
        background: rgba(0, 255, 136, 0.2);
        color: #00ff88;
        border: 1px solid #00ff88;
    }
    
    .badge-warning {
        background: rgba(255, 179, 0, 0.2);
        color: #ffb300;
        border: 1px solid #ffb300;
    }
    
    .badge-danger {
        background: rgba(255, 107, 107, 0.2);
        color: #ff6b6b;
        border: 1px solid #ff6b6b;
    }
</style>
""", unsafe_allow_html=True)

# ==================== CHARGER LE MODÈLE ====================

@st.cache_resource
def load_model():
    """Charger le modèle ML"""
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

RISK_PROFILES = {
    0: {
        'name': 'EXCELLENT',
        'emoji': '😁',
        'patient_msg': 'Votre sourire est en excellent état!',
        'doctor_msg': 'Faible risque - Suivi standard',
        'color': 'risk-excellent',
        'icon': '✅',
        'advice_patient': [
            '✨ Continuez vos bonnes habitudes!',
            '🪥 Brossage 2x par jour',
            '🧵 Fil dentaire quotidien',
            '🍎 Alimention équilibrée',
            '📅 Visite annuelle'
        ],
        'advice_doctor': [
            'Visite annuelle de routine',
            'Maintenir les bonnes pratiques',
            'Prophylaxie standard'
        ]
    },
    1: {
        'name': 'BON',
        'emoji': '😊',
        'patient_msg': 'Votre sourire est en bon état avec quelques points à améliorer',
        'doctor_msg': 'Risque modéré - Suivi rapproché',
        'color': 'risk-good',
        'icon': '⚠️',
        'advice_patient': [
            '🎯 Améliorer votre hygiène dentaire',
            '🪥 Intensifier le brossage',
            '🧵 Utiliser le fil dentaire quotidiennement',
            '🍬 Réduire les sucres',
            '📅 Visite 2x par an'
        ],
        'advice_doctor': [
            'Consultation tous les 6 mois',
            'Détartrage annuel',
            'Surveillance des zones sensibles',
            'Éducation du patient'
        ]
    },
    2: {
        'name': 'ATTENTION REQUISE',
        'emoji': '😐',
        'patient_msg': 'Votre santé dentaire nécessite une attention particulière',
        'doctor_msg': 'Risque élevé - Intervention recommandée',
        'color': 'risk-caution',
        'icon': '🔴',
        'advice_patient': [
            '⚡ Une consultation dentaire est importante',
            '🦷 Traitement des problèmes identifiés',
            '📋 Suivre le plan suggéré par votre dentiste',
            '🏥 Visite tous les 3-4 mois',
            '💪 Engagement envers l\'amélioration'
        ],
        'advice_doctor': [
            'Intervention dentaire recommandée',
            'Détartrage et nettoyage professionnel',
            'Suivi tous les 3-4 mois',
            'Traitement des caries identifiées',
            'Plan de traitement détaillé'
        ]
    },
    3: {
        'name': 'CRITIQUE',
        'emoji': '😰',
        'patient_msg': 'Une action immédiate est requise',
        'doctor_msg': 'Risque critique - Intervention urgente',
        'color': 'risk-alert',
        'icon': '🚨',
        'advice_patient': [
            '🚨 Consultez un dentiste dès que possible',
            '🏥 Ne pas repousser la visite',
            '💊 Prendre soin de votre santé bucco-dentaire',
            '📞 Appeler pour un rendez-vous urgent',
            '👨‍⚕️ Suivre les recommandations du spécialiste'
        ],
        'advice_doctor': [
            'CONSULTATION URGENTE REQUISE',
            'Examen complet avec radiographies',
            'Traitement immédiat si nécessaire',
            'Référence à un spécialiste si indiqué',
            'Suivi étroit (2-3 mois)'
        ]
    }
}

# ==================== SESSION STATE ====================

if 'patients_history' not in st.session_state:
    st.session_state.patients_history = []

if 'current_analysis' not in st.session_state:
    st.session_state.current_analysis = None

# ==================== FONCTION: ANALYSE ====================

def analyze_patient(patient_data):
    """Analyser un patient avec le modèle"""
    
    df = pd.DataFrame([patient_data])
    df_scaled = scaler.transform(df)
    
    risk_class = int(model.predict(df_scaled)[0])
    risk_proba = model.predict_proba(df_scaled)[0]
    confidence = float(np.max(risk_proba))
    
    return {
        'risk_class': risk_class,
        'risk_proba': risk_proba,
        'confidence': confidence,
        'profile': RISK_PROFILES[risk_class]
    }

# ==================== NAVIGATION ====================

st.sidebar.title("😁 SMILE RISK PRO")
st.sidebar.markdown("---")

user_type = st.sidebar.radio(
    "Je suis:",
    ["👤 Patient", "🦷 Dentiste"]
)

page = st.sidebar.radio(
    "Navigation:",
    {
        "👤 Patient": ["📊 Mon Analyse", "💡 Mes Conseils", "📈 Mon Suivi"],
        "🦷 Dentiste": ["🔍 Analyser Patient", "📁 Dossiers", "📈 Statistiques"]
    }[user_type]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
**SMILE RISK PRO v1.0**

Powered by XGBoost ML
© 2026
""")

# ==================== PAGE: PATIENT - MON ANALYSE ====================

if user_type == "👤 Patient" and page == "📊 Mon Analyse":
    
    st.markdown("""
    <div class="main-header">
        <h1>😁 Bienvenue dans SMILE RISK PRO</h1>
        <p>Analysez votre santé dentaire avec l'IA</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📋 Vos Informations")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        patient_name = st.text_input("Votre nom")
    
    with col2:
        patient_age = st.slider("Votre âge", 5, 85, 35)
    
    with col3:
        patient_sexe = st.selectbox("Sexe", ["Femme", "Homme"])
    
    st.markdown("### 🏥 État Dentaire Actuel")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        caries = st.slider("Caries", 0, 8, 0)
    
    with col2:
        tartre = st.checkbox("Tartre?")
    
    with col3:
        gencives = st.checkbox("Gencives saines?", value=True)
    
    with col4:
        parodontite = st.checkbox("Parodontite?")
    
    st.markdown("### 💪 Vos Habitudes")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        brossage = st.checkbox("Brossage quotidien?", value=True)
        fil = st.checkbox("Fil dentaire?")
    
    with col2:
        visite = st.checkbox("Visite annuelle?", value=True)
        bruxisme = st.checkbox("Grincement?")
    
    with col3:
        tabac = st.checkbox("Tabagisme?")
        alcool = st.checkbox("Alcool régulier?")
    
    st.markdown("### 🏥 Conditions Médicales")
    
    col1, col2 = st.columns(2)
    
    with col1:
        diabete = st.checkbox("Diabète?")
        hypertension = st.checkbox("Hypertension?")
    
    with col2:
        implants = st.checkbox("Implants?")
        couronnes = st.checkbox("Couronnes?")
    
    devit = st.slider("Dévitalisations", 0, 4, 0)
    
    # ==================== ANALYSE ====================
    
    if st.button("🔍 ANALYSER MON SOURIRE", use_container_width=True, type="primary"):
        
        patient_data = {
            'age': patient_age,
            'sexe': 1 if patient_sexe == "Homme" else 0,
            'caries': caries,
            'tartre': 1 if tartre else 0,
            'gencives_saines': 1 if gencives else 0,
            'parodontite': 1 if parodontite else 0,
            'bruxisme': 1 if bruxisme else 0,
            'diabete': 1 if diabete else 0,
            'hypertension': 1 if hypertension else 0,
            'tabagisme': 1 if tabac else 0,
            'alcoolisme': 1 if alcool else 0,
            'brossage_quotidien': 1 if brossage else 0,
            'fil_dentaire': 1 if fil else 0,
            'visite_annuelle': 1 if visite else 0,
            'implants': 1 if implants else 0,
            'couronnes': 1 if couronnes else 0,
            'devitalisations': devit,
        }
        
        result = analyze_patient(patient_data)
        st.session_state.current_analysis = {
            'name': patient_name,
            'date': datetime.now().isoformat(),
            'data': patient_data,
            'result': result
        }
        
        st.session_state.patients_history.append(st.session_state.current_analysis)
        st.rerun()
    
    # ==================== AFFICHER RÉSULTATS ====================
    
    if st.session_state.current_analysis:
        analysis = st.session_state.current_analysis
        result = analysis['result']
        profile = result['profile']
        risk_class = result['risk_class']
        
        st.divider()
        st.success("✅ Analyse Complétée!")
        
        # RÉSULTAT PRINCIPAL
        st.markdown(f"""
        <div class="risk-card {profile['color']}">
            <div style="font-size: 60px; margin-bottom: 10px;">{profile['emoji']}</div>
            <div style="font-size: 28px; margin-bottom: 5px;">{profile['name']}</div>
            <div style="font-size: 16px; opacity: 0.9;">{profile['patient_msg']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # PROBABILITÉS VISUELLES
        st.markdown("### 📊 Votre Score de Santé")
        
        colors = ['#00ff88', '#00d4ff', '#ffb300', '#ff6b6b']
        labels = ['Excellent', 'Bon', 'Attention', 'Critique']
        
        fig = go.Figure(data=[
            go.Bar(
                y=labels,
                x=result['risk_proba'],
                orientation='h',
                marker=dict(color=colors),
                text=[f'{p*100:.1f}%' for p in result['risk_proba']],
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title="Probabilité pour chaque catégorie",
            xaxis_title="Probabilité",
            yaxis_title="",
            height=300,
            showlegend=False,
            template="plotly_dark"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # CONFIANCE
        confidence_pct = result['confidence'] * 100
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown("### 💯 Confiance de l'Analyse")
        
        with col2:
            st.metric("", f"{confidence_pct:.1f}%")
        
        st.progress(result['confidence'])
        
        # CONSEILS PATIENT
        st.markdown(f"""
        <div class="recommendation-box">
            <h4>✨ Vos Conseils Personnalisés</h4>
        </div>
        """, unsafe_allow_html=True)
        
        for advice in profile['advice_patient']:
            st.markdown(f"• {advice}")

# ==================== PAGE: PATIENT - MES CONSEILS ====================

elif user_type == "👤 Patient" and page == "💡 Mes Conseils":
    
    st.markdown("""
    <div class="main-header">
        <h1>💡 Vos Conseils Personnalisés</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.current_analysis:
        profile = st.session_state.current_analysis['result']['profile']
        
        # Plan d'action
        st.markdown("### 📋 Votre Plan d'Action")
        
        for i, advice in enumerate(profile['advice_patient'], 1):
            st.markdown(f"""
            <div class="recommendation-box">
                <b>{i}. {advice}</b>
            </div>
            """, unsafe_allow_html=True)
        
        st.divider()
        
        #Conseils supplémentaires basés sur données
        st.markdown("### 🎯 Recommandations Basées sur Votre Profil")
        
        data = st.session_state.current_analysis['data']
        
        recommendations = []
        
        if data['tartre']:
            recommendations.append("🧹 Vous avez du tartre - Un détartrage professionnel est recommandé")
        
        if data['caries'] > 0:
            recommendations.append(f"🦷 Vous avez {data['caries']} caries - Traitement recommandé")
        
        if not data['brossage_quotidien']:
            recommendations.append("🪥 Brossez vos dents 2 fois par jour minimum")
        
        if not data['fil_dentaire']:
            recommendations.append("🧵 Utilisez le fil dentaire quotidiennement")
        
        if data['tabagisme']:
            recommendations.append("🚭 Arrêter le tabac améliorera votre santé dentaire")
        
        if data['diabete']:
            recommendations.append("💊 Gérez votre diabète - cela affecte votre santé dentaire")
        
        if not recommendations:
            st.success("✨ Excellent! Continuez à maintenir votre santé!")
        else:
            for rec in recommendations:
                st.info(rec)
    
    else:
        st.warning("⚠️ Veuillez d'abord effectuer une analyse (page Mon Analyse)")

# ==================== PAGE: PATIENT - MON SUIVI ====================

elif user_type == "👤 Patient" and page == "📈 Mon Suivi":
    
    st.markdown("""
    <div class="main-header">
        <h1>📈 Votre Historique de Santé</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.patients_history:
        st.markdown(f"### Analyses: {len(st.session_state.patients_history)}")
        
        for i, analysis in enumerate(reversed(st.session_state.patients_history), 1):
            profile = analysis['result']['profile']
            date = analysis['date'][:10]
            
            st.markdown(f"""
            <div class="card">
                <b>{i}. {profile['emoji']} {profile['name']}</b> - {date}
                <p>Confiance: {analysis['result']['confidence']*100:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("ℹ️ Aucune analyse pour le moment. Commencez à la page 'Mon Analyse'")

# ==================== PAGE: DENTISTE - ANALYSER ====================

elif user_type == "🦷 Dentiste" and page == "🔍 Analyser Patient":
    
    st.markdown("""
    <div class="main-header">
        <h1>🔍 Analyse Dentiste</h1>
        <p>Diagnostic Intelligent avec IA</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Formulaire complet
    col1, col2, col3 = st.columns(3)
    
    with col1:
        name = st.text_input("Nom du patient")
        age = st.slider("Âge", 5, 85, 40)
    
    with col2:
        sexe = st.selectbox("Sexe", ["Femme", "Homme"])
        date = st.date_input("Date consultation")
    
    with col3:
        phone = st.text_input("Téléphone")
        patient_id = st.text_input("ID Patient (optionnel)")
    
    st.divider()
    
    # Examen oral détaillé
    col1, col2, col3 = st.columns(3)
    
    with col1:
        caries = st.slider("Caries", 0, 8, 0)
        tartre = st.checkbox("Tartre")
        gencives = st.checkbox("Gencives saines", value=True)
        parodontite = st.checkbox("Parodontite")
    
    with col2:
        bruxisme = st.checkbox("Bruxisme")
        implants = st.checkbox("Implants")
        couronnes = st.checkbox("Couronnes")
        devit = st.slider("Dévitalisations", 0, 4, 0)
    
    with col3:
        brossage = st.checkbox("Brossage quotidien", value=True)
        fil = st.checkbox("Fil dentaire")
        visite = st.checkbox("Visite annuelle", value=True)
        diabete = st.checkbox("Diabète")
    
    col1, col2 = st.columns(2)
    
    with col1:
        hypertension = st.checkbox("Hypertension")
        tabac = st.checkbox("Tabagisme")
    
    with col2:
        alcool = st.checkbox("Alcoolisme")
    
    # ==================== ANALYSE DENTISTE ====================
    
    if st.button("🔬 ANALYSE COMPLÈTE", use_container_width=True, type="primary"):
        
        patient_data = {
            'age': age,
            'sexe': 1 if sexe == "Homme" else 0,
            'caries': caries,
            'tartre': 1 if tartre else 0,
            'gencives_saines': 1 if gencives else 0,
            'parodontite': 1 if parodontite else 0,
            'bruxisme': 1 if bruxisme else 0,
            'diabete': 1 if diabete else 0,
            'hypertension': 1 if hypertension else 0,
            'tabagisme': 1 if tabac else 0,
            'alcoolisme': 1 if alcool else 0,
            'brossage_quotidien': 1 if brossage else 0,
            'fil_dentaire': 1 if fil else 0,
            'visite_annuelle': 1 if visite else 0,
            'implants': 1 if implants else 0,
            'couronnes': 1 if couronnes else 0,
            'devitalisations': devit,
        }
        
        result = analyze_patient(patient_data)
        
        analysis = {
            'name': name,
            'age': age,
            'date': datetime.now().isoformat(),
            'data': patient_data,
            'result': result
        }
        
        st.session_state.current_analysis = analysis
        st.session_state.patients_history.append(analysis)
        st.rerun()
    
    # ==================== RÉSULTATS DENTISTE ====================
    
    if st.session_state.current_analysis:
        analysis = st.session_state.current_analysis
        result = analysis['result']
        profile = result['profile']
        risk_class = result['risk_class']
        
        st.divider()
        st.success("✅ Analyse Complétée!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="risk-card {profile['color']}">
                <div style="font-size: 40px; margin-bottom: 10px;">{profile['icon']}</div>
                <div style="font-size: 20px;">{profile['name']}</div>
                <div style="font-size: 14px; opacity: 0.9; margin-top: 10px;">{profile['doctor_msg']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("### 📊 Analyse IA")
            st.metric("Confiance", f"{result['confidence']*100:.1f}%")
            st.metric("Classe de Risque", risk_class)
            
            # Score
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=result['confidence']*100,
                title={'text': "Confiance IA"},
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={'axis': {'range': [0, 100]},
                       'bar': {'color': "#00d4ff"},
                       'steps': [
                           {'range': [0, 33], 'color': "#ff6b6b"},
                           {'range': [33, 66], 'color': "#ffb300"},
                           {'range': [66, 100], 'color': "#00ff88"}],
                       'threshold': {'line': {'color': "red"}, 'thickness': 4,
                                    'value': 90}}
            ))
            
            fig_gauge.update_layout(height=300, template="plotly_dark")
            st.plotly_chart(fig_gauge, use_container_width=True)
        
        st.divider()
        
        # Recommandations médicales
        st.markdown("### 💼 Plan de Traitement Recommandé")
        
        for advice in profile['advice_doctor']:
            st.markdown(f"""
            <div class="alert-box">
                {advice}
            </div>
            """, unsafe_allow_html=True)

# ==================== PAGE: DENTISTE - DOSSIERS ====================

elif user_type == "🦷 Dentiste" and page == "📁 Dossiers":
    
    st.markdown("""
    <div class="main-header">
        <h1>📁 Dossiers Patients</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.patients_history:
        st.markdown(f"**Total patients**: {len(st.session_state.patients_history)}")
        
        # Table
        data_table = []
        for analysis in st.session_state.patients_history:
            profile = analysis['result']['profile']
            data_table.append({
                'Nom': analysis['name'],
                'Âge': analysis['age'],
                'Risque': profile['emoji'] + ' ' + profile['name'],
                'Confiance': f"{analysis['result']['confidence']*100:.1f}%",
                'Date': analysis['date'][:10]
            })
        
        df = pd.DataFrame(data_table)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        st.divider()
        
        # Stats
        st.markdown("### 📊 Statistiques")
        
        risk_counts = {}
        for analysis in st.session_state.patients_history:
            r = analysis['result']['profile']['name']
            risk_counts[r] = risk_counts.get(r, 0) + 1
        
        cols = st.columns(len(risk_counts))
        for col, (risk, count) in zip(cols, risk_counts.items()):
            with col:
                st.metric(risk, count)
    
    else:
        st.info("ℹ️ Aucun patient dans les dossiers")

# ==================== PAGE: DENTISTE - STATS ====================

elif user_type == "🦷 Dentiste" and page == "📈 Statistiques":
    
    st.markdown("""
    <div class="main-header">
        <h1>📈 Tableau de Bord</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.patients_history:
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Patients", len(st.session_state.patients_history))
        
        with col2:
            avg_age = np.mean([a['age'] for a in st.session_state.patients_history])
            st.metric("Âge Moyen", f"{avg_age:.1f}")
        
        with col3:
            avg_confidence = np.mean([a['result']['confidence'] for a in st.session_state.patients_history])
            st.metric("Confiance Moyenne", f"{avg_confidence*100:.1f}%")
        
        with col4:
            critical = sum(1 for a in st.session_state.patients_history if a['result']['risk_class'] == 3)
            st.metric("Critiques", critical)
        
        st.divider()
        
        # Distribution risque
        st.markdown("### 🎯 Distribution du Risque")
        
        risk_dist = {}
        for analysis in st.session_state.patients_history:
            r = analysis['result']['profile']['name']
            risk_dist[r] = risk_dist.get(r, 0) + 1
        
        fig = px.pie(
            values=list(risk_dist.values()),
            names=list(risk_dist.keys()),
            title="Distribution des Niveaux de Risque"
        )
        
        fig.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("ℹ️ Pas assez de données pour afficher les statistiques")

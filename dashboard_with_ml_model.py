"""
🦷 INTÉGRER LE MODÈLE XGBOOST DANS LE DASHBOARD STREAMLIT
Guide complet + Code exemple

Après l'entraînement sur Kaggle, utiliser le modèle pour prédictions en temps réel
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ==================== CONFIGURATION ====================

st.set_page_config(
    page_title="Dashboard Dentaire + ML",
    page_icon="🦷",
    layout="wide"
)

st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .risk-high {
        color: #d43c3c;
        font-weight: bold;
        font-size: 20px;
    }
    .risk-medium {
        color: #f39c12;
        font-weight: bold;
        font-size: 20px;
    }
    .risk-low {
        color: #27ae60;
        font-weight: bold;
        font-size: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== CHARGER LE MODÈLE ====================

@st.cache_resource
def load_model():
    """Charger le modèle XGBoost et scaler"""
    try:
        model = joblib.load('models/xgboost_dental_classifier.pkl')
        scaler = joblib.load('models/scaler.pkl')
        
        with open('models/model_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        return model, scaler, metadata
    except FileNotFoundError:
        st.error("""
        ❌ Fichiers du modèle non trouvés!
        
        1. Télécharger depuis Kaggle:
           - xgboost_dental_classifier.pkl
           - scaler.pkl
           - model_metadata.json
        
        2. Créer dossier: models/
        3. Placer les fichiers dedans
        """)
        st.stop()

model, scaler, metadata = load_model()

# ==================== BARRE LATÉRALE ====================

with st.sidebar:
    st.title("🦷 Classification ML Dentaire")
    st.write(f"**Modèle:** XGBoost Classifier")
    st.write(f"**Accuracy:** {metadata.get('accuracy_test', 0):.4f}")
    st.write(f"**F1-Score:** {metadata.get('f1_score_test', 0):.4f}")
    
    menu = st.radio(
        "Navigation",
        ["📊 Dashboard", "🔮 Prédiction Patient", "📈 Analyse Features", "📋 Batch Prédictions"]
    )

# ==================== FEATURES DISPONIBLES ====================

FEATURES = metadata['feature_names']
CLASSES = metadata['class_names']
N_CLASSES = metadata['n_classes']

# ==================== PAGE 1: DASHBOARD ====================

if menu == "📊 Dashboard":
    st.header("📊 Vue d'ensemble - Classification ML")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🤖 Modèle", "XGBoost")
    with col2:
        st.metric("📊 Classes", N_CLASSES)
    with col3:
        st.metric("🎯 Accuracy", f"{metadata.get('accuracy_test', 0):.2%}")
    with col4:
        st.metric("⚡ Features", len(FEATURES))
    
    st.divider()
    
    st.subheader("💎 Top 10 Features Importantes")
    
    # Charger feature importance
    feature_importance = pd.DataFrame({
        'Feature': FEATURES,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False).head(10)
    
    fig = px.bar(
        feature_importance,
        x='Importance',
        y='Feature',
        orientation='h',
        title="Feature Importance du Modèle",
        color='Importance',
        color_continuous_scale='Viridis'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    st.subheader("📚 Classes de Risque")
    risk_info = pd.DataFrame({
        'Classe': list(range(N_CLASSES)),
        'Niveau de Risque': CLASSES,
        'Emoji': ['✅', '⚠️', '🔴', '🔴🔴']
    })
    st.table(risk_info)
    
    st.divider()
    
    st.subheader("📋 Toutes les Features du Modèle")
    features_df = pd.DataFrame({
        'N°': range(1, len(FEATURES) + 1),
        'Feature Name': FEATURES,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    st.dataframe(features_df, use_container_width=True, hide_index=True)

# ==================== PAGE 2: PRÉDICTION PATIENT ====================

elif menu == "🔮 Prédiction Patient":
    st.header("🔮 Prédire le Risque Dentaire")
    
    st.write("Entrez les informations du patient pour obtenir une prédiction de risque")
    
    st.divider()
    
    # Créer les inputs pour chaque feature
    col1, col2 = st.columns(2)
    
    patient_data = {}
    
    # Features avec leurs descriptions
    feature_descriptions = {
        'age': 'Âge du patient (5-85 ans)',
        'sexe': 'Sexe (0=Femme, 1=Homme)',
        'caries': 'Nombre de caries (0-8)',
        'tartre': 'Présence de tartre (0=Non, 1=Oui)',
        'gencives_saines': 'Gencives saines (0=Non, 1=Oui)',
        'parodontite': 'Parodontite (0=Non, 1=Oui)',
        'bruxisme': 'Bruxisme (0=Non, 1=Oui)',
        'diabete': 'Diabète (0=Non, 1=Oui)',
        'hypertension': 'Hypertension (0=Non, 1=Oui)',
        'tabagisme': 'Tabagisme (0=Non, 1=Oui)',
        'alcoolisme': 'Alcoolisme (0=Non, 1=Oui)',
        'brossage_quotidien': 'Brossage quotidien (0=Non, 1=Oui)',
        'fil_dentaire': 'Utilise fil dentaire (0=Non, 1=Oui)',
        'visite_annuelle': 'Visite annuelle (0=Non, 1=Oui)',
        'implants': 'Implants dentaires (0=Non, 1=Oui)',
        'couronnes': 'Couronnes dentaires (0=Non, 1=Oui)',
        'devitalisations': 'Nombre de dévitalisations (0-4)',
    }
    
    # Créer les inputs dynamiquement
    for i, feature in enumerate(FEATURES):
        col = col1 if i % 2 == 0 else col2
        
        desc = feature_descriptions.get(feature, feature)
        
        if feature in ['diabete', 'hypertension', 'tabagisme', 'alcoolisme', 
                      'tartre', 'gencives_saines', 'parodontite', 'bruxisme',
                      'brossage_quotidien', 'fil_dentaire', 'visite_annuelle',
                      'implants', 'couronnes', 'sexe']:
            # Binaires
            patient_data[feature] = col.selectbox(
                desc,
                [0, 1],
                key=feature
            )
        elif feature == 'age':
            patient_data[feature] = col.slider(
                desc,
                min_value=5,
                max_value=85,
                value=40,
                step=1,
                key=feature
            )
        elif feature == 'caries':
            patient_data[feature] = col.slider(
                desc,
                min_value=0,
                max_value=8,
                value=2,
                step=1,
                key=feature
            )
        elif feature == 'devitalisations':
            patient_data[feature] = col.slider(
                desc,
                min_value=0,
                max_value=4,
                value=0,
                step=1,
                key=feature
            )
        else:
            patient_data[feature] = col.number_input(
                desc,
                value=0,
                key=feature
            )
    
    st.divider()
    
    # Bouton prédiction
    if st.button("🎯 PRÉDIRE", use_container_width=True, type="primary"):
        
        # Préparer les données
        patient_df = pd.DataFrame([patient_data])
        
        # Normaliser
        patient_scaled = scaler.transform(patient_df)
        
        # Prédire
        prediction = model.predict(patient_scaled)[0]
        probabilities = model.predict_proba(patient_scaled)[0]
        
        st.divider()
        
        # Afficher prédiction en gros
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("🎯 Prédiction", f"Classe {prediction}")
        
        with col2:
            st.metric("📊 Niveau de Risque", CLASSES[prediction])
        
        with col3:
            confidence = np.max(probabilities)
            st.metric("💯 Confiance", f"{confidence:.2%}")
        
        st.divider()
        
        # Probabilités détaillées
        st.subheader("📊 Probabilités par classe")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Graphique
            fig = go.Figure(data=[
                go.Bar(
                    x=CLASSES,
                    y=probabilities,
                    marker_color=['#27ae60', '#f39c12', '#e74c3c', '#c0392b'],
                    text=[f'{p:.2%}' for p in probabilities],
                    textposition='auto',
                )
            ])
            fig.update_layout(
                title="Distribution des Probabilités",
                xaxis_title="Classe",
                yaxis_title="Probabilité"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Table
            proba_df = pd.DataFrame({
                'Classe': CLASSES,
                'Probabilité': [f'{p:.4f}' for p in probabilities],
                'Pourcentage': [f'{p:6.2%}' for p in probabilities]
            })
            st.dataframe(proba_df, use_container_width=True, hide_index=True)
        
        st.divider()
        
        # Recommandations
        st.subheader("💡 Recommandations")
        
        risk_level = prediction
        
        if risk_level == 0:
            st.success("""
            ✅ **Faible risque**
            - Continuer les bonnes habitudes
            - Visite annuelle recommandée
            - Brossage quotidien + fil dentaire
            """)
        elif risk_level == 1:
            st.warning("""
            ⚠️  **Risque modéré**
            - Consultation dentaire recommandée
            - Améliorer l'hygiène dentaire
            - Visites bi-annuelles conseillées
            """)
        elif risk_level == 2:
            st.error("""
            🔴 **Risque élevé**
            - Consultation dentaire urgente
            - Traitement recommandé
            - Suivi tous les 3-4 mois
            """)
        else:
            st.error("""
            🔴🔴 **Risque très élevé**
            - Intervention dentaire URGENTE
            - Suivi étroit nécessaire
            - Contact dentiste immédiatement
            """)

# ==================== PAGE 3: ANALYSE FEATURES ====================

elif menu == "📈 Analyse Features":
    st.header("📈 Analyse des Features")
    
    st.subheader("💎 Feature Importance")
    
    fi_df = pd.DataFrame({
        'Feature': FEATURES,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    # Graphique
    fig = px.bar(
        fi_df,
        x='Importance',
        y='Feature',
        orientation='h',
        color='Importance',
        color_continuous_scale='Viridis',
        title="Importance de chaque feature"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    st.subheader("📊 Tableau détaillé")
    st.dataframe(fi_df, use_container_width=True, hide_index=True)
    
    st.divider()
    
    st.subheader("🔍 Top Features pour prédictions")
    
    top_n = st.slider("Afficher top N features", 3, 17, 10)
    top_features = fi_df.head(top_n)
    
    st.info(f"""
    Les **{top_n} features les plus importantes** pour les prédictions:
    
    {', '.join(top_features['Feature'].head(top_n).tolist())}
    """)

# ==================== PAGE 4: BATCH PRÉDICTIONS ====================

elif menu == "📋 Batch Prédictions":
    st.header("📋 Prédictions en Batch")
    
    st.write("Importer un CSV avec patients et obtenir prédictions")
    
    # Option 1: Upload CSV
    uploaded_file = st.file_uploader("Télécharger CSV", type=['csv'])
    
    if uploaded_file:
        df_patients = pd.read_csv(uploaded_file)
        
        st.write(f"✅ {len(df_patients)} patients chargés")
        st.write("Aperçu:")
        st.dataframe(df_patients.head(), use_container_width=True)
        
        # Vérifier colonnes
        missing_features = [f for f in FEATURES if f not in df_patients.columns]
        
        if missing_features:
            st.error(f"❌ Features manquantes: {missing_features}")
        else:
            st.success("✅ Tous les features présents")
            
            # Prédire
            if st.button("🚀 Prédire tous les patients"):
                
                # Normaliser
                df_scaled = scaler.transform(df_patients[FEATURES])
                
                # Prédictions
                predictions = model.predict(df_scaled)
                probabilities = model.predict_proba(df_scaled)
                
                # Créer résultats
                results_df = pd.DataFrame({
                    'Prediction_Class': predictions,
                    'Risk_Level': [CLASSES[p] for p in predictions],
                    'Confidence': np.max(probabilities, axis=1),
                    **{f'Prob_Class_{i}': probabilities[:, i] for i in range(N_CLASSES)}
                })
                
                # Afficher résultats
                st.divider()
                st.subheader("📊 Résultats")
                st.dataframe(results_df, use_container_width=True)
                
                # Statistiques
                st.divider()
                st.subheader("📈 Statistiques")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total patients", len(results_df))
                
                with col2:
                    avg_confidence = results_df['Confidence'].mean()
                    st.metric("Confiance moyenne", f"{avg_confidence:.2%}")
                
                with col3:
                    # Patient à risque élevé
                    high_risk = (results_df['Prediction_Class'] >= 2).sum()
                    st.metric("À risque élevé", high_risk)
                
                # Distribution par classe
                st.divider()
                st.subheader("🎯 Distribution par classe")
                
                class_dist = results_df['Risk_Level'].value_counts()
                fig = px.pie(
                    values=class_dist.values,
                    names=class_dist.index,
                    title="Distribution des risques",
                    color_discrete_map={
                        'Faible risque (0)': '#27ae60',
                        'Modéré (1)': '#f39c12',
                        'Élevé (2)': '#e74c3c',
                        'Très élevé (3)': '#c0392b'
                    }
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Télécharger résultats
                st.divider()
                csv = results_df.to_csv(index=False)
                st.download_button(
                    label="📥 Télécharger résultats (CSV)",
                    data=csv,
                    file_name="predictions.csv",
                    mime="text/csv"
                )
    
    else:
        # Template CSV
        st.info("📋 Ou créer un CSV exemple avec ces colonnes:")
        
        template_df = pd.DataFrame({
            feature: [0, 25, 50] for feature in FEATURES[:6]
        })
        template_df['age'] = [25, 45, 65]
        
        st.dataframe(template_df, use_container_width=True)
        
        csv_template = template_df.to_csv(index=False)
        st.download_button(
            label="📥 Télécharger template CSV",
            data=csv_template,
            file_name="template_patients.csv",
            mime="text/csv"
        )

# ==================== FOOTER ====================

st.divider()
st.markdown("""
---
**Dashboard ML Dentaire v1.0**  
Modèle: XGBoost Classifier  
Features: {} | Classes: {}
""".format(len(FEATURES), N_CLASSES))

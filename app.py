from __future__ import annotations

import pandas as pd
import streamlit as st

from src.analyzer import attention_flags, load_data, summarize_user, wellbeing_priority_score
from src.privacy import privacy_notice
from src.recommendations import generate_recommendations

st.set_page_config(page_title="IA Santé menstruelle", page_icon="🌙", layout="wide")

st.title("🌙 IA pour la santé menstruelle")
st.caption("Prototype inclusif, local et respectueux des données — sans diagnostic médical.")

st.info(privacy_notice())
st.warning("Ce prototype ne remplace jamais un avis médical. En cas de douleur intense, saignement inhabituel, malaise ou inquiétude, consultez un·e professionnel·le de santé.")

uploaded_file = st.file_uploader("Importer un CSV personnel ou utiliser les données fictives", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=["date"])
else:
    df = load_data()

df = wellbeing_priority_score(df)
users = sorted(df["user_id"].unique())
selected_user = st.sidebar.selectbox("Choisir un profil local", users)
user_df = df[df["user_id"] == selected_user].copy()

summary = summarize_user(df, selected_user)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Durée moyenne du cycle", f"{summary['cycle_length_mean']} jours")
col2.metric("Douleur moyenne", f"{summary['pain_mean']} / 10")
col3.metric("Stress moyen", f"{summary['stress_mean']} / 10")
col4.metric("Sommeil moyen", f"{summary['sleep_mean']} h")

st.subheader("Tendance du score de priorité bien-être")
st.line_chart(user_df.set_index("date")[["wellbeing_priority_score", "pain_level", "stress_level"]])

st.subheader("Journal des entrées")
show_cols = ["date", "cycle_day", "cycle_length", "flow_level", "pain_level", "mood", "sleep_hours", "stress_level", "wellbeing_priority_score", "notes"]
st.dataframe(user_df[show_cols], use_container_width=True)

st.subheader("Lecture douce et recommandations")
latest = user_df.sort_values("date").iloc[-1]
flags = attention_flags(latest)

if flags:
    st.error("Signaux d’attention détectés : " + ", ".join(flags))
else:
    st.success("Aucun signal d’attention majeur dans la dernière entrée.")

for tip in generate_recommendations(latest.to_dict()):
    st.write("• " + tip)

st.subheader("Ajouter une entrée manuellement")
with st.form("entry_form"):
    cycle_length = st.number_input("Durée estimée du cycle", min_value=10, max_value=70, value=28)
    flow_level = st.selectbox("Flux", ["light", "medium", "heavy"])
    pain_level = st.slider("Douleur", 0, 10, 4)
    mood = st.selectbox("Humeur", ["good", "calm", "tired", "anxious", "low", "better"])
    sleep_hours = st.slider("Sommeil", 0.0, 12.0, 7.0, step=0.5)
    stress_level = st.slider("Stress", 0, 10, 4)
    notes = st.text_area("Notes locales")
    submitted = st.form_submit_button("Analyser cette entrée")

if submitted:
    new_row = {
        "cycle_length": cycle_length,
        "flow_level": flow_level,
        "pain_level": pain_level,
        "mood": mood,
        "sleep_hours": sleep_hours,
        "stress_level": stress_level,
    }
    st.write("### Recommandations pour cette entrée")
    for tip in generate_recommendations(new_row):
        st.write("• " + tip)
    st.caption("Note locale : " + notes if notes else "Aucune note ajoutée.")

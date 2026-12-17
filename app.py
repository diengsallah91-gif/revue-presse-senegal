
import streamlit as st

st.set_page_config(
    page_title="Revue de presse Sénégal",
    page_icon="🇸🇳",
    layout="centered"
)

st.title("🇸🇳 Revue de presse Sénégal")
st.subheader("L'actualité sénégalaise avec une touche d'humour !")

langue = st.selectbox(
    "Choisis ta langue",
    ["Français", "Wolof"]
)

st.write("Bienvenue dans notre média intelligent !")

st.info("Notre IA arrive bientôt pour résumer l'actualité du Sénégal.")

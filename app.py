
import streamlit as st

st.set_page_config(
    page_title="Afromind Presse",
    page_icon="🇸🇳",
    layout="centered"
)

st.title("🇸🇳 AFROMIND PRESSE")
st.subheader("L'actualité sénégalaise autrement !")

st.write(
    "Votre revue de presse intelligente, "
    "en français et en wolof."
)

langue = st.selectbox(
    "🌍 Choisissez votre langue",
    ["Français", "Wolof"]
)

ton = st.selectbox(
    "🎭 Choisissez le style",
    ["Sérieux", "Humoristique", "Les deux"]
)

format_video = st.selectbox(
    "📱 Format de publication",
    ["TikTok", "YouTube", "Facebook", "Audio"]
)

st.divider()

st.subheader("📰 Votre revue de presse")

sujet = st.text_area(
    "Entrez les actualités à résumer ici :",
    placeholder="Collez vos informations ici..."
)

if st.button("🚀 Préparer ma revue de presse"):
    if sujet.strip():
        st.success("Informations reçues !")
        st.write("Langue :", langue)
        st.write("Style :", ton)
        st.write("Format :", format_video)
        st.write("Actualités :", sujet)
        st.info(
            "Prochaine étape : connecter notre "
            "intelligence artificielle pour générer "
            "la revue de presse."
        )
    else:
        st.warning("Veuillez ajouter des actualités.")

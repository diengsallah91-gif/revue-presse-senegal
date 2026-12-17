
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="AFROMIND PRESSE",
    page_icon="🇸🇳",
    layout="centered"
)

st.title("🇸🇳 AFROMIND PRESSE")
st.subheader("L'actualité sénégalaise autrement !")

st.write(
    "Votre revue de presse intelligente, "
    "en français et en wolof."
)

# CHOIX DE LA LANGUE
langue = st.selectbox(
    "🌍 Choisissez votre langue",
    ["Français", "Wolof", "Français + Wolof"]
)

# CHOIX DU STYLE
ton = st.selectbox(
    "🎭 Choisissez le style",
    ["Sérieux", "Humoristique", "Les deux"]
)

# CHOIX DU FORMAT
format_video = st.selectbox(
    "📱 Format de publication",
    ["TikTok", "YouTube", "Facebook", "Audio"]
)

st.divider()

st.subheader("📰 Votre revue de presse")

sujet = st.text_area(
    "Collez les actualités à résumer ici :",
    placeholder="Ajoutez ici les informations du jour..."
)

if st.button("🚀 Préparer ma revue de presse"):

    if not sujet.strip():
        st.warning("Veuillez ajouter des actualités.")

    else:
        try:
            client = OpenAI(
                api_key=st.secrets["OPENAI_API_KEY"]
            )

            # LANGUE
            if langue == "Français":
                langue_prompt = (
                    "Rédige uniquement en français naturel et correct."
                )

            elif langue == "Wolof":
                langue_prompt = (
                    "Rédige uniquement en wolof sénégalais naturel, "
                    "fluide et compréhensible."
                )

            else:
                langue_prompt = (
                    "Produis deux versions complètes et distinctes : "
                    "d'abord en français, ensuite en wolof sénégalais "
                    "naturel. Ne mélange pas les deux langues."
                )

            # STYLE
            if ton == "Sérieux":
                ton_prompt = (
                    "Adopte un ton journalistique sérieux et professionnel."
                )

            elif ton == "Humoristique":
                ton_prompt = (
                    "Adopte un ton drôle, avec de l'humour sénégalais, "
                    "des expressions populaires et de l'esprit, "
                    "sans déformer les faits."
                )

            else:
                ton_prompt = (
                    "Mélange information journalistique sérieuse "
                    "et humour sénégalais intelligent."
                )

            # CONSIGNE GÉNÉRALE
            consigne = f"""
Tu es le journaliste principal de AFROMIND PRESSE,
une revue de presse consacrée au Sénégal et à l'Afrique.

LANGUE :
{langue_prompt}

STYLE :
{ton_prompt}

FORMAT :
{format_video}

ACTUALITÉS FOURNIES :
{sujet}

CONSIGNES :
- Propose un titre accrocheur.
- Présente les informations clairement.
- Prépare une introduction et une conclusion.
- Adapte la longueur au format choisi.
- Pour TikTok, privilégie un texte dynamique et court.
- Pour YouTube, développe davantage.
- Pour Facebook, fais un texte facile à partager.
- Pour Audio, écris un texte agréable à lire à voix haute.
- Ne fabrique aucun fait, chiffre ou citation.
- Ne présente pas une information non vérifiée comme certaine.
- Si une information manque, signale-le.
- Termine par une phrase qui invite le public à réagir.

Identité : AFROMIND PRESSE.
Ton : vivant, professionnel et proche du public sénégalais.
"""

            with st.spinner(
                "🤖 AFROMIND PRESSE prépare votre revue..."
            ):
                reponse = client.responses.create(
                    model="gpt-6-luna",
                    input=consigne
                )

            st.success("Votre revue de presse est prête !")

            st.subheader("🎙️ Résultat AFROMIND PRESSE")
            st.write(reponse.output_text)

        except KeyError:
            st.error(
                "Clé API introuvable. Vérifiez les Secrets Streamlit."
            )

        except Exception as erreur:
            st.error(
                "Une erreur est survenue pendant la génération."
            )
            st.caption(str(erreur))

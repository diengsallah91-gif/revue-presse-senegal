
import streamlit as st
import feedparser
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

# SOURCES D'ACTUALITES
SOURCES = {
    "Dakaractu": "https://www.dakaractu.com/xml/syndication.rss",
    "Senego": "https://senego.com/feed",
    "SeneNews": "https://www.senenews.com/feed",
    "Leral": "https://www.leral.net/xml/syndication.rss"
}

st.subheader("📰 Actualités du Sénégal")

if "articles" not in st.session_state:
    st.session_state.articles = {}

if st.button("🔎 Rechercher l'actualité du jour"):

    articles = {}

    with st.spinner("Recherche des actualités en cours..."):

        for source, url in SOURCES.items():
            try:
                flux = feedparser.parse(url)

                for numero, article in enumerate(flux.entries[:5]):

                    titre = article.get(
                        "title",
                        "Titre indisponible"
                    )

                    resume = article.get(
                        "summary",
                        article.get("description", "")
                    )

                    lien = article.get("link", "")

                    date = article.get(
                        "published",
                        "Date non précisée"
                    )

                    identifiant = (
                        f"{source} | {numero} | {titre}"
                    )

                    articles[identifiant] = {
                        "source": source,
                        "titre": titre,
                        "resume": resume,
                        "lien": lien,
                        "date": date
                    }

            except Exception:
                st.warning(
                    f"Impossible de lire le flux {source}."
                )

    st.session_state.articles = articles

    if articles:
        st.success(
            f"{len(articles)} actualités récupérées !"
        )
    else:
        st.error(
            "Aucune actualité récupérée. "
            "Réessayez plus tard."
        )

# AFFICHAGE DES ARTICLES
articles = st.session_state.articles

if articles:

    st.write("### Choisissez les actualités à présenter")

    for identifiant, article in articles.items():

        with st.expander(
            f"{article['source']} — {article['titre']}"
        ):
            st.write(article["resume"])
            st.caption(article["date"])

            if article["lien"]:
                st.markdown(
                    f"[Lire l'article original]({article['lien']})"
                )

    selection = st.multiselect(
        "Sélectionnez les articles pour votre revue :",
        options=list(articles.keys()),
        format_func=lambda x: (
            articles[x]["source"]
            + " — "
            + articles[x]["titre"]
        )
    )

else:
    selection = []

st.divider()

# SAISIE MANUELLE
st.subheader("✍️ Ajouter vos propres actualités")

sujet = st.text_area(
    "Vous pouvez aussi coller des informations ici :",
    placeholder="Collez vos informations..."
)

# GENERATION DE LA REVUE
if st.button("🚀 Préparer ma revue de presse"):

    contenus = []

    for identifiant in selection:
        article = articles[identifiant]

        contenus.append(
            f"""
Source : {article['source']}
Titre : {article['titre']}
Date : {article['date']}
Résumé : {article['resume']}
Lien : {article['lien']}
"""
        )

    if sujet.strip():
        contenus.append(
            "Informations ajoutées manuellement :\n" + sujet
        )

    actualites = "\n\n".join(contenus)

    if not actualites.strip():
        st.warning(
            "Choisissez au moins un article ou ajoutez "
            "une actualité manuellement."
        )

    else:
        try:
            client = OpenAI(
                api_key=st.secrets["OPENAI_API_KEY"]
            )

            if langue == "Français":
                langue_prompt = (
                    "Rédige uniquement en français naturel."
                )

            elif langue == "Wolof":
                langue_prompt = (
                    "Rédige uniquement en wolof sénégalais naturel."
                )

            else:
                langue_prompt = (
                    "Produis deux versions distinctes : "
                    "une en français et une en wolof sénégalais."
                )

            if ton == "Sérieux":
                ton_prompt = (
                    "Adopte un ton journalistique sérieux."
                )

            elif ton == "Humoristique":
                ton_prompt = (
                    "Utilise un humour sénégalais intelligent "
                    "sans déformer les faits."
                )

            else:
                ton_prompt = (
                    "Mélange journalisme sérieux et humour "
                    "sénégalais intelligent."
                )

            consigne = f"""
Tu es le journaliste de AFROMIND PRESSE.

LANGUE :
{langue_prompt}

STYLE :
{ton_prompt}

FORMAT :
{format_video}

ACTUALITÉS RÉCUPÉRÉES :
{actualites}

CONSIGNES :
- Prépare une véritable revue de presse.
- Donne un titre accrocheur.
- Présente chaque information clairement.
- Respecte les sources et les liens fournis.
- Ne transforme pas une hypothèse en fait.
- Ne fabrique aucun chiffre, aucune citation.
- Signale les informations insuffisantes ou incertaines.
- Ne prétends pas avoir vérifié un article complet
  si seul son résumé est disponible.
- Pour TikTok, sois dynamique et concis.
- Pour YouTube, développe davantage.
- Pour Facebook, facilite le partage.
- Pour Audio, écris un texte agréable à écouter.
- Termine par une question au public.

Identité : AFROMIND PRESSE.
Public : Sénégal et Afrique.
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
                "Erreur pendant la génération de la revue."
            )
            st.caption(str(erreur))

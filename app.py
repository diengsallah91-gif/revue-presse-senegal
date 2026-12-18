
import streamlit as st
import feedparser
from openai import OpenAI
from datetime import datetime
from html import unescape

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AFROMIND PRESSE 🇸🇳",
    page_icon="🦁",
    layout="wide"
)

st.title("🇸🇳 AFROMIND PRESSE")
st.subheader("L'actualité sénégalaise racontée autrement 😂")
st.markdown(
    "Le sérieux du journaliste. La folie de Gaïndé. "
    "Les punchlines de Bouki."
)

# --------------------------------------------------
# SOURCES D'ACTUALITÉS
# --------------------------------------------------

SOURCES_RSS = {
    "Dakaractu": "https://www.dakaractu.com/xml/syndication.rss",
    "Senego": "https://senego.com/feed",
    "SeneNews": "https://www.senenews.com/feed",
    "Leral": "https://www.leral.net/xml/syndication.rss"
}

# --------------------------------------------------
# RÉCUPÉRATION DES ACTUALITÉS
# --------------------------------------------------

@st.cache_data(ttl=600)
def recuperer_actualites():
    actualites = []

    for nom_source, url in SOURCES_RSS.items():
        try:
            flux = feedparser.parse(url)

            for article in flux.entries[:8]:
                titre = unescape(
                    getattr(article, "title", "Sans titre")
                )

                resume = unescape(
                    getattr(article, "summary", "")
                )

                lien = getattr(article, "link", "")
                date = getattr(article, "published", "Date inconnue")

                if titre and lien:
                    actualites.append({
                        "source": nom_source,
                        "titre": titre,
                        "resume": resume,
                        "lien": lien,
                        "date": date
                    })

        except Exception:
            continue

    return actualites


# --------------------------------------------------
# CHOIX DE L'ÉMISSION
# --------------------------------------------------

st.header("🎬 Prépare ton émission")

langue = st.selectbox(
    "Langue de l'émission",
    ["Français", "Wolof", "Français + Wolof"]
)

ton = st.selectbox(
    "Ambiance",
    ["Sérieux", "Humoristique", "Les deux"]
)

format_emission = st.selectbox(
    "Format de publication",
    [
        "YouTube classique",
        "YouTube Shorts",
        "Instagram Reels",
        "TikTok",
        "Audio"
    ]
)

# --------------------------------------------------
# STYLE HUMORISTIQUE
# --------------------------------------------------

if ton == "Sérieux":

    ton_prompt = """
    L'émission est une véritable revue de presse professionnelle.
    Le journaliste présente les informations avec sérieux,
    précision et crédibilité.
    Gaïndé et Bouki interviennent avec modération.
    """

elif ton == "Humoristique":

    ton_prompt = """
    OBJECTIF : UNE ÉMISSION EXTRÊMEMENT DRÔLE,
    ORIGINALE ET MÉMORABLE.

    Le public doit rire naturellement, pas simplement sourire.

    LES PERSONNAGES :

    1. LE JOURNALISTE
    - Homme sénégalais, professionnel et crédible.
    - Il présente les faits avec sérieux.
    - Il essaie de garder son calme face aux deux animaux.
    - Il recadre parfois Gaïndé et Bouki.

    2. GAÏNDÉ, LE LION
    - Voix masculine.
    - Très fier, arrogant, mais attachant.
    - Se prend pour le plus intelligent du Sénégal.
    - A toujours une explication, même quand il a tort.
    - Utilise des comparaisons inattendues et absurdes.
    - N'aime jamais perdre un débat.

    3. BOUKI, LA HYÈNE
    - Voix féminine.
    - Très intelligente, malicieuse et provocatrice.
    - Possède un humour piquant.
    - Détecte immédiatement les contradictions de Gaïndé.
    - Le taquine avec des répliques surprenantes.
    - Peut retourner une phrase contre lui en une seconde.

    RÈGLES POUR FAIRE VRAIMENT RIRE :

    - Utilise un humour sénégalais naturel et intelligent.
    - Inspire-toi de la vie quotidienne au Sénégal :
      transports, marchés, familles, quartiers, football,
      cérémonies, habitudes et situations familières.
    - Utilise des expressions wolof pertinentes quand elles
      correspondent à la langue choisie.
    - Crée des jeux de mots, des ironies, des surprises
      et des punchlines originales.
    - Construis les blagues avec une situation, une attente
      et une chute inattendue.
    - Fais évoluer les disputes entre Gaïndé et Bouki.
    - Utilise parfois des rappels comiques de leurs échanges précédents.
    - Évite les blagues prévisibles, répétitives et génériques.
    - Ne transforme pas chaque phrase en blague.
    - Les dialogues doivent sembler spontanés et vivants.
    - Ne fais jamais parler les trois personnages de la même façon.

    IMPORTANT :
    Chaque actualité légère doit contenir plusieurs échanges
    comiques de qualité entre Gaïndé et Bouki, selon la durée.
    Les répliques doivent être courtes, percutantes et mémorables.

    RESPECT DE L'INFORMATION :
    - Ne fabrique jamais de faits pour faire rire.
    - Ne prête pas de fausses déclarations à des personnes réelles.
    - Ne ridiculise jamais les victimes d'accidents, de violences,
      de catastrophes ou de drames.
    - Pour les sujets sensibles, garde un ton respectueux.
    - L'humour peut intervenir dans les transitions,
      mais jamais aux dépens des victimes.

    Ne te contente pas d'annoncer que les personnages sont drôles.
    ÉCRIS DES DIALOGUES QUI FONT EFFECTIVEMENT RIRE.
    """

else:

    ton_prompt = """
    MÉLANGE DE JOURNALISME SÉRIEUX ET DE COMÉDIE SÉNÉGALAISE.

    Le journaliste reste professionnel et crédible.
    Gaïndé et Bouki apportent un humour très original.
    Ils se taquinent, se contredisent et improvisent
    des réparties intelligentes.

    Les informations importantes sont expliquées clairement.
    Les moments comiques sont bien placés et naturels.
    Les faits restent toujours exacts.
    Les sujets tragiques sont traités avec respect.
    """

# --------------------------------------------------
# FORMAT ET DURÉE
# --------------------------------------------------

if format_emission == "YouTube classique":
    duree = """
    Prépare une émission longue de 8 à 15 minutes.
    Développe les sujets, explique le contexte,
    les conséquences et les réactions connues.
    Prévois une introduction, des transitions et une conclusion.
    """

elif format_emission == "YouTube Shorts":
    duree = """
    Prépare une vidéo verticale de 30 à 60 secondes.
    Accroche immédiate, rythme rapide et chute mémorable.
    """

elif format_emission == "Instagram Reels":
    duree = """
    Prépare une vidéo verticale de 30 à 90 secondes.
    Accroche forte, rythme dynamique et conclusion percutante.
    """

elif format_emission == "TikTok":
    duree = """
    Prépare une vidéo de 30 à 90 secondes.
    Commence par une phrase qui capte immédiatement l'attention.
    Dialogues rapides, humour naturel et fin mémorable.
    """

else:
    duree = """
    Prépare une émission audio agréable à écouter.
    Décris les changements de voix, les pauses,
    les réactions et les ambiances sonores.
    """

# --------------------------------------------------
# ACTUALITÉS AUTOMATIQUES
# --------------------------------------------------

st.header("📰 Actualités du Sénégal")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 Actualiser les actualités"):
        recuperer_actualites.clear()
        st.rerun()

with col2:
    st.caption("Les flux sont actualisés automatiquement toutes les 10 minutes.")

actualites = recuperer_actualites()

articles_selectionnes = []

if actualites:

    options = [
        f"{a['source']} — {a['titre']}"
        for a in actualites
    ]

    choix = st.multiselect(
        "Choisis les actualités à traiter :",
        options,
        default=[]
    )

    for option in choix:
        index = options.index(option)
        articles_selectionnes.append(actualites[index])

    with st.expander("Consulter les actualités disponibles"):
        for article in actualites:
            st.markdown(f"**{article['titre']}**")
            st.caption(
                f"{article['source']} | {article['date']}"
            )
            if article["resume"]:
                st.write(article["resume"])
            st.markdown(f"[Lire l'article original]({article['lien']})")
            st.divider()

else:
    st.warning(
        "Impossible de récupérer les flux RSS pour le moment. "
        "Tu peux quand même saisir une actualité manuellement."
    )

# --------------------------------------------------
# AJOUT MANUEL
# --------------------------------------------------

st.header("✍️ Ajouter une actualité manuellement")

texte_manuel = st.text_area(
    "Colle ici un article, un résumé ou des informations :",
    height=180,
    placeholder="Colle ton actualité ici..."
)

# --------------------------------------------------
# CONSTRUCTION DU CONTENU
# --------------------------------------------------

contenus = []

for article in articles_selectionnes:
    contenus.append(
        f"""
        SOURCE : {article['source']}
        TITRE : {article['titre']}
        RÉSUMÉ DISPONIBLE : {article['resume']}
        DATE : {article['date']}
        LIEN : {article['lien']}
        """
    )

if texte_manuel.strip():
    contenus.append(
        "ACTUALITÉ AJOUTÉE MANUELLEMENT :\n" + texte_manuel
    )

# --------------------------------------------------
# GÉNÉRATION DE LA REVUE DE PRESSE
# --------------------------------------------------

st.divider()
st.header("🎙️ Générer la revue de presse")

if st.button("🚀 GÉNÉRER MON ÉMISSION", type="primary"):

    if not contenus:
        st.error("Sélectionne au moins une actualité ou ajoute un texte.")
        st.stop()

    try:
        cle_api = st.secrets["OPENAI_API_KEY"]

        client = OpenAI(api_key=cle_api)

        actualites_text = "\n\n".join(contenus)

        if langue == "Français":
            consigne_langue = """
            Rédige toute l'émission en français naturel,
            avec des expressions sénégalaises quand elles sont pertinentes.
            """

        elif langue == "Wolof":
            consigne_langue = """
            Rédige toute l'émission en wolof naturel du Sénégal.
            Évite les traductions mot à mot depuis le français.
            Utilise un wolof vivant et compréhensible.
            Si une expression te semble incertaine,
            préfère une formulation simple et correcte.
            """

        else:
            consigne_langue = """
            Produis deux versions distinctes et complètes :
            VERSION 1 : en français.
            VERSION 2 : en wolof naturel du Sénégal.

            Ne mélange pas les deux langues dans une même version.
            Les deux versions doivent conserver les mêmes faits,
            la même structure et le même esprit humoristique.
            """

        consigne = f"""
        Tu es l'équipe éditoriale d'AFROMIND PRESSE,
        une émission originale consacrée à l'actualité du Sénégal
        et de l'Afrique.

        LANGUE :
        {consigne_langue}

        AMBIANCE :
        {ton_prompt}

        FORMAT :
        {format_emission}

        DURÉE ET STRUCTURE :
        {duree}

        PERSONNAGES :
        - JOURNALISTE : présentateur professionnel.
        - GAÏNDÉ : lion masculin, fier et drôle.
        - BOUKI : hyène féminine, maligne et provocatrice.

        CONSIGNES ÉDITORIALES :

        1. Commence par une introduction originale.
        2. Présente les actualités avec leurs sources.
        3. Explique les faits et leur contexte.
        4. Fais intervenir les personnages naturellement.
        5. Ajoute des transitions entre les sujets.
        6. Termine par une conclusion mémorable.
        7. Donne un titre accrocheur à l'émission.

        RÈGLES ABSOLUES :
        - N'invente aucun fait, chiffre, nom ou citation.
        - Distingue les faits confirmés des informations incertaines.
        - Si le résumé est incomplet, dis-le clairement.
        - Ne prétends pas avoir lu l'article complet si seul son résumé
          est fourni.
        - Ne présente pas une rumeur comme une vérité.
        - Ne ridiculise pas les victimes ou les personnes vulnérables.
        - Ne répète pas les mêmes blagues.
        - Écris le nom du personnage avant chaque réplique.
        - Fais des dialogues vivants, pas une simple succession
          de monologues.

        ACTUALITÉS À TRAITER :

        {actualites_text}

        Maintenant, écris une émission complète, structurée,
        originale et adaptée au format demandé.
        """

        with st.spinner(
            "Gaïndé et Bouki préparent leurs meilleures punchlines... 😂"
        ):

            reponse = client.responses.create(
                model="gpt-6-luna",
                input=consigne,
                max_output_tokens=8000
            )

        resultat = reponse.output_text

        st.success("AFROMIND PRESSE est prête ! 🎉")

        st.markdown("## 🎬 Ton émission")
        st.markdown(resultat)

        st.download_button(
            label="📥 Télécharger le script",
            data=resultat,
            file_name="afromind_presse.txt",
            mime="text/plain"
        )

    except KeyError:
        st.error(
            "La clé API est introuvable. "
            "Vérifie les Secrets de ton application Streamlit."
        )

    except Exception as erreur:
        st.error("Une erreur est survenue pendant la génération.")
        st.code(str(erreur))

# --------------------------------------------------
# PIED DE PAGE
# --------------------------------------------------

st.divider()

st.caption(
    "AFROMIND PRESSE 🇸🇳 — L'information avec du sérieux, "
    "du talent et une bonne dose d'humour."
)

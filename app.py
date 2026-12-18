
import streamlit as st
import feedparser
from openai import OpenAI
from html import unescape

# ==================================================
# AFROMIND TV - VERSION 2
# REVUE DE PRESSE + DEBRIEFING FOOT
# ==================================================

st.set_page_config(
    page_title="AFROMIND TV",
    page_icon="🇸🇳",
    layout="wide"
)

# ==================================================
# MEMOIRE DE SESSION
# ==================================================

if "script_editor" not in st.session_state:
    st.session_state.script_editor = ""

if "script_generated" not in st.session_state:
    st.session_state.script_generated = False

if "last_emission" not in st.session_state:
    st.session_state.last_emission = ""

# ==================================================
# IDENTITE VISUELLE
# ==================================================

st.title("🇸🇳 AFROMIND TV")
st.subheader("L'information, le football et l'humour à la sénégalaise 😂")

st.markdown("""
Bienvenue dans ta télévision intelligente.

**Tu diriges la rédaction. L'IA écrit avec toi.
Gaïndé et Bouki n'ont qu'à bien se tenir !**
""")

st.divider()

# ==================================================
# CONFIGURATION OPENAI
# ==================================================

def obtenir_client():
    return OpenAI(api_key=st.secrets["OPENAI_API_KEY"])


def appeler_ia(client, prompt, max_tokens=8000):
    response = client.responses.create(
        model="gpt-6-luna",
        input=prompt,
        max_output_tokens=max_tokens
    )
    return response.output_text


# ==================================================
# PERSONNAGES
# ==================================================

personnages = """
PERSONNAGES PRINCIPAUX :

LE JOURNALISTE :
- Homme sénégalais.
- Professionnel, intelligent et crédible.
- Il garde son sérieux même quand les deux animaux
  commencent leurs disputes.
- Il présente les informations et recadre les débats.

GAÏNDE :
- Lion masculin.
- Fier, arrogant, attachant et très sûr de lui.
- Se prend pour le plus intelligent du plateau.
- Aime donner son avis même quand personne ne le demande.
- Utilise des comparaisons absurdes et des réparties inattendues.

BOUKI :
- Hyène féminine.
- Très intelligente, malicieuse et provocatrice.
- Possède un humour piquant.
- Détecte les contradictions de Gaïndé.
- Le remet à sa place avec des punchlines originales.

DYNAMIQUE :
- Les trois personnages ont des personnalités différentes.
- Ils se répondent naturellement.
- Les échanges doivent être vivants et spontanés.
- Gaïndé et Bouki peuvent se chamailler.
- Le journaliste doit pouvoir les interrompre.
- Ne transforme pas l'émission en simple succession de blagues.
"""

# ==================================================
# STYLE HUMORISTIQUE
# ==================================================

def construire_humour(ton):

    if ton == "Sérieux":
        return """
        Ton journalistique professionnel.
        Humour très limité.
        Priorité aux informations et à la précision.
        """

    if ton == "Humoristique":
        return """
        OBJECTIF : UN HUMOUR SÉNÉGALAIS EXCEPTIONNEL.

        Il faut faire rire avec intelligence et originalité.

        - Situations de la vie quotidienne sénégalaise.
        - Références culturelles naturelles.
        - Expressions wolof pertinentes.
        - Jeux de mots intelligents.
        - Ironie, autodérision et surprises.
        - Répliques courtes avec des chutes inattendues.
        - Disputes amusantes entre Gaïndé et Bouki.
        - Humour jamais répétitif.

        Évite les blagues génériques et prévisibles.

        Chaque punchline doit avoir une vraie raison d'exister.
        Inspire-toi du sujet traité au lieu de raconter
        des blagues sans rapport avec l'actualité.

        Ne ridiculise jamais les victimes de drames.
        N'invente jamais de faits pour faire rire.
        """

    return """
    JOURNALISME ET COMÉDIE SÉNÉGALAISE.

    Le journaliste reste sérieux et crédible.
    Gaïndé et Bouki apportent un humour original.
    Les échanges sont naturels, intelligents et amusants.
    Les sujets sensibles sont traités avec respect.
    Les faits restent prioritaires.
    """


# ==================================================
# SOURCES RSS
# ==================================================

SOURCES_RSS = {
    "Dakaractu": "https://www.dakaractu.com/xml/syndication.rss",
    "Senego": "https://senego.com/feed",
    "SeneNews": "https://www.senenews.com/feed",
    "Leral": "https://www.leral.net/xml/syndication.rss"
}


@st.cache_data(ttl=600)
def recuperer_actualites():

    resultats = []

    for source, url in SOURCES_RSS.items():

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

                date = getattr(
                    article, "published", "Date inconnue"
                )

                if titre and lien:
                    resultats.append({
                        "source": source,
                        "titre": titre,
                        "resume": resume,
                        "lien": lien,
                        "date": date
                    })

        except Exception:
            continue

    return resultats


# ==================================================
# CHOIX DE L'EMISSION
# ==================================================

st.header("🎬 1. Choisir ton émission")

emission = st.selectbox(
    "Quelle émission souhaites-tu préparer ?",
    [
        "Revue de presse sénégalaise",
        "Débriefing football",
        "Revue de presse + Débriefing foot"
    ]
)

langue = st.selectbox(
    "Langue de présentation",
    [
        "Français",
        "Wolof",
        "Français + Wolof"
    ]
)

ton = st.selectbox(
    "Ambiance de l'émission",
    [
        "Humoristique",
        "Les deux",
        "Sérieux"
    ]
)

format_emission = st.selectbox(
    "Format de diffusion",
    [
        "YouTube classique",
        "YouTube Shorts",
        "Instagram Reels",
        "TikTok",
        "Audio"
    ]
)

# ==================================================
# DUREE
# ==================================================

durees = {
    "YouTube classique": """
    Émission longue de 8 à 15 minutes.
    Développe les sujets, les analyses et les échanges.
    """,

    "YouTube Shorts": """
    Vidéo verticale de 30 à 60 secondes.
    Accroche immédiate et rythme rapide.
    """,

    "Instagram Reels": """
    Vidéo verticale de 30 à 90 secondes.
    Accroche forte et conclusion mémorable.
    """,

    "TikTok": """
    Vidéo de 30 à 90 secondes.
    Rythme dynamique, humour et surprise.
    """,

    "Audio": """
    Émission audio avec dialogues naturels,
    changements de voix et indications sonores.
    """
}

# ==================================================
# ACTUALITES
# ==================================================

articles_selectionnes = []

if emission in [
    "Revue de presse sénégalaise",
    "Revue de presse + Débriefing foot"
]:

    st.divider()
    st.header("📰 2. Actualités de la presse")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Actualiser les actualités"):
            recuperer_actualites.clear()
            st.rerun()

    actualites = recuperer_actualites()

    if actualites:

        options = [
            f"{a['source']} — {a['titre']}"
            for a in actualites
        ]

        choix = st.multiselect(
            "Sélectionne les actualités à traiter",
            options
        )

        for option in choix:
            index = options.index(option)
            articles_selectionnes.append(actualites[index])

        with st.expander("Voir toutes les actualités disponibles"):

            for article in actualites:
                st.markdown(f"**{article['titre']}**")
                st.caption(
                    f"{article['source']} | {article['date']}"
                )

                if article["resume"]:
                    st.write(article["resume"])

                st.markdown(
                    f"[Lire l'article original]({article['lien']})"
                )

                st.divider()

    else:
        st.warning(
            "Les flux RSS sont momentanément indisponibles. "
            "Tu peux utiliser la zone de saisie manuelle."
        )

# ==================================================
# INFORMATIONS FOOTBALL
# ==================================================

if emission in [
    "Débriefing football",
    "Revue de presse + Débriefing foot"
]:

    st.divider()
    st.header("⚽ 3. Espace football")

    st.write(
        "Ajoute les matchs, résultats, statistiques, "
        "performances ou sujets footballistiques."
    )

    texte_foot = st.text_area(
        "Informations football",
        height=180,
        placeholder="""
Exemple :
Match : Sénégal contre ...
Résultat :
Buteurs :
Performances :
Décisions arbitrales :
Ton analyse :
        """,
        key="texte_foot"
    )

else:
    texte_foot = ""

# ==================================================
# AJOUT MANUEL D'ACTUALITES
# ==================================================

st.divider()
st.header("✍️ 4. Ajouter tes propres informations")

texte_manuel = st.text_area(
    "Colle ici un article, une information ou une analyse :",
    height=160,
    key="texte_manuel",
    placeholder="Ajoute tes informations ici..."
)

# ==================================================
# IDEES DU DIRECTEUR ARTISTIQUE
# ==================================================

st.divider()
st.header("🎭 5. Tes idées de scénariste")

consignes_personnelles = st.text_area(
    "Tes instructions pour les personnages",
    height=120,
    placeholder="""
Exemple :
- Gaïndé doit être très arrogant aujourd'hui.
- Bouki doit le provoquer davantage.
- Le journaliste doit les interrompre.
- Je veux une dispute mémorable sur le football.
    """,
    key="consignes_personnelles"
)

mes_punchlines = st.text_area(
    "🤣 Tes propres blagues et punchlines",
    height=120,
    placeholder="""
Écris ici tes idées.

Tu peux préciser :
GAÏNDÉ : ...
BOUKI : ...
JOURNALISTE : ...
    """,
    key="mes_punchlines"
)

# ==================================================
# CONSTRUCTION DES ACTUALITES
# ==================================================

def construire_contenu():

    contenus = []

    for article in articles_selectionnes:

        contenus.append(f"""
SOURCE : {article['source']}
TITRE : {article['titre']}
RÉSUMÉ : {article['resume']}
DATE : {article['date']}
LIEN : {article['lien']}
""")

    if texte_manuel.strip():
        contenus.append(
            "INFORMATIONS AJOUTÉES MANUELLEMENT :\n"
            + texte_manuel
        )

    if texte_foot.strip():
        contenus.append(
            "INFORMATIONS FOOTBALL :\n"
            + texte_foot
        )

    return "\n\n".join(contenus)


# ==================================================
# INSTRUCTIONS DE LANGUE
# ==================================================

def construire_langue():

    if langue == "Français":
        return """
        Écris en français naturel et vivant.
        Utilise des expressions sénégalaises pertinentes.
        """

    if langue == "Wolof":
        return """
        Écris en wolof naturel du Sénégal.
        Évite les traductions mot à mot.
        Privilégie un wolof vivant et compréhensible.
        """

    return """
    Produis deux versions complètes et distinctes :
    VERSION 1 : français.
    VERSION 2 : wolof naturel du Sénégal.

    Ne mélange pas les langues dans une même version.
    Conserve les mêmes faits et la même structure.
    """


# ==================================================
# GENERATION DU SCRIPT
# ==================================================

st.divider()
st.header("🚀 6. Générer ton émission")

if st.button(
    "🎬 GÉNÉRER MON ÉMISSION",
    type="primary",
    use_container_width=True
):

    contenu = construire_contenu()

    if not contenu.strip():
        st.error(
            "Ajoute au moins une actualité ou une information football."
        )

    else:

        try:
            client = obtenir_client()

            prompt = f"""
Tu es l'équipe de rédaction et de scénarisation
d'AFROMIND TV, une télévision internet sénégalaise.

ÉMISSION :
{emission}

LANGUE :
{construire_langue()}

FORMAT :
{format_emission}

DURÉE :
{durees[format_emission]}

TON :
{construire_humour(ton)}

PERSONNAGES :
{personnages}

CONSIGNES DU DIRECTEUR ARTISTIQUE :
{consignes_personnelles}

PUNCHLINES FOURNIES PAR LE DIRECTEUR ARTISTIQUE :
{mes_punchlines}

INFORMATIONS À TRAITER :
{contenu}

MISSION :

1. Trouve un titre original.
2. Prépare une introduction accrocheuse.
3. Présente les sujets de manière structurée.
4. Fais intervenir les personnages naturellement.
5. Prévois des transitions.
6. Termine par une conclusion mémorable.

Pour le football :
- Analyse uniquement les informations fournies.
- Ne fabrique aucun résultat ou statistique.
- Distingue les faits et les opinions.
- Autorise les désaccords humoristiques.

Pour la revue de presse :
- Respecte les sources.
- Ne transforme pas une hypothèse en fait.
- Ne prétends pas avoir lu les articles complets
  si seuls leurs résumés sont fournis.

RÈGLE PRIORITAIRE :
Les idées et punchlines du directeur artistique
doivent être intégrées fidèlement.
Ne les remplace pas par des blagues génériques.

Ne ridiculise jamais les victimes de drames.

Écris un véritable script de télévision,
avec le nom du personnage avant chaque réplique.
"""

            with st.spinner(
                "Le journaliste, Gaïndé et Bouki préparent l'émission... 😂"
            ):

                resultat = appeler_ia(client, prompt)

            st.session_state.script_editor = resultat
            st.session_state.script_generated = True
            st.session_state.last_emission = emission

            st.success("Ton émission a été générée !")

        except KeyError:
            st.error(
                "Clé API introuvable. Vérifie les Secrets Streamlit."
            )

        except Exception as erreur:
            st.error("Erreur pendant la génération.")
            st.code(str(erreur))


# ==================================================
# ATELIER DE MODIFICATION DES DIALOGUES
# ==================================================

if st.session_state.script_generated:

    st.divider()
    st.header("✍️ 7. ATELIER DES DIALOGUES AFROMIND")

    st.success(
        "Tu peux modifier librement le script ci-dessous."
    )

    script_modifie = st.text_area(
        "Ton script : modifie les dialogues directement ici",
        height=600,
        key="script_editor"
    )

    st.caption(
        "Tout ce que tu modifies dans cette zone devient "
        "ta version de travail."
    )

    st.subheader("🔒 Répliques à conserver absolument")

    lignes_verrouillees = st.text_area(
        "Colle ici les répliques que l'IA ne doit jamais modifier",
        height=120,
        key="lignes_verrouillees",
        placeholder="""
GAÏNDÉ : [ta réplique préférée]
BOUKI : [ta punchline]

L'IA devra les conserver mot pour mot.
        """
    )

    st.subheader("🤖 Demander une amélioration à l'IA")

    demande_amelioration = st.text_area(
        "Que veux-tu améliorer ?",
        height=100,
        key="demande_amelioration",
        placeholder="""
Exemple :
Rends le dialogue entre Gaïndé et Bouki
beaucoup plus drôle.
Ne touche pas à mes meilleures répliques.
        """
    )

    if st.button(
        "🤣 AMÉLIORER AVEC L'IA",
        use_container_width=True
    ):

        if not script_modifie.strip():
            st.error("Le script est vide.")

        elif not demande_amelioration.strip():
            st.warning(
                "Explique d'abord ce que tu veux améliorer."
            )

        else:

            try:
                client = obtenir_client()

                prompt_revision = f"""
Tu es le scénariste principal d'AFROMIND TV.

Le directeur artistique a déjà modifié le script.
Tu dois respecter son travail.

SCRIPT ACTUEL :
{script_modifie}

RÉPLIQUES STRICTEMENT VERROUILLÉES :
{lignes_verrouillees}

DEMANDE DU DIRECTEUR ARTISTIQUE :
{demande_amelioration}

RÈGLES :

1. Améliore le script selon la demande.
2. Conserve les faits et les informations.
3. Conserve mot pour mot chaque réplique verrouillée.
4. Ne supprime aucune idée personnelle pertinente.
5. Ne réécris pas tout si cela n'est pas nécessaire.
6. Renforce les dialogues et les punchlines.
7. Garde les personnalités des trois personnages.
8. N'invente aucune information réelle.
9. Respecte la langue et le format de l'émission.

Retourne uniquement le script complet révisé.
"""

                with st.spinner(
                    "L'IA retravaille ton scénario... 😂"
                ):

                    nouvelle_version = appeler_ia(
                        client,
                        prompt_revision
                    )

                st.session_state.script_editor = nouvelle_version

                st.success(
                    "Nouvelle version prête ! Vérifie tes répliques."
                )

                st.rerun()

            except Exception as erreur:
                st.error("Impossible d'améliorer le script.")
                st.code(str(erreur))

    st.divider()

    st.subheader("📥 Exporter ton travail")

    st.download_button(
        "Télécharger le script final",
        data=st.session_state.script_editor,
        file_name="afromind_tv_script.txt",
        mime="text/plain",
        use_container_width=True
    )

    if st.button(
        "🗑️ Commencer une nouvelle émission",
        use_container_width=True
    ):

        st.session_state.script_editor = ""
        st.session_state.script_generated = False
        st.session_state.last_emission = ""

        st.rerun()


# ==================================================
# FIN
# ==================================================

st.divider()

st.markdown("""
### 🇸🇳 AFROMIND TV

**Une télévision. Plusieurs émissions. Une seule ambition :
raconter le Sénégal et le monde autrement.**

Le directeur artistique garde toujours le dernier mot. 😂
""")

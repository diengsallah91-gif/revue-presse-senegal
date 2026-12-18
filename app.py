
import streamlit as st
import feedparser
from openai import OpenAI
from datetime import datetime

# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AFROMIND TV",
    page_icon="📺",
    layout="wide"
)

MODEL = "gpt-6-luna"

SOURCES_RSS = {
    "Dakaractu": "https://www.dakaractu.com/xml/syndication.rss",
    "Senego": "https://senego.com/feed",
    "SeneNews": "https://www.senenews.com/feed",
    "Leral": "https://www.leral.net/xml/syndication.rss"
}

# =====================================================
# INITIALISATION DE LA SESSION
# =====================================================

defaults = {
    "script_editor": "",
    "script_generated": False,
    "last_emission": "",
    "generation_error": "",
    "success_message": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# CLIENT OPENAI
# =====================================================

def get_client():
    if "OPENAI_API_KEY" not in st.secrets:
        raise ValueError(
            "La clé OPENAI_API_KEY est absente des Secrets Streamlit."
        )

    return OpenAI(api_key=st.secrets["OPENAI_API_KEY"])


def ask_ai(prompt):
    client = get_client()

    response = client.responses.create(
        model=MODEL,
        input=prompt,
        max_output_tokens=8000
    )

    result = response.output_text

    if not result:
        raise ValueError("L'IA n'a retourné aucun texte.")

    return result.strip()


# =====================================================
# ACTUALITÉS RSS
# =====================================================

@st.cache_data(ttl=600)
def get_news():
    articles = []

    for source, url in SOURCES_RSS.items():
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries[:8]:
                title = entry.get("title", "")
                summary = entry.get("summary", "")
                link = entry.get("link", "")

                if title:
                    articles.append({
                        "source": source,
                        "title": title,
                        "summary": summary,
                        "link": link
                    })

        except Exception:
            continue

    return articles


def format_news(articles):
    if not articles:
        return "Aucune actualité RSS récupérée."

    result = []

    for article in articles:
        result.append(
            f"SOURCE : {article['source']}\n"
            f"TITRE : {article['title']}\n"
            f"RÉSUMÉ : {article['summary']}\n"
            f"Lien : {article['link']}\n"
        )

    return "\n".join(result)


# =====================================================
# DIRECTION ARTISTIQUE AFROMIND
# =====================================================

HUMOR_GUIDE = """
Tu es le scénariste principal d'AFROMIND TV.

Ton objectif : créer un humour sénégalais et africain
extrêmement original, naturel, surprenant et mémorable.

L'humour doit être :
- Très drôle, avec des punchlines inattendues.
- Inspiré de la vie quotidienne au Sénégal.
- Riche en expressions et références locales pertinentes.
- Intelligent, piquant, absurde et plein de répartie.
- Naturel, jamais artificiel ni forcé.
- Compréhensible par le public sénégalais et africain.

Évite les blagues génériques, les répétitions et les clichés.
Ne transforme pas chaque phrase en plaisanterie.
Laisse les moments sérieux respirer.

Ne te moque jamais des victimes de drames ou de catastrophes.
Ne présente jamais une information inventée comme un fait réel.

LES PERSONNAGES :

1. LE JOURNALISTE
Présentateur professionnel, calme, sérieux et crédible.
Il essaie de garder le contrôle de l'émission.

2. GAÏNDÉ
Lion mâle, fier, sûr de lui, parfois prétentieux.
Il adore faire des comparaisons absurdes et parler avec assurance.
Il peut se faire ridiculiser sans perdre son caractère.

3. BOUKI
Hyène femelle, intelligente, provocatrice et très rapide.
Elle possède des réparties redoutables.
Elle adore remettre Gaïndé à sa place.
Ses punchlines doivent surprendre.

IMPORTANT :
Gaïndé et Bouki doivent avoir une vraie personnalité.
Ils ne doivent pas simplement raconter des blagues.
Ils doivent se répondre, se couper, se provoquer et rebondir.
Chaque intervention doit faire avancer la scène.
"""


# =====================================================
# FONCTION DE GÉNÉRATION
# =====================================================

def generate_script_callback():

    st.session_state["generation_error"] = ""
    st.session_state["success_message"] = ""

    try:
        emission = st.session_state.get("emission", "")
        langue = st.session_state.get("langue", "")
        ton = st.session_state.get("ton", "")
        format_video = st.session_state.get("format_video", "")

        football = st.session_state.get("football_input", "")
        manuel = st.session_state.get("actualites_manuelles", "")
        direction = st.session_state.get("direction_artistique", "")
        punchlines = st.session_state.get("punchlines", "")

        articles = get_news()
        actualites_rss = format_news(articles)

        prompt = f"""
{HUMOR_GUIDE}

MISSION :
Écris une émission complète pour AFROMIND TV.

TYPE D'ÉMISSION :
{emission}

LANGUE :
{langue}

TON :
{ton}

FORMAT :
{format_video}

DATE :
{datetime.now().strftime("%d/%m/%Y")}

ACTUALITÉS RSS DISPONIBLES :
{actualites_rss}

INFORMATIONS FOURNIES MANUELLEMENT :
{manuel}

INFORMATIONS FOOTBALL :
{football}

INSTRUCTIONS DU DIRECTEUR ARTISTIQUE :
{direction}

RÉPLIQUES OU IDÉES FOURNIES :
{punchlines}

CONSIGNES :
1. Construis une émission cohérente avec une introduction et une conclusion.
2. Adapte la longueur au format choisi.
3. Pour YouTube classique, développe davantage les sujets et les échanges.
4. Pour Shorts, Reels et TikTok, privilégie un rythme rapide et des accroches fortes.
5. Pour Audio, écris un texte agréable à écouter.
6. Utilise des dialogues entre le journaliste, Gaïndé et Bouki.
7. Fais intervenir les personnages de façon naturelle.
8. Les informations d'actualité doivent rester fidèles aux sources.
9. N'invente aucun chiffre, citation ou événement.
10. Si une information manque, signale-le plutôt que de l'inventer.

Le résultat doit être un véritable script prêt à être présenté.
Ne donne pas d'explications sur ta méthode.
Commence directement par le titre de l'émission.
"""

        script = ask_ai(prompt)

        st.session_state["script_editor"] = script
        st.session_state["script_generated"] = True
        st.session_state["last_emission"] = emission
        st.session_state["success_message"] = (
            "Ton émission a été générée avec succès !"
        )

    except Exception as e:
        st.session_state["generation_error"] = str(e)


# =====================================================
# AMÉLIORATION DU SCRIPT
# =====================================================

def improve_script_callback():

    st.session_state["generation_error"] = ""
    st.session_state["success_message"] = ""

    try:
        original = st.session_state.get("script_editor", "")

        if not original.strip():
            raise ValueError("Génère d'abord un script.")

        instructions = st.session_state.get(
            "demande_amelioration", ""
        ).strip()

        locked_text = st.session_state.get(
            "lignes_verrouillees", ""
        ).strip()

        if not instructions:
            raise ValueError(
                "Écris d'abord ce que tu souhaites améliorer."
            )

        # Protection exacte des lignes verrouillées
        protected_script = original
        locked_pairs = []

        if locked_text:
            lines = [
                line.strip()
                for line in locked_text.splitlines()
                if line.strip()
            ]

            for index, line in enumerate(lines):
                if line not in protected_script:
                    raise ValueError(
                        "Cette ligne verrouillée est introuvable "
                        "dans le script. Vérifie qu'elle est copiée "
                        "exactement."
                    )

                token = f"[[AFROMIND_LOCKED_{index}]]"

                protected_script = protected_script.replace(
                    line, token
                )

                locked_pairs.append((token, line))

        prompt = f"""
{HUMOR_GUIDE}

Tu dois améliorer le script suivant.

DEMANDE DU DIRECTEUR ARTISTIQUE :
{instructions}

SCRIPT À AMÉLIORER :
{protected_script}

RÈGLES ABSOLUES :
- Améliore le rythme, les dialogues et les punchlines.
- Rends l'humour plus original et plus surprenant.
- Évite les répétitions.
- Conserve les informations importantes.
- Ne détruis pas la structure de l'émission.
- Ne supprime aucun marqueur [[AFROMIND_LOCKED_...]].
- Ne modifie jamais les marqueurs protégés.
- Retourne uniquement le script amélioré.
"""

        improved = ask_ai(prompt)

        # Vérification des marqueurs avant restauration
        for token, line in locked_pairs:
            if token not in improved:
                raise ValueError(
                    "L'IA n'a pas conservé un marqueur protégé. "
                    "Ton script original est conservé. "
                    "Réessaie l'amélioration."
                )

        # Restauration exacte des lignes
        for token, line in locked_pairs:
            improved = improved.replace(token, line)

        st.session_state["script_editor"] = improved
        st.session_state["success_message"] = (
            "Script amélioré ! Tes lignes verrouillées ont été conservées."
        )

    except Exception as e:
        st.session_state["generation_error"] = str(e)


# =====================================================
# NOUVELLE ÉMISSION
# =====================================================

def reset_script_callback():
    st.session_state["script_editor"] = ""
    st.session_state["script_generated"] = False
    st.session_state["last_emission"] = ""
    st.session_state["generation_error"] = ""
    st.session_state["success_message"] = ""


# =====================================================
# INTERFACE
# =====================================================

st.title("📺 AFROMIND TV")

st.subheader(
    "L'actualité sénégalaise autrement : "
    "information, football et humour."
)

st.markdown("---")

st.header("🎬 Préparer une émission")

col1, col2 = st.columns(2)

with col1:
    st.selectbox(
        "Type d'émission",
        [
            "Revue de presse sénégalaise",
            "Débriefing football",
            "Revue de presse + Débriefing foot"
        ],
        key="emission"
    )

    st.selectbox(
        "Langue",
        [
            "Français",
            "Wolof",
            "Français + Wolof"
        ],
        key="langue"
    )

with col2:
    st.selectbox(
        "Ton de l'émission",
        [
            "Humoristique",
            "Les deux",
            "Sérieux"
        ],
        key="ton"
    )

    st.selectbox(
        "Format de diffusion",
        [
            "YouTube classique",
            "YouTube Shorts",
            "Instagram Reels",
            "TikTok",
            "Audio"
        ],
        key="format_video"
    )

st.markdown("---")

st.header("⚽ Informations football")

st.text_area(
    "Matchs, résultats, transferts, équipes, joueurs...",
    key="football_input",
    height=120,
    placeholder="Exemple : Sénégal - Maroc, résultats, actualités..."
)

st.header("📰 Actualités supplémentaires")

st.text_area(
    "Ajoute ici des articles ou informations que tu souhaites utiliser.",
    key="actualites_manuelles",
    height=150
)

st.header("🎭 Direction artistique")

st.text_area(
    "Tes instructions pour cette émission",
    key="direction_artistique",
    height=100,
    placeholder="Exemple : plus de débats entre Gaïndé et Bouki..."
)

st.text_area(
    "Tes punchlines et idées personnelles",
    key="punchlines",
    height=100,
    placeholder="Ajoute ici tes meilleures idées..."
)

st.markdown("---")

st.header("🚀 Génération de l'émission")

st.button(
    "GÉNÉRER MON ÉMISSION",
    type="primary",
    use_container_width=True,
    on_click=generate_script_callback
)

# =====================================================
# MESSAGES
# =====================================================

if st.session_state.get("generation_error"):
    st.error(st.session_state["generation_error"])

if st.session_state.get("success_message"):
    st.success(st.session_state["success_message"])

# =====================================================
# ÉDITEUR DE SCRIPT
# =====================================================

st.markdown("---")
st.header("✍️ Studio de montage du script")

st.caption(
    "Tu peux modifier librement ton script directement dans cette zone."
)

# Les boutons sont placés AVANT le widget script_editor.
# Leurs callbacks s'exécutent avant sa création lors du rerun.

st.text_area(
    "Répliques à conserver absolument",
    key="lignes_verrouillees",
    height=100,
    placeholder="Colle ici les lignes exactes à protéger, une par ligne."
)

st.text_area(
    "Que veux-tu améliorer ?",
    key="demande_amelioration",
    height=100,
    placeholder=(
        "Exemple : rends Gaïndé et Bouki encore plus drôles, "
        "avec des punchlines sénégalaises inattendues."
    )
)

st.button(
    "😂 AMÉLIORER AVEC L'IA",
    use_container_width=True,
    on_click=improve_script_callback
)

st.button(
    "🆕 COMMENCER UNE NOUVELLE ÉMISSION",
    use_container_width=True,
    on_click=reset_script_callback
)

# Le widget est créé après les callbacks.
st.text_area(
    "SCRIPT DE TON ÉMISSION",
    key="script_editor",
    height=650
)

# =====================================================
# TÉLÉCHARGEMENT
# =====================================================

current_script = st.session_state.get("script_editor", "")

if current_script.strip():
    st.download_button(
        label="📥 TÉLÉCHARGER LE SCRIPT",
        data=current_script,
        file_name="AFROMIND_TV_script.txt",
        mime="text/plain",
        use_container_width=True
    )

st.markdown("---")

st.caption(
    "AFROMIND TV © 2026 — L'information avec une touche africaine."
)

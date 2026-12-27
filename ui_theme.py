import streamlit as st


def appliquer_theme_vert_nuit_or():
  st.markdown(
      """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #FEF3C7;
        }

        /* Barre haute sombre unifiée */
        header[data-testid="stHeader"] {
            background: rgba(3, 31, 27, 0.88) !important;
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(251, 191, 36, 0.18);
        }

        /* Fond vert nuit profond + trame dorée très subtile */
        .stApp {
            background-color: #031F1B;
            background-image:
                radial-gradient(rgba(251, 191, 36, 0.08) 1px, transparent 1px),
                linear-gradient(160deg, #031F1B 0%, #052923 55%, #021714 100%);
            background-size: 26px 26px, 100% 100%;
        }

        .block-container {
            max-width: 1140px !important;
            padding-top: 1.6rem !important;
            padding-bottom: 3rem !important;
        }

        /* Sidebar vert nuit avec filet or */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #021815 0%, #062C26 100%);
            border-right: 1.5px solid rgba(245, 158, 11, 0.45);
        }
        [data-testid="stSidebar"] * {
            color: #FEF3C7 !important;
        }
        [data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
            border-radius: 10px;
            margin: 3px 10px;
            padding: 8px 12px;
            transition: all 0.18s ease;
        }
        [data-testid="stSidebar"] [data-testid="stSidebarNavLink"]:hover {
            background: rgba(245, 158, 11, 0.15) !important;
        }
        [data-testid="stSidebar"] [aria-current="page"] {
            background: rgba(245, 158, 11, 0.24) !important;
            border-left: 3px solid #FBBF24;
            color: #FDE047 !important;
            font-weight: 700 !important;
        }

        /* Bannière héroïque */
        .hero-dark {
            background: linear-gradient(135deg, #072E28 0%, #0B3F36 60%, #062520 100%);
            border: 1px solid rgba(251, 191, 36, 0.55);
            border-radius: 20px;
            padding: 2.1rem 2.3rem;
            margin-bottom: 1.6rem;
            box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35);
        }
        .hero-kicker {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #FBBF24;
            background: rgba(245, 158, 11, 0.12);
            border: 1px solid rgba(251, 191, 36, 0.35);
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            margin-bottom: 0.7rem;
        }
        .hero-dark h1 {
            margin: 0 0 0.5rem 0;
            font-size: 2.1rem;
            font-weight: 800;
            color: #FDE047 !important;
            letter-spacing: -0.025em;
            line-height: 1.15;
        }
        .hero-dark p {
            margin: 0;
            font-size: 1rem;
            color: #D1FAE5;
            line-height: 1.6;
            max-width: 70ch;
        }

        /* Grille de cartes alignées */
        .cards-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 1.25rem;
            margin-bottom: 1.25rem;
        }
        @media (max-width: 900px) {
            .cards-grid { grid-template-columns: 1fr; }
        }
        .model-card-dark {
            background: linear-gradient(180deg, #09352E 0%, #062520 100%);
            border: 1px solid rgba(251, 191, 36, 0.28);
            border-top: 3px solid #F59E0B;
            border-radius: 18px;
            padding: 1.45rem;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            box-shadow: 0 12px 28px rgba(0, 0, 0, 0.28);
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .model-card-dark:hover {
            transform: translateY(-4px);
            border-color: #FDE047;
            box-shadow: 0 18px 36px rgba(0, 0, 0, 0.42);
        }
        .card-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.95rem;
        }
        .tag-emerald {
            font-size: 0.72rem;
            font-weight: 700;
            color: #6EE7B7;
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid rgba(110, 231, 183, 0.35);
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
        }
        .tag-gold {
            font-size: 0.72rem;
            font-weight: 800;
            color: #FDE047;
            background: rgba(245, 158, 11, 0.16);
            border: 1px solid rgba(251, 191, 36, 0.45);
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
        }
        .model-card-dark h3 {
            margin: 0 0 0.45rem 0;
            font-size: 1.22rem;
            font-weight: 800;
            color: #FEF3C7;
        }
        .model-card-dark p {
            margin: 0 0 1.15rem 0;
            font-size: 0.92rem;
            line-height: 1.55;
            color: #A7F3D0;
        }
        .card-metric-dark {
            font-size: 0.82rem;
            font-weight: 700;
            color: #FBBF24;
            padding-top: 0.8rem;
            border-top: 1px solid rgba(251, 191, 36, 0.18);
        }

        /* Bandeau conseil vert nuit & or */
        .tip-dark {
            background: rgba(7, 46, 40, 0.85);
            border: 1px solid rgba(251, 191, 36, 0.35);
            border-left: 4px solid #F59E0B;
            border-radius: 14px;
            padding: 0.95rem 1.25rem;
            color: #FEF3C7;
            font-size: 0.92rem;
        }

        /* Boutons page_link */
        [data-testid="stPageLink"] a {
            background: linear-gradient(90deg, #0B3F36 0%, #065F46 100%) !important;
            color: #FDE047 !important;
            border: 1px solid rgba(251, 191, 36, 0.65) !important;
            border-radius: 12px !important;
            padding: 0.65rem 1rem !important;
            justify-content: center !important;
            font-weight: 700 !important;
        }
        [data-testid="stPageLink"] a:hover {
            background: linear-gradient(90deg, #F59E0B 0%, #FBBF24 100%) !important;
            color: #031F1B !important;
        }

        /* Boutons secondaires (exemples rapides) */
        .stButton > button[kind="secondary"] {
            background: #072E28 !important;
            color: #FEF3C7 !important;
            border: 1px solid rgba(251, 191, 36, 0.35) !important;
            border-radius: 11px !important;
            font-weight: 600 !important;
            font-size: 0.84rem !important;
        }
        .stButton > button[kind="secondary"]:hover {
            border-color: #FDE047 !important;
            color: #FDE047 !important;
        }

        /* Bouton principal */
        .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #D97706 0%, #F59E0B 100%) !important;
            color: #031F1B !important;
            border: 1px solid #FDE047 !important;
            border-radius: 12px !important;
            font-weight: 800 !important;
            padding: 0.55rem 1.4rem !important;
        }
        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(90deg, #FBBF24 0%, #FDE047 100%) !important;
        }

        /* Champs texte */
        .stTextInput > div > div > input,
        .stTextArea textarea {
            background-color: #062520 !important;
            color: #FEF3C7 !important;
            border: 1px solid rgba(251, 191, 36, 0.45) !important;
            border-radius: 12px !important;
        }
        .stTextInput > div > div > input:focus,
        .stTextArea textarea:focus {
            border-color: #FDE047 !important;
            box-shadow: 0 0 0 2px rgba(251, 191, 36, 0.25) !important;
        }

        /* Contraste des labels, mots prédits et pourcentages */
        [data-testid="stHorizontalBlock"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stHorizontalBlock"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stWidgetLabel"] p,
        .stSlider label,
        [data-testid="stThumbValue"],
        [data-testid="stTickBarMin"],
        [data-testid="stTickBarMax"] {
            color: #FEF3C7 !important;
        }

        /* Mise en valeur du Top-1 */
        [data-testid="stHorizontalBlock"]:has([data-testid="stProgress"]) > div:first-child p,
        [data-testid="stHorizontalBlock"]:has([data-testid="stProgress"]) > div:first-child strong {
            color: #FDE047 !important;
            font-weight: 800 !important;
        }

        /* Slider en or / émeraude */
        [data-testid="stSlider"] [data-baseweb="slider"] > div > div {
            background: rgba(251, 191, 36, 0.28) !important;
        }
        [data-testid="stSlider"] [role="slider"] {
            background-color: #F59E0B !important;
            border: 2px solid #FEF3C7 !important;
        }

        /* Barres de progression or -> émeraude */
        [data-testid="stProgress"] > div > div {
            background-color: rgba(255, 255, 255, 0.14) !important;
            border-radius: 999px !important;
        }
        [data-testid="stProgress"] > div > div > div {
            background: linear-gradient(90deg, #10B981 0%, #F59E0B 70%, #FDE047 100%) !important;
            border-radius: 999px !important;
        }

        /* Alertes sombres */
        [data-testid="stAlert"] {
            background-color: #072E28 !important;
            color: #FEF3C7 !important;
            border: 1px solid rgba(251, 191, 36, 0.35) !important;
            border-radius: 14px !important;
        }
        </style>
        """,
      unsafe_allow_html=True,
  )


def afficher_banniere(
    titre: str, sous_titre: str, kicker: str = "TensorFlow • Keras"
):
  st.markdown(
      f"""
        <div class="hero-dark">
            <div class="hero-kicker">{kicker}</div>
            <h1>{titre}</h1>
            <p>{sous_titre}</p>
        </div>
        """,
      unsafe_allow_html=True,
  )
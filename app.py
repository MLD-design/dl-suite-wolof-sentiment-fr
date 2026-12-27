import streamlit as st
from ui_theme import afficher_banniere, appliquer_theme_vert_nuit_or


def accueil():
    st.set_page_config(
        page_title="Suite Deep Learning — Vert Nuit & Or",
        page_icon="🏠",
        layout="wide",
    )
    appliquer_theme_vert_nuit_or()

    afficher_banniere(
        "Suite Deep Learning Multi-Modèles",
        "Prédiction du mot suivant en Wolof et en Français (LSTM) et analyse de sentiments "
        "sur tweets francophones (Bi-RNN sélectionné parmi 6 architectures).",
        kicker="NLP Suite • GalsenAI & Tweets FR",
    )

    st.markdown(
        """
        <div class="cards-grid">
            <div class="model-card-dark">
                <div>
                    <div class="card-top">
                        <span class="tag-emerald">01 • WOLOF</span>
                        <span class="tag-gold">LSTM</span>
                    </div>
                    <h3>Next-Word Wolof</h3>
                    <p>Assistant de suggestion Top-5 entraîné sur le corpus parallèle Wolof/Français.</p>
                </div>
                <div class="card-metric-dark">79,8 % Top-1 • 94,2 % Top-5 • voc 17 009</div>
            </div>
            <div class="model-card-dark">
                <div>
                    <div class="card-top">
                        <span class="tag-emerald">02 • SENTIMENT</span>
                        <span class="tag-gold">Bi-RNN</span>
                    </div>
                    <h3>Analyse de Sentiments</h3>
                    <p>Classification de polarité sur tweets français avec padding gauche aligné à l'entraînement.</p>
                </div>
                <div class="card-metric-dark">Meilleur / 6 modèles • french_tweets_sample1</div>
            </div>
            <div class="model-card-dark">
                <div>
                    <div class="card-top">
                        <span class="tag-emerald">03 • FRANÇAIS</span>
                        <span class="tag-gold">LSTM</span>
                    </div>
                    <h3>Next-Word Français</h3>
                    <p>Assistant de suggestion Top-5 sensible aux accents sur textes formels.</p>
                </div>
                <div class="card-metric-dark">90,7 % Top-1 • 97,0 % Top-5 • voc 21 949</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.page_link(
            "pages/Wolof_Next_Word.py",
            label="Ouvrir Wolof Next-Word →",
            use_container_width=True,
        )
    with c2:
        st.page_link(
            "pages/Sentiment_Analysis.py",
            label="Ouvrir Sentiment Analysis →",
            use_container_width=True,
        )
    with c3:
        st.page_link(
            "pages/Francais_Next_Word.py",
            label="Ouvrir Français Next-Word →",
            use_container_width=True,
        )

    st.write("")
    st.markdown(
        '<div class="tip-dark">Astuce : chaque page propose des <strong>exemples cliquables</strong> pour tester les modèles en un clic.</div>',
        unsafe_allow_html=True,
    )


nav = st.navigation(
    [
        st.Page(accueil, title="Accueil", icon="🏠", default=True),
        st.Page("pages/Wolof_Next_Word.py", title="Wolof Next-Word", icon="🌍"),
        st.Page("pages/Sentiment_Analysis.py", title="Sentiment Analysis", icon="💬"),
        st.Page("pages/Francais_Next_Word.py", title="Français Next-Word", icon="📝"),
    ]
)
nav.run()
import os
import pickle
import numpy as np
import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences

from model_loader import assurer_modele_local
from ui_theme import afficher_banniere, appliquer_theme_vert_nuit_or

st.set_page_config(
    page_title="Analyse de Sentiments • Suite DL",
    page_icon="💬",
    layout="wide",
)

appliquer_theme_vert_nuit_or()

MODEL_LOCAL_PATH = "models/sentiment_dl/b_rnn_modele.keras"
MODEL_HF_FILENAME = "sentiment_dl/b_rnn_modele.keras"
TOKENIZER_CANDIDATES = [
    "models/sentiment_dl/tokenizer_frech_tweets.pkl",
    "models/sentiment_dl/tokenizer_french_tweets.json",
]


@st.cache_resource(show_spinner="Chargement du modèle d'analyse de sentiments...")
def charger_sentiment():
  model_path = assurer_modele_local(MODEL_LOCAL_PATH, MODEL_HF_FILENAME)
  model = tf.keras.models.load_model(model_path)

  tokenizer_path = next(
      (p for p in TOKENIZER_CANDIDATES if os.path.exists(p)), None
  )
  if tokenizer_path is None:
    raise FileNotFoundError(
        "Tokenizer Sentiment introuvable dans models/sentiment_dl/."
    )

  with open(tokenizer_path, "rb") as f:
    tokenizer = pickle.load(f)

  seq_len = model.input_shape[1]
  return model, tokenizer, seq_len


def analyser_sentiment(model, tokenizer, seq_len: int, texte: str):
  texte_clean = texte.strip()
  if not texte_clean:
    return None

  seq = tokenizer.texts_to_sequences([texte_clean.lower()])
  padded = pad_sequences(seq, maxlen=seq_len, padding="post", truncating="post")
  raw = model.predict(padded, verbose=0)[0]

  if len(raw) == 1:
    score_pos = float(raw[0])
    score_neg = 1.0 - score_pos
    label = "Positif" if score_pos >= 0.5 else "Négatif"
    confiance = max(score_pos, score_neg)
    return label, confiance, score_pos, score_neg

  idx_max = int(np.argmax(raw))
  labels = ["Négatif", "Neutre", "Positif"] if len(raw) == 3 else [
      "Négatif",
      "Positif",
  ]
  label = labels[idx_max] if idx_max < len(labels) else f"Classe {idx_max}"
  confiance = float(raw[idx_max])
  score_pos = float(raw[-1])
  score_neg = float(raw[0])
  return label, confiance, score_pos, score_neg


afficher_banniere(
    titre="Analyse de Sentiments",
    sous_titre=(
        "Classification neuronale de la polarité d'un texte avec mise en cache"
        " locale et Hugging Face Hub."
    ),
    kicker="Sentiment • RNN",
)

try:
  model, tokenizer, seq_len = charger_sentiment()
except Exception as exc:
  st.error(f"Impossible de charger les ressources Sentiment : {exc}")
  st.stop()

if "sentiment_texte" not in st.session_state:
  st.session_state.sentiment_texte = (
      "Ce projet est vraiment bien structuré et très agréable à utiliser."
  )

st.markdown("**Exemples rapides**")
ex_cols = st.columns(2)
with ex_cols[0]:
  if st.button("Exemple positif", key="ex_sent_pos"):
    st.session_state.sentiment_texte = (
        "Service rapide, équipe accueillante et résultat impeccable."
    )
with ex_cols[1]:
  if st.button("Exemple négatif", key="ex_sent_neg"):
    st.session_state.sentiment_texte = (
        "Très déçu par la lenteur et les nombreuses erreurs rencontrées."
    )

texte_input = st.text_area(
    "Texte à analyser",
    key="sentiment_texte",
    height=130,
    placeholder="Saisis un avis, commentaire ou message...",
)

if st.button("Analyser le sentiment", type="primary"):
  res = analyser_sentiment(model, tokenizer, seq_len, texte_input)
  if res is None:
    st.warning("Entre un texte avant de lancer l'analyse.")
  else:
    label, confiance, score_pos, score_neg = res
    st.markdown("### Résultat")
    m1, m2 = st.columns(2)
    m1.metric("Polarité détectée", label)
    m2.metric("Confiance", f"{confiance * 100:.1f}%")

    c1, c2, c3 = st.columns([2.2, 6.3, 1.5])
    with c1:
      st.markdown("**Positif**")
    with c2:
      st.progress(min(max(score_pos, 0.0), 1.0))
    with c3:
      st.markdown(f"{score_pos * 100:.1f}%")

    c1, c2, c3 = st.columns([2.2, 6.3, 1.5])
    with c1:
      st.markdown("**Négatif**")
    with c2:
      st.progress(min(max(score_neg, 0.0), 1.0))
    with c3:
      st.markdown(f"{score_neg * 100:.1f}%")
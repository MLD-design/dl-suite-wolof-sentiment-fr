import os
import pickle
import numpy as np
import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences

from model_loader import assurer_modele_local
from ui_theme import afficher_banniere, appliquer_theme_vert_nuit_or

st.set_page_config(
    page_title="Français Next-Word • Suite DL",
    page_icon="🇫🇷",
    layout="wide",
)

appliquer_theme_vert_nuit_or()

MODEL_LOCAL_PATH = "models/francais_lstm/modele_lstm_french.keras"
MODEL_HF_FILENAME = "francais_lstm/modele_lstm_french.keras"
TOKENIZER_CANDIDATES = [
    "models/francais_lstm/tokenizer_frech.pkl",
    "models/francais_lstm/tokenizer_french.json",
]


@st.cache_resource(show_spinner="Chargement du modèle LSTM Français...")
def charger_francais():
  model_path = assurer_modele_local(MODEL_LOCAL_PATH, MODEL_HF_FILENAME)
  model = tf.keras.models.load_model(model_path)

  tokenizer_path = next(
      (p for p in TOKENIZER_CANDIDATES if os.path.exists(p)), None
  )
  if tokenizer_path is None:
    raise FileNotFoundError(
        "Tokenizer Français introuvable dans models/francais_lstm/."
    )

  with open(tokenizer_path, "rb") as f:
    tokenizer = pickle.load(f)

  seq_len = model.input_shape[1]
  return model, tokenizer, seq_len


def predire_mots_suivants(
    model, tokenizer, seq_len: int, texte: str, top_k: int = 5
):
  texte_clean = texte.strip().lower()
  if not texte_clean:
    return []

  seq = tokenizer.texts_to_sequences([texte_clean])[0]
  if not seq:
    return []

  padded = pad_sequences([seq], maxlen=seq_len, padding="pre")
  probs = model.predict(padded, verbose=0)[0]

  index_to_word = {idx: word for word, idx in tokenizer.word_index.items()}
  top_indices = np.argsort(probs)[::-1]

  resultats = []
  for idx in top_indices:
    mot = index_to_word.get(int(idx))
    if not mot or mot in ("<oov>", "[unk]"):
      continue
    resultats.append((mot, float(probs[idx])))
    if len(resultats) == top_k:
      break

  return resultats


afficher_banniere(
    titre="Prédiction du mot suivant — Français",
    sous_titre=(
        "Modèle LSTM français (~106 Mo) chargé à la demande depuis"
        " Hugging Face Hub."
    ),
    kicker="Français • LSTM",
)

try:
  model, tokenizer, seq_len = charger_francais()
except Exception as exc:
  st.error(f"Impossible de charger les ressources Français : {exc}")
  st.stop()

if "fr_texte" not in st.session_state:
  st.session_state.fr_texte = "je voudrais savoir si"

st.markdown("**Exemples rapides**")
ex_cols = st.columns(3)
exemples = [
    "je voudrais savoir si",
    "bonjour comment allez",
    "nous devons préparer",
]
for col, exemple in zip(ex_cols, exemples):
  with col:
    if st.button(exemple, key=f"ex_fr_{exemple}"):
      st.session_state.fr_texte = exemple

texte_input = st.text_input(
    "Début de phrase en français",
    key="fr_texte",
    placeholder="Ex. : je voudrais savoir si",
)
top_k = st.slider(
    "Nombre de suggestions", min_value=1, max_value=10, value=5
)
lancer = st.button("Proposer la suite", type="primary")

if lancer or texte_input.strip():
  predictions = predire_mots_suivants(
      model, tokenizer, seq_len, texte_input, top_k=top_k
  )
  if not predictions:
    st.warning(
        "Aucune prédiction exploitable pour ce texte (mots hors vocabulaire)."
    )
  else:
    st.markdown("### Suggestions probables")
    for mot, proba in predictions:
      c1, c2, c3 = st.columns([2.2, 6.3, 1.5])
      with c1:
        st.markdown(f"**{mot}**")
      with c2:
        st.progress(min(max(proba, 0.0), 1.0))
      with c3:
        st.markdown(f"{proba * 100:.1f}%")
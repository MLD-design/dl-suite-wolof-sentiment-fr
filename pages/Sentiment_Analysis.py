import importlib
import inspect
import json
import pickle
import sys
from pathlib import Path

import numpy as np
import streamlit as st
from tensorflow.keras.preprocessing.sequence import pad_sequences

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

st.set_page_config(
    page_title="Analyse de Sentiments — Suite DL",
    page_icon="💬",
    layout="wide",
)

from ui_theme import afficher_banniere, appliquer_theme_vert_nuit_or

appliquer_theme_vert_nuit_or()

HF_REPO_ID = "MouhamadouLamineDiouf/dl-suite-wolof-sentiment-fr-models"
MODEL_HF_FILENAME = "sentiment_dl/b_rnn_modele.keras"
MODEL_LOCAL_PATH = "models/sentiment_dl/b_rnn_modele.keras"

TOKENIZER_CANDIDATES = [
    "models/sentiment_dl/tokenizer_frech_tweets.pkl",
    "models/sentiment_dl/tokenizer_french_tweets.json",
]

EXEMPLES_TWEETS = {
    "Positif": "Franchement super service aujourd'hui, merci beaucoup pour votre aide !",
    "Négatif": "Vraiment nul, ça bug encore et personne ne répond au support.",
    "Nuancé / Ironie": "Ouais génial, encore deux heures de retard ce matin...",
}


def render_banner(titre: str, sous_titre: str, badge_texte: str = "SENTIMENT • RNN"):
    """Adapte l'appel à afficher_banniere selon sa signature réelle."""
    try:
        sig = inspect.signature(afficher_banniere)
        params = list(sig.parameters.keys())
        kwargs = {}
        for name in params:
            if name in ("titre", "title"):
                kwargs[name] = titre
            elif name in ("sous_titre", "subtitle", "description"):
                kwargs[name] = sous_titre
            elif name in ("badge", "tag", "etiquette"):
                kwargs[name] = badge_texte
        if kwargs:
            afficher_banniere(**kwargs)
            return
        afficher_banniere(titre, sous_titre)
    except Exception:
        st.caption(badge_texte)
        st.title(titre)
        st.write(sous_titre)


class JsonTokenizerWrapper:
    """Adaptateur minimal si un tokenizer est sauvegardé en JSON."""

    def __init__(self, data: dict):
        cfg = data.get("config", data)
        word_index_raw = cfg.get("word_index", {})
        if isinstance(word_index_raw, str):
            self.word_index = json.loads(word_index_raw)
        else:
            self.word_index = dict(word_index_raw)

        oov_token = cfg.get("oov_token")
        self.oov_index = self.word_index.get(oov_token) if oov_token else None

    def texts_to_sequences(self, texts):
        sequences = []
        for text in texts:
            tokens = str(text).lower().split()
            seq = []
            for tok in tokens:
                idx = self.word_index.get(tok)
                if idx is not None:
                    seq.append(idx)
                elif self.oov_index is not None:
                    seq.append(self.oov_index)
            sequences.append(seq)
        return sequences


@st.cache_resource(show_spinner="Chargement du tokenizer...")
def load_tokenizer():
    for path in TOKENIZER_CANDIDATES:
        full_path = ROOT_DIR / path
        if not full_path.exists():
            continue
        if path.endswith(".pkl"):
            with open(full_path, "rb") as f:
                return pickle.load(f), path
        if path.endswith(".json"):
            with open(full_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return JsonTokenizerWrapper(data), path
    return None, None


@st.cache_resource(show_spinner="Téléchargement et chargement du modèle RNN...")
def load_sentiment_model():
    loader_mod = importlib.import_module("model_loader")
    if hasattr(loader_mod, "load_keras_model"):
        return loader_mod.load_keras_model(
            repo_id=HF_REPO_ID,
            filename=MODEL_HF_FILENAME,
            local_fallback=MODEL_LOCAL_PATH,
        )

    for attr in ("load_model_from_hf", "load_model", "download_and_load_model"):
        if hasattr(loader_mod, attr):
            fn = getattr(loader_mod, attr)
            try:
                return fn(
                    repo_id=HF_REPO_ID,
                    filename=MODEL_HF_FILENAME,
                    local_fallback=MODEL_LOCAL_PATH,
                )
            except TypeError:
                return fn(MODEL_HF_FILENAME)

    from huggingface_hub import hf_hub_download
    from tensorflow.keras.models import load_model as keras_load_model

    local_full = ROOT_DIR / MODEL_LOCAL_PATH
    if local_full.exists():
        return keras_load_model(str(local_full))

    downloaded = hf_hub_download(repo_id=HF_REPO_ID, filename=MODEL_HF_FILENAME)
    return keras_load_model(downloaded)


def infer_maxlen(model, default_maxlen: int = 50) -> int:
    shape = getattr(model, "input_shape", None)
    if isinstance(shape, list) and shape:
        shape = shape[0]
    if isinstance(shape, (tuple, list)) and len(shape) >= 2 and shape[1]:
        return int(shape[1])
    return default_maxlen


def analyser_sentiment(
    texte: str,
    model,
    tokenizer,
    maxlen: int,
    seuil_pos: float = 0.5,
    inverser_classes: bool = False,
):
    seq = tokenizer.texts_to_sequences([texte])
    padded = pad_sequences(
        seq,
        maxlen=maxlen,
        padding="pre",
        truncating="pre",
    )
    raw = model.predict(padded, verbose=0)
    probs = np.asarray(raw)[0]

    if probs.ndim == 0 or probs.size == 1:
        score_brut = float(np.ravel(probs)[0])
        score_pos = (1.0 - score_brut) if inverser_classes else score_brut
        score_neg = 1.0 - score_pos
        label = "Positif" if score_pos >= seuil_pos else "Négatif"
        confiance = score_pos if label == "Positif" else score_neg
    else:
        exp_p = np.exp(probs - np.max(probs))
        softmax_p = exp_p / np.sum(exp_p)
        if inverser_classes:
            softmax_p = softmax_p[::-1]
        score_neg = float(softmax_p[0])
        score_pos = float(softmax_p[-1])

        if probs.size >= 3:
            idx_max = int(np.argmax(softmax_p))
            labels = (
                ["Négatif", "Neutre", "Positif"]
                if probs.size == 3
                else [f"Classe {i}" for i in range(probs.size)]
            )
            label = labels[idx_max]
            confiance = float(softmax_p[idx_max])
        else:
            label = "Positif" if score_pos >= seuil_pos else "Négatif"
            confiance = score_pos if label == "Positif" else score_neg

    return {
        "label": label,
        "confiance": confiance,
        "score_pos": score_pos,
        "score_neg": score_neg,
        "raw": np.asarray(raw).tolist(),
        "seq_len": len(seq[0]) if seq else 0,
    }


render_banner(
    titre="Analyse de Sentiments — Tweets FR",
    sous_titre="Modèle récurrent chargé depuis Hugging Face Hub avec padding 'pre' aligné sur l'entraînement.",
    badge_texte="SENTIMENT • RNN",
)

tokenizer, tok_path = load_tokenizer()
if tokenizer is None:
    st.error("Impossible de charger les ressources : Tokenizer introuvable dans models/sentiment_dl/.")
    st.stop()

try:
    model = load_sentiment_model()
except Exception as exc:
    st.error(f"Impossible de charger le modèle RNN : {exc}")
    st.stop()

maxlen = infer_maxlen(model, default_maxlen=50)

if "sentiment_texte" not in st.session_state:
    st.session_state["sentiment_texte"] = EXEMPLES_TWEETS["Positif"]

with st.sidebar:
    st.markdown("### Paramètres d'inférence")
    seuil_pos = st.slider("Seuil Positif (binaire)", 0.1, 0.9, 0.5, 0.05)
    inverser_classes = st.checkbox("Inverser l'ordre des classes", value=False)
    afficher_debug = st.checkbox("Afficher les détails techniques (debug)", value=True)
    st.caption(f"Tokenizer : `{tok_path}`")
    st.caption(f"Longueur max détectée : `{maxlen}`")

with st.container(border=True):
    st.subheader("Texte à analyser")
    st.markdown("**Exemples rapides (tweets FR) :**")
    cols = st.columns(len(EXEMPLES_TWEETS))
    for col, (titre, exemple) in zip(cols, EXEMPLES_TWEETS.items()):
        if col.button(titre, use_container_width=True):
            st.session_state["sentiment_texte"] = exemple

    texte = st.text_area(
        "Saisis un tweet ou un commentaire en français",
        key="sentiment_texte",
        height=120,
    )

    analyser_btn = st.button("Analyser le sentiment", type="primary", use_container_width=True)

if analyser_btn:
    if not texte.strip():
        st.warning("Entre un texte avant de lancer l'analyse.")
    else:
        res = analyser_sentiment(
            texte=texte,
            model=model,
            tokenizer=tokenizer,
            maxlen=maxlen,
            seuil_pos=seuil_pos,
            inverser_classes=inverser_classes,
        )

        with st.container(border=True):
            st.subheader("Résultat")
            st.markdown(f"**{res['label'].upper()} • {res['confiance'] * 100:.1f}%**")
            c1, c2 = st.columns(2)
            c1.metric("Score Positif", f"{res['score_pos'] * 100:.1f}%")
            c2.metric("Score Négatif", f"{res['score_neg'] * 100:.1f}%")

            if afficher_debug:
                st.caption(
                    f"Debug — tokens reconnus : {res['seq_len']} | input_shape : {model.input_shape} | raw : {res['raw']}"
                )
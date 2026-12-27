# Suite Deep Learning Multi-Modèles (`dl-suite-wolof-sentiment-fr`)

Application web **Streamlit** regroupant trois modèles de Deep Learning (TensorFlow / Keras) :
1. **Next-Word Prediction — Wolof (LSTM)**
2. **Analyse de Sentiments — Tweets Français (Bi-RNN, meilleur modèle sélectionné parmi 6 architectures)**
3. **Next-Word Prediction — Français (LSTM)**

---

## Méthodologie de sélection des modèles

- **Analyse de Sentiments (Tweets Français)** : **6 modèles** ont été entraînés et comparés afin de retenir l'architecture la plus performante :
  1. **SimpleRNN**
  2. **LSTM**
  3. **GRU**
  4. **Bidirectional RNN (Bi-RNN)** — *modèle le plus performant, retenu pour le déploiement (`b_rnn_modele.keras`)*
  5. **Bidirectional LSTM (Bi-LSTM)**
  6. **Bidirectional GRU (Bi-GRU)**
- **Next-Word Prediction (Wolof & Français)** : contrairement à l'analyse de sentiments, **seule l'architecture LSTM** a été retenue et entraînée pour la prédiction du mot suivant.

---

## Données utilisées

- **Next-Word Wolof & Français** : dataset Hugging Face **`galsenai/french-wolof-translation`** (`hf://datasets/galsenai/french-wolof-translation/data/train-00000-of-00001.parquet`), exploité via `corpus_wolof_reduit` et `corpus_french_reduit` (textes formels/écrits, sans split de validation séparé).
- **Analyse de Sentiments (Français)** : **`french_tweets_sample1.csv`** (tweets en français, tokenisés avec `tokenizer_french_tweets.json` / `tokenizer_frech_tweets.pkl`).

---

## Architecture du projet

```text
dl-suite-wolof-sentiment-fr/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── notebooks/
│   ├── 01_wolof_lstm_audit.ipynb
│   ├── 02_sentiment_brnn.ipynb
│   └── 03_french_lstm_audit.ipynb
├── models/
│   ├── wolof_lstm/
│   │   ├── modele_lstm.keras
│   │   └── tokenizer_v2.pkl
│   ├── sentiment_dl/
│   │   ├── b_rnn_modele.keras
│   │   ├── tokenizer_french_tweets.json
│   │   └── tokenizer_frech_tweets.pkl
│   └── francais_lstm/
│       ├── modele_lstm_french.keras
│       └── tokenizer_frech.pkl
└── pages/
    ├── 1_Wolof_Next_Word.py
    ├── 2_Sentiment_Analysis.py
    └── 3_Francais_Next_Word.py
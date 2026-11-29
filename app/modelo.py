"""Classificador de intencao: TF-IDF + Regressao Logistica (scikit-learn)."""
import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

CSV = Path(__file__).resolve().parent.parent / "data" / "treino.csv"


def treinar() -> Pipeline:
    with open(CSV, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    textos = [l["texto"] for l in linhas]
    rotulos = [l["intencao"] for l in linhas]
    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, ngram_range=(1, 2))),
        ("clf", LogisticRegression(max_iter=1000)),
    ])
    return pipe.fit(textos, rotulos)


def prever(pipe: Pipeline, texto: str) -> tuple[str, float]:
    probs = pipe.predict_proba([texto])[0]
    i = probs.argmax()
    return pipe.classes_[i], float(probs[i])

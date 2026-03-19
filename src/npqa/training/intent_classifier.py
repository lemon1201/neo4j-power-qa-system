from __future__ import annotations

from typing import List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


class IntentClassifier:
    def __init__(self):
        self.vec = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
        self.clf = LogisticRegression(max_iter=500)

    def fit(self, texts: List[str], labels: List[str]):
        x = self.vec.fit_transform(texts)
        self.clf.fit(x, labels)

    def predict(self, text: str) -> str:
        x = self.vec.transform([text])
        return str(self.clf.predict(x)[0])

import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer


class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.IndexFlatL2(384)
        self.texts = []

    def load_articles(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            articles = json.load(f)

        for article in articles:
            text = f"{article['title']}. {article['content']}"
            embedding = self.model.encode(text)
            self.index.add(np.array([embedding]).astype("float32"))
            self.texts.append(text)

    def search(self, query: str, top_k: int = 2):
        query_embedding = self.model.encode(query)
        _, indices = self.index.search(
            np.array([query_embedding]).astype("float32"),
            top_k
        )
        return [self.texts[i] for i in indices[0]]

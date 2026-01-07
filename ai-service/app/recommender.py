from app.vector_store import VectorStore


class ArticleRecommender:
    def __init__(self):
        self.vector_store = VectorStore()
        self.vector_store.load_articles("data/articles.json")

    def recommend(self, text: str, top_k: int = 3):
        return self.vector_store.search(text, top_k=top_k)

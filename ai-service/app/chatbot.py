from transformers import pipeline
from app.vector_store import VectorStore


class NewsChatbot:
    def __init__(self):
        # Instruction-tuned model (CPU friendly)
        self.generator = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )

        self.vector_store = VectorStore()
        self.vector_store.load_articles("data/articles.json")

    def chat(self, question: str) -> str:
        contexts = self.vector_store.search(question)

        if not contexts:
            return "Information not available."

        context = "\n".join(contexts)

        prompt = (
            "Answer the question using ONLY the context below. "
            "If the answer is not in the context, say 'Information not available.'\n\n"
            f"Context:\n{context}\n\n"
            f"Question:\n{question}"
        )

        result = self.generator(
            prompt,
            max_new_tokens=64,
            do_sample=False
        )

        answer = result[0]["generated_text"].strip()
        return answer or "Information not available."

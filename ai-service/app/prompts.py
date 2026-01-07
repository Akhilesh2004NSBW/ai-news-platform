def build_prompt(context: str, question: str) -> str:
    return f"""
You must answer STRICTLY using the context below.
If the answer is NOT in the context, respond exactly with:
Information not available.

Context:
{context}

Question:
{question}

Answer:
"""

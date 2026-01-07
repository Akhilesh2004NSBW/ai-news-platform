from pydantic import BaseModel


# -------------------- SUMMARIZATION --------------------

class SummarizeRequest(BaseModel):
    article_text: str


class SummarizeResponse(BaseModel):
    summary: str


# -------------------- CHATBOT --------------------

class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str

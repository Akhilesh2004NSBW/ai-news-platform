from fastapi import FastAPI, HTTPException
from app.chatbot import NewsChatbot

from app.summarizer import ArticleSummarizer
from app.chatbot import NewsChatbot
from app.schemas import (
    SummarizeRequest,
    SummarizeResponse,
    ChatRequest,
    ChatResponse
)

# -------------------- APP INIT --------------------

app = FastAPI(
    title="AI News Intelligence Service",
    version="1.0",
    description="LLM-powered summarization and RAG-based news chatbot"
)

# -------------------- LOAD AI COMPONENTS ONCE --------------------

summarizer = ArticleSummarizer()
chatbot = NewsChatbot()

# -------------------- HEALTH CHECK --------------------

@app.get("/")
def health_check():
    return {
        "status": "running",
        "service": "AI News Intelligence",
        "llm": "open-source",
    }

# -------------------- SUMMARIZATION API --------------------

@app.post(
    "/summarize",
    response_model=SummarizeResponse,
    summary="Summarize Article",
    description="Enterprise-grade article summarization with auto length control and chunking"
)
def summarize_article(request: SummarizeRequest):
    if not request.article_text or not request.article_text.strip():
        raise HTTPException(status_code=400, detail="Article text is empty")

    summary = summarizer.summarize(request.article_text)
    return {"summary": summary}

# -------------------- RAG CHATBOT API --------------------

@app.post(
    "/chat",
    response_model=ChatResponse,
    summary="Chat with News AI",
    description="RAG-based chatbot that answers using only news content"
)
def chat_with_news(request: ChatRequest):
    if not request.question or not request.question.strip():
        raise HTTPException(status_code=400, detail="Question is empty")

    answer = chatbot.chat(request.question)
    return {"answer": answer}

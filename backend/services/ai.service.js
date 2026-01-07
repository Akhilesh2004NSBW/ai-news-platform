const axios = require("axios");

const AI_BASE_URL = "http://127.0.0.1:8000";

async function chatWithAI(question) {
  const response = await axios.post(`${AI_BASE_URL}/chat`, {
    question
  });
  return response.data;
}

async function summarizeArticle(article_text) {
  const response = await axios.post(`${AI_BASE_URL}/summarize`, {
    article_text
  });
  return response.data;
}

module.exports = {
  chatWithAI,
  summarizeArticle
};

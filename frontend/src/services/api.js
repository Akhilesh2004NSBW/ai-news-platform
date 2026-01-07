import axios from "axios";

const API_BASE = "http://localhost:5000/api";

export const chatAPI = async (question) => {
    const res = await axios.post(`${API_BASE}/chat`, { question });
    return res.data;
};

export const summarizeAPI = async (article_text) => {
    const res = await axios.post(`${API_BASE}/summarize`, { article_text });
    return res.data;
};

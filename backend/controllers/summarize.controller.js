const { summarizeArticle } = require("../services/ai.service");

async function summarizeController(req, res) {
  try {
    const { article_text } = req.body;

    if (!article_text) {
      return res.status(400).json({ error: "Article text is required" });
    }

    const response = await summarizeArticle(article_text);
    res.json(response);

  } catch (error) {
    res.status(500).json({ error: "AI service error" });
  }
}

module.exports = summarizeController;

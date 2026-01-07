const { chatWithAI } = require("../services/ai.service");

async function chatController(req, res) {
    try {
        const { question } = req.body;

        if (!question) {
            return res.status(400).json({ error: "Question is required" });
        }

        const response = await chatWithAI(question);
        res.json(response);

    } catch (error) {
        res.status(500).json({ error: "AI service error" });
    }
}

module.exports = chatController;

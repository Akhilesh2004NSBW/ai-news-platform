const express = require("express");
const cors = require("cors");

const chatRoutes = require("./routes/chat.routes");
const summarizeRoutes = require("./routes/summarize.routes");

const app = express();

app.use(cors());
app.use(express.json());

// Routes
app.use("/api/chat", chatRoutes);
app.use("/api/summarize", summarizeRoutes);

// Health check
app.get("/", (req, res) => {
    res.json({
        status: "Backend running",
        service: "AI News Platform Backend"
    });
});

const PORT = 5000;
app.listen(PORT, () => {
    console.log(`Backend running on http://localhost:${PORT}`);
});

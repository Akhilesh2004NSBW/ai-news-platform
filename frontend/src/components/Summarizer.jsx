import { useState } from "react";
import { summarizeAPI } from "../services/api";

export default function Summarizer() {
  const [text, setText] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);

  const summarize = async () => {
    if (!text) return;
    setLoading(true);
    const res = await summarizeAPI(text);
    setSummary(res.summary);
    setLoading(false);
  };

  return (
    <div>
      <h2>Article Summarizer</h2>

      <textarea
        rows="6"
        style={{ width: "100%", padding: "10px" }}
        placeholder="Paste news article..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <button onClick={summarize} style={{ marginTop: "10px" }}>
        Summarize
      </button>

      {loading && <p>Summarizing...</p>}
      {summary && <p><strong>Summary:</strong> {summary}</p>}
    </div>
  );
}

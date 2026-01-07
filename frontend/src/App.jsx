import Chatbot from "./components/Chatbot";
import Summarizer from "./components/Summarizer";

export default function App() {
  return (
    <div style={{ maxWidth: "900px", margin: "auto", padding: "20px" }}>
      <h1>📰 AI News Platform</h1>
      <Summarizer />
      <Chatbot />
    </div>
  );
}

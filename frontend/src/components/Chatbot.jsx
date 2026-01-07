import {useState} from 'react';
import {chatAPI} from '../services/api';

export default function Chatbot () {
  const [question, setQuestion] = useState ('');
  const [answer, setAnswer] = useState ('');
  const [loading, setLoading] = useState (false);

  const askAI = async () => {
    if (!question) return;
    setLoading (true);
    const res = await chatAPI (question);
    setAnswer (res.answer);
    setLoading (false);
  };

  return (
    <div style={{marginTop: '40px'}}>
      <h2>AI News Chatbot</h2>

      <input
        style={{width: '100%', padding: '10px'}}
        placeholder="Ask a news-related question..."
        value={question}
        onChange={e => setQuestion (e.target.value)}
      />

      <button onClick={askAI} style={{marginTop: '10px'}}>
        Ask
      </button>

      {loading && <p>Thinking...</p>}
      {answer && <p><strong>Answer:</strong> {answer}</p>}
    </div>
  );
}

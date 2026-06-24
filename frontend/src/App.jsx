import { useState } from "react";
import { uploadPdf, askQuestion } from "./api";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const handleUpload = async () => {
    if (!file) {
      alert("Select a PDF first");
      return;
    }

    await uploadPdf(file);
    alert("PDF uploaded successfully!");
  };

  const handleAsk = async () => {
    const res = await askQuestion(question);
    setAnswer(res.data.answer);
  };

  return (
    <div className="container">
      <h1>Medical RAG Chatbot</h1>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br />

      <button onClick={handleUpload}>
        Upload PDF
      </button>

      <br />

      <textarea
        placeholder="Ask a question..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <br />

      <button onClick={handleAsk}>
        Ask
      </button>

      <div className="answer">
        <h3>Answer:</h3>
        <p>{answer}</p>
      </div>
    </div>
  );
}

export default App;
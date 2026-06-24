# 🏥 Medical RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that allows users to upload medical PDFs and ask questions based on the document content. The system uses semantic search with FAISS and Hugging Face embeddings, combined with a local LLM (Llama 3 via Ollama) to generate accurate, context-aware answers.

---

## 🚀 Features

* 📄 Upload medical PDF documents
* 🔍 Semantic search using FAISS Vector Database
* 🤖 Question Answering using Llama 3
* 🧠 Hugging Face Embeddings for document understanding
* ⚡ FastAPI backend for API services
* 🎨 React + Vite frontend
* 📚 Context-aware responses grounded in uploaded documents
* 🔒 Runs locally without external API costs

---

## 🏗️ Architecture

```text
PDF Upload
    │
    ▼
PyPDF Loader
    │
    ▼
Text Chunking
    │
    ▼
Embeddings (MiniLM)
    │
    ▼
FAISS Vector Database
    │
    ▼
User Question
    │
    ▼
Similarity Search
    │
    ▼
Relevant Context
    │
    ▼
Llama 3 (Ollama)
    │
    ▼
Generated Answer
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* LangChain
* FAISS
* Hugging Face Embeddings
* Ollama
* Llama 3

### Frontend

* React
* Vite
* Axios
* CSS

### AI/ML

* Sentence Transformers
* Vector Search
* Retrieval-Augmented Generation (RAG)

---

## 📂 Project Structure

```text
Medical-rag/
│
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── requirements.txt
│   ├── uploads/
│   └── vector_db/
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── api.js
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   └── Dockerfile
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/medical-rag.git
cd medical-rag
```

---

## Backend Setup

Navigate to backend folder:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama:

https://ollama.com

Pull Llama 3 model:

```bash
ollama pull llama3
```

Start Ollama:

```bash
ollama serve
```

Run FastAPI:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

---

## Frontend Setup

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start React App:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## 📄 Using the Application

### Step 1

Upload a medical PDF document.

Examples:

* Diabetes Research Papers
* Medical Reports
* Clinical Guidelines
* Hospital Documentation

### Step 2

Wait for document indexing.

The system will:

* Extract text
* Split into chunks
* Generate embeddings
* Store vectors in FAISS

### Step 3

Ask questions such as:

```text
What is diabetes?

What are the symptoms of diabetes?

Explain insulin resistance.

What complications are mentioned?

Summarize this paper.
```

---

## 🧠 How RAG Works

### Retrieval

The uploaded PDF is converted into vector embeddings and stored in FAISS.

### Augmentation

Relevant document chunks are retrieved using semantic similarity search.

### Generation

The retrieved context is sent to Llama 3, which generates an answer grounded in the document.

---

## 📊 Example Output

### User Question

```text
What is diabetes?
```

### Response

```text
Diabetes mellitus is a complex metabolic disorder characterized by elevated blood glucose levels (hyperglycemia) resulting from defects in insulin secretion, insulin action, or both.
```

---

## 🔮 Future Improvements

* Multi-PDF Support
* Source Citations
* Chat History
* Streaming Responses
* User Authentication
* Docker Deployment
* Hybrid Search (BM25 + FAISS)
* RAG Evaluation using RAGAS
* Cloud Deployment
* Medical Report Summarization

---

## 🎯 Learning Outcomes

This project demonstrates:

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Embeddings
* Large Language Models (LLMs)
* Semantic Search
* FastAPI Development
* React Frontend Development
* AI Application Deployment

---

## 📜 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

Swati Keshri

B.Tech Student | AI & Machine Learning Enthusiast

Interested in:

* Generative AI
* NLP
* Deep Learning
* Medical AI Applications


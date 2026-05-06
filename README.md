# 🚀 ytRAG AI — Intelligent Document Assistant

ytRAG AI is a powerful **Retrieval-Augmented Generation (RAG)** based application that allows users to upload documents and ask questions about them in natural language.

It combines **FastAPI**, **FAISS**, and **LLMs** to deliver fast, context-aware answers from your own data.

---

## ✨ Features

* 📄 Upload multiple document formats (PDF, TXT, DOCX, CSV, etc.)
* 🔍 Semantic search using embeddings
* 🧠 Context-aware answers using LLM
* ⚡ Fast responses with optimized RAG pipeline
* 🎯 Clean and modern UI
* 🔄 Automatic indexing after upload
* 📦 Local vector storage (FAISS)

---

## 🏗️ Tech Stack

* **Backend:** FastAPI
* **Vector DB:** FAISS
* **Embeddings:** sentence-transformers (MiniLM)
* **LLM:** Groq API (LLaMA models)
* **Frontend:** HTML, CSS, JavaScript
* **Package Manager:** uv

---

## 📁 Project Structure

```
ytRAG/
│
├── src/
│   ├── search.py
│   ├── vectorStore.py
│   ├── data_loader.py
│   ├── embedding.py
│
├── static/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│
├── data/              # Uploaded documents
├── faiss_store/       # Vector DB storage
├── main.py            # FastAPI app
├── pyproject.toml
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repo

```bash
git clone https://github.com/Sarthak9140/ytRAG.git
cd ytRAG
```

### 2️⃣ Install dependencies

```bash
uv pip install -r requirements.txt
```

OR (if using pyproject.toml):

```bash
uv sync
```

---

## ▶️ Run the Application

```bash
uv run uvicorn main:app --reload --port 8000
```

Open in browser:

```
http://127.0.0.1:8000
```

Swagger API docs:

```
http://127.0.0.1:8000/docs
```

---

## 🖼️ Screenshots

### 🏠 Main Interface

![Dashboard](assets/dashboard.png)


### 📄 Result Interface

![Result UI](assets/rsDash.png)


### 💬 Query & Response

![Output UI](assets/output.png)

### ⚙️ Backend Processing Logs

![Processing Logs](assets/processing.png)

## 🔄 Workflow

1. Upload document
2. Text is extracted & chunked
3. Embeddings are created
4. Stored in FAISS vector DB
5. User asks question
6. Relevant chunks retrieved
7. LLM generates final answer

---

## ⚡ Performance Optimizations

* ✅ Lightweight embedding model (MiniLM)
* ✅ Reduced retrieval (`k=2`)
* ✅ Persistent FAISS storage
* ✅ Fast LLM via Groq API

---

## 🚀 Future Improvements

* 🔹 Streaming responses (real-time typing effect)
* 🔹 Multi-document filtering
* 🔹 Authentication system
* 🔹 Deployment (Docker + Cloud)
* 🔹 Chat history persistence

---

## 🤝 Contributing

Feel free to fork the repo and submit pull requests!

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Sarthak Singh**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

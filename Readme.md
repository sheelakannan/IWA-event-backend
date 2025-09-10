# RAG + Groq API

This project implements a **Retrieval-Augmented Generation (RAG) pipeline** using **Groq API** as the LLM backend.

Features:
- 📄 Load **PDF, DOCX, or TXT**
- 🧩 Chunking + semantic embeddings with SentenceTransformers
- 🔍 FAISS vectorstore retrieval
- ✍️ Summarization using Groq-hosted LLaMA3 / Mixtral / Gemma
- 🌐 Translation to any language
- 🔊 Text-to-Speech (MP3 output)
- 🌐 FastAPI server with file upload

---

## 🚀 Setup

### 1. Install dependencies
```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

pip install -r requirements.txt

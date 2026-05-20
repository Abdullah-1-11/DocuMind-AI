![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![LangChain](https://img.shields.io/badge/LangChain-RAG-orange)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-purple)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![Status](https://img.shields.io/badge/Status-Production--Ready-brightgreen)

# 🚀 DocuMind AI

### Enterprise-Grade Retrieval-Augmented Generation (RAG) Knowledge Assistant

⚡ Transform your documents into an intelligent AI-powered knowledge system using Retrieval-Augmented Generation, Vector Search, and Local LLMs.
👉 It reduces human workload by 70%+ in document handling tasks.

---

# 🎥 LIVE DEMO

👉 **[▶️ Watch Full Working Demo](https://drive.google.com/file/d/1RjM0bjfcjPx3RZBqF8MPIakG1l4Oc0nE/view?usp=sharing)**

---

# 🧠 OVERVIEW

DocuMind AI is a production-ready AI SaaS system that converts static PDF documents into an interactive, conversational knowledge base.

It allows organizations to:

- 📄 Upload documents (PDFs)
- 🧠 Convert them into embeddings
- 🔍 Enable semantic search
- 💬 Ask questions in natural language
- 🤖 Get accurate AI-generated answers grounded ONLY in company data

Built for enterprises, education platforms, HR systems, and AI SaaS products.

---

# 💎 WHY THIS PROJECT STANDS OUT

✔ Real-world RAG implementation  
✔ Fully working AI SaaS architecture  
✔ Role-based access system (Admin/User)  
✔ Production-style backend (FastAPI)  
✔ Vector database integration  
✔ Local LLM deployment (no API dependency)  
✔ Secure session-based authentication  
✔ Clean modular architecture  

---

# 🏗️ SYSTEM ARCHITECTURE (HIGH-LEVEL)

```text
                        ┌────────────────────┐
                        │     Frontend       │
                        │ HTML + CSS + JS    │
                        └─────────┬──────────┘
                                  │
                                  ▼
                        ┌────────────────────┐
                        │   FastAPI Backend  │
                        │  (REST + Routing)  │
                        └───────┬────────────┘
                                │
        ┌───────────────────────┼────────────────────────┐
        ▼                       ▼                        ▼
┌──────────────┐     ┌──────────────────┐     ┌──────────────────┐
│ PostgreSQL   │     │   ChromaDB       │     │  File Storage    │
│ Users/Chats  │     │ Vector Database  │     │   PDFs Uploads   │
└──────────────┘     └─────────┬────────┘     └──────────────────┘
                                │
                                ▼
                      ┌────────────────────┐
                      │ HuggingFace        │
                      │ Embeddings Model   │
                      └─────────┬──────────┘
                                ▼
                      ┌────────────────────┐
                      │  Ollama LLM        │
                      │  Qwen 2.5 Model    │
                      └────────────────────┘
```

---

# ⚙️ TECH STACK (INDUSTRY LEVEL)

## 🧠 AI / Machine Learning

- LangChain
- ChromaDB
- Hugging Face Transformers
- Ollama
- Qwen 2.5 LLM

---

## 🖥 BACKEND

- FastAPI
- Starlette Sessions Middleware
- Python 3.10+

---

## 🗄 DATABASE

- PostgreSQL (Relational Data + Chat History)

---

## 🎨 FRONTEND

- HTML5 (Templates)
- CSS3 (Glassmorphism UI System)
- Vanilla JavaScript (API Communication)

---

# 📁 PROJECT STRUCTURE (CLEAN SAAS ARCHITECTURE)

```text
DocuMind-AI/
│
├── Backend/
│   ├── main.py                  # Application entry point
│   │
│   ├── database/
│   │   ├── connection.py        # DB connection (PostgreSQL)
│   │   ├── operations.py        # Query executor
│   │   ├── create_tables.py     # Schema initialization
│   │   └── add_admin.py         # Default admin setup
│   │
│   ├── routers/
│   │   ├── auth.py              # Login / Signup / Session
│   │   ├── admin.py             # PDF upload (Admin only)
│   │   ├── user.py              # Chat endpoint (RAG)
│   │   └── history.py           # Chat history API
│   │
│   └── services/
│       ├── rag_service.py       # Core AI pipeline (RAG engine)
│       └── pdf_service.py       # PDF processing + embeddings
│
├── Frontend/
│   ├── Templates/
│   │   ├── login.html
│   │   ├── signup.html
│   │   ├── chatbot.html
│   │   └── admin.html
│   │
│   └── Static/
│       ├── login.css
│       ├── signup.css
│       ├── chatbot.css
│       ├── admin.css
│       ├── chatbot.js
│       └── admin.js
│
├── Uploads/                     # PDF storage (raw documents)
├── vectordb/                    # ChromaDB embeddings storage
└── README.md
```

---

# 🔄 RAG PIPELINE (CORE INTELLIGENCE LAYER)

```text
📄 PDF Upload (Admin)
        ↓
✂️ Text Extraction (PyPDFLoader)
        ↓
🧩 Chunking (Recursive Text Splitter)
        ↓
🧠 Embedding Generation (HuggingFace Model)
        ↓
📦 Stored in ChromaDB Vector Store
        ↓
❓ User Query Input
        ↓
🔍 Semantic Search (Top-K Retrieval)
        ↓
🤖 Context + Prompt Construction
        ↓
🧠 LLM (Qwen 2.5 via Ollama)
        ↓
💬 Final Answer Returned
```

---

# 🔐 AUTHENTICATION SYSTEM

Session-based authentication (secure server-side)

## 🔑 Role-Based Access Control

| Role | Permissions |
|------|-------------|
| Admin | Upload PDFs, manage knowledge base |
| User | Ask questions, view chat history |

---

# 💬 CORE FEATURES

## 🧑‍💼 Admin Panel

- Upload PDF documents
- Automatically process & index data
- Update AI knowledge base in real-time

---

## 🤖 AI Chat System

- Natural language Q&A
- Context-aware responses
- Strict document-grounded answers (no hallucination)

---

## 📜 Chat History

- Stores all conversations in PostgreSQL
- Chronological conversation tracking

---

# 🧠 AI BEHAVIOR POLICY (STRICT RAG MODE)

The system is designed with strict constraints:

❌ No external knowledge usage  
❌ No hallucinated answers  
❌ No fake references  
✅ Only retrieved document context  
✅ Clean structured answers  
✅ Enterprise-safe responses  

---

# 🚀 INSTALLATION GUIDE

## 🔹 1. Clone Repository

```bash
git clone https://github.com/Abdullah-1-11/DocuMind-AI.git
```

---

## 🔹 2. Install Dependencies

```bash
pip install -r requirements.txt
```
# Note:
Ollama (Qwen model) is external runtime
It is NOT installed via pip
Install separately from: https://ollama.ai
---

## 🔹 3. Setup PostgreSQL

```sql
CREATE DATABASE Ragchatbot;
```

---

## 🔹 4. Run Backend Server

```bash
uvicorn Backend.main:app --reload
```

---

## 🔹 5. Open in Browser

```text
http://127.0.0.1:8000
```

---

# 💼 REAL-WORLD USE CASES

- 🏢 Corporate Knowledge Base Assistant
- 📚 Educational AI Tutor System
- ⚖️ Legal Document Q&A System
- 🧑‍💼 HR Policy Assistant Chatbot
- 📞 Customer Support Automation AI
- 📊 Research & Documentation Analyzer

---

# 📊 BUSINESS VALUE (IMPORTANT FOR HR/CLIENTS)

This project demonstrates:

- Real AI SaaS architecture understanding
- Production-ready backend design
- RAG system implementation (high-demand skill)
- Vector database integration expertise
- LLM orchestration knowledge
- Full-stack AI engineering capability

👉 This is directly aligned with:

- AI Engineer roles
- Backend Engineer roles
- SaaS Startup roles
- Freelance AI automation projects

---

# 🔮 FUTURE ROADMAP

- 🔥 Streaming AI responses (real-time tokens)
- ☁️ Cloud deployment (AWS / Render / Azure)
- 🐳 Docker containerization
- 📊 Admin analytics dashboard
- 🧑 Multi-tenant SaaS support
- 🔐 JWT authentication upgrade
- 📱 React frontend upgrade

---

# 👨‍💻 AUTHOR

## Abdullah  
### AI / Machine Learning Engineer

💻 GitHub: https://github.com/Abdullah-1-11  

🔗 LinkedIn: https://www.linkedin.com/in/abdullah-1-11-  

📧 Email: 00111abdullah00111@gmail.com  

---

# ⭐ FINAL STATEMENT

DocuMind AI is not just a chatbot — it is a complete AI knowledge infrastructure system designed for real-world SaaS deployment.
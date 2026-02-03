# 🧠 AI Investment Advisor — Multi-Turn RAG Chatbot

A **production-style, multi-turn AI finance advisor chatbot** built using **FastAPI, LangGraph, PostgreSQL, Docker, and Streamlit**.  
The system supports **intent routing, tool usage, retrieval-augmented generation (RAG), persistent memory, streaming responses, and user authentication**.

This project is designed to mirror **real-world AI backend systems**, not just a demo or tutorial.

---

## 🚀 High-Level Overview

The chatbot acts as a **personal finance advisor** that can:

- Understand free-form user input  
- Extract financial details (age, income, expenses, goals)  
- Decide what action to take using an **LLM-based router**  
- Perform calculations using tools  
- Explain investment strategies using **RAG**  
- Maintain multi-turn conversation memory  
- Persist chats to **PostgreSQL**  


---

## 🧩 Core Features

### ✅ Multi-Turn Conversation Memory
- Conversations persist across messages  
- Memory stored in PostgreSQL  
- Previous user inputs are recalled and reused  
- Conversation ID controls session continuity  

---

### ✅ LLM-Based Intent Routing (No Hard Rules)

Instead of if-else logic, an **LLM router** classifies user intent into:

- `greeting`
- `finance_chat`
- `calculation`
- `explanation`
- `recall`
- `out_of_scope`

Routing is done using **LangGraph**, allowing flexible orchestration.

---

### ✅ Tool-Based Investment Calculations
A calculator agent determines:
- How much a user can invest  
- Allocation based on age, income, expenses, and goal  
- Safe investment percentages  

---

### ✅ Retrieval-Augmented Generation (RAG)
- Financial documents embedded using OpenAI embeddings  
- Stored in **FAISS** vector store  
- Retrieved using **Multi-Query Retriever**  
- Used when user asks *“why”* or *“explain”*  

---

### ✅ Combined Tool + RAG Agent

If the user asks:

> **“How much should I invest and why?”**

The system:
1. Runs the calculator  
2. Retrieves explanations from RAG  
3. Combines both into a single response  

---

### ✅ Streaming Responses (Token-by-Token)
- Uses FastAPI `StreamingResponse`  
- UI displays tokens as they are generated  
- Improves UX and realism  
- Still stores full response in DB  

---

### ✅ PostgreSQL Persistence
All data is persisted:
- Users  
- Conversations  
- Chat messages  
- Memory state  

No in-memory hacks or session storage.

---


### ✅ Dockerized Deployment
- Entire system runs via `docker compose`  
- No local Postgres or Python setup required  
- Portable and reproducible  

---

## 🏗️ System Architecture

```
Streamlit UI
   ↓ (JWT + Streaming)
FastAPI Backend
   ↓
LangGraph (LLM Router + Agents)
   ↓
PostgreSQL (Memory + Chats)
   ↓
FAISS (RAG Vector Store)
```
---

## 🛠️ Tech Stack

### Backend
- FastAPI  
- LangGraph  
- LangChain  
- OpenAI / OpenRouter  

### Storage
- PostgreSQL (chat persistence, users, memory)  
- FAISS (vector search)  

### Frontend
- Streamlit  

### Infra
- Docker  
- Docker Compose  

---

## 📁 Project Structure

```
finance-investment-advisor/
│
├── app/                # FastAPI app & routes
├── agents/             # LLM router, calculator, RAG, recall agents
├── graph/              # LangGraph workflow & state
├── rag/                # Vector store, retrievers, loaders
├── db/                 # Database models, CRUD, schema
├── streamlit_app.py    # Frontend UI
├── docker-compose.yml
├── Dockerfile.api
├── Dockerfile.streamlit
├── .env.example
└── README.md
```

---

## 🧠 How the Chat Flow Works

1. User sends a message  
2. Message is saved to DB  
3. Entity extractor pulls financial details  
4. LLM router determines intent  
5. LangGraph routes to correct agent  
6. Tool / RAG / conversation agent executes  
7. Response is streamed back  
8. Assistant message is saved  
9. Memory is updated in DB  

---
 

## 🧪 Example API Endpoints

- `POST /login`
- `POST /chat`
- `POST /chat/stream`

---

## 🐳 Running the Project (Docker)

```bash
git clone https://github.com/your-username/finance-investment-advisor
cd finance-investment-advisor

cp .env.example .env
# Add your OpenAI / OpenRouter key

docker compose up --build
```

- FastAPI → http://localhost:8000  
- Streamlit → http://localhost:8501  

---

## 🔒 Environment Variables

`.env.example`:

```env
OPENAI_API_KEY=your_key_here
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/finance_advisor
```

---

## 🚧 Future Improvements
- Conversation summarization  
- Portfolio optimization algorithms  
- Market data integration  
- Admin dashboard  
- Rate limiting  
- Tool usage analytics  
- User Authentication

---

## 🎯 What This Project Demonstrates
- Real-world LLM system design  
- Agent orchestration with LangGraph  
- RAG architecture  
- Persistent memory handling  
- Dockerized deployment  
- Production debugging skills  

This is **not a toy project** — it reflects how modern AI backends are actually built.

---

## 👤 Author

Built by **Ayush**  
Focused on **AI / ML Engineering, Agentic Systems, and Applied LLMs**

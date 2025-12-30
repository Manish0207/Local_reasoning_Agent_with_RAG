**🧠 DeepSeek Local Reasoning AI Agent (RAG + Web Search)**
An end-to-end local AI reasoning agent built using DeepSeek LLM, Agno agent framework, ChromaDB, and Streamlit, capable of thinking before responding, 
performing RAG over PDFs & URLs, and fallback web search using external LLM tools.

The agent:

  1.Runs DeepSeek reasoning model locally (via Ollama)
  2.Uses agentic workflows for decision-making
  3.Performs Retrieval-Augmented Generation (RAG) on PDFs & web URLs
  4.Falls back to live web search when knowledge is missing
  5.Exposes everything through a Streamlit UI

**🎯 Key Capabilities:**

  🧠 Reasoning-first responses (Think → Act → Answer)
  📄 PDF ingestion & question answering
  🌐 Web URL ingestion
  🔍 Live web search fallback
  🗂 Vector storage using ChromaDB
  ⚡ Local inference (no cloud dependency)
  🎛 Toggle-based agent orchestration via UI

**System Architecture:**
  High-Level Flow

  User Query
   ↓
Streamlit UI
   ↓
Agent Orchestrator (Agno)
   ↓
Decision Layer
 ┌───────────────┬────────────────┐
 │ RAG Enabled?  │ Web Search?     │
 │               │                │
 ↓               ↓                ↓
ChromaDB     Web Search Agent   Direct LLM
 (Context)       (Gemini)      (DeepSeek)
   ↓               ↓                ↓
   └───────────────┴────────────────┘
               ↓
        DeepSeek Reasoning Agent
               ↓
           Final Response


**1️⃣ DeepSeek Reasoning Agent (Core Agent)**
🧠 Agent Design
1.Uses DeepSeek R1 locally
2.Handles:
  Logical reasoning
  Context synthesis
  Final response generation
3.Invoked after context is prepared

**2️⃣ RAG Agent (Document Intelligence)**
Activated when RAG mode is enabled
Pipeline:
  Load PDF / Web URL
  Split content into chunks
  Generate embeddings
  Store vectors in ChromaDB
  Retrieve top-K relevant chunks
  Inject context into DeepSeek agent

**3️⃣ Web Search Agent (Fallback Intelligence)**

Uses an external LLM (Gemini) for:
  Live web search
  Recent information retrieval
Automatically triggered when:
  RAG context is insufficient
  User explicitly enables web search

**📂 Data Flow (RAG Pipeline):**

  PDF / URL
   ↓
Text Loader
   ↓
Recursive Text Splitter
   ↓
Embeddings Generator
   ↓
ChromaDB Vector Store
   ↓
Similarity Search
   ↓
Context Injection

**🛠️ Tech Stack**
Core Technologies
  Python 3.10 / 3.11
  DeepSeek LLM (local via Ollama)
  Agno – Agent framework
  ChromaDB – Vector database
  Streamlit – UI layer

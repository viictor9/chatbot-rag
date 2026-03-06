# chatbot-rag
rag based chatbot initial setup for document based responses. 

This project demonstrates how to build an **enterprise-style AI assistant** using a local model and a knowledge base.

---

# Features

* Knowledge base powered chatbot
* Retrieval Augmented Generation (RAG)
* Local LLM inference
* Vector similarity search
* Conversation memory
* FastAPI backend
* Streamlit chat interface
* Works with company documentation

---

# Architecture

```
User
 │
 ▼
Streamlit Chat UI
 │
 ▼
FastAPI Backend
 │
 ▼
RAG Pipeline
 │
 ├── Conversation Memory
 │
 ├── FAISS Vector Database
 │
 └── Local LLM (Ollama)
        │
        ▼
   Generated Answer
```

### Flow

1. User asks a question
2. System searches the vector database for relevant documents
3. Relevant document chunks are retrieved
4. Documents are injected into the LLM prompt
5. The LLM generates a response based on the documents
6. If no documents are found, the LLM answers using general knowledge

---

# Tech Stack

* Python
* FastAPI
* Streamlit
* LangChain
* FAISS
* HuggingFace Embeddings
* Ollama

---

# Project Structure

```
enterprise_rag_chatbot
│
├── backend
│   ├── app.py
│   ├── rag_pipeline.py
│   ├── ingest.py
│   ├── memory.py
│   ├── config.py
│   └── requirements.txt
│
├── knowledge_base
│   ├── arcon_docs.pdf
│   ├── it_procedures.pdf
│   └── troubleshooting.pdf
│
├── vectorstore
│
└── frontend
    └── streamlit_app.py
```

---

# Installation

## Clone Repository

```
git clone https://github.com/yourusername/enterprise-rag-chatbot.git
cd enterprise-rag-chatbot
```

---

# Create Virtual Environment

```
python -m venv venv
```

Activate environment

Windows

```
venv\Scripts\activate
```

Linux / Mac

```
source venv/bin/activate
```

---

# Install Dependencies

```
pip install -r backend/requirements.txt
```

Example dependencies

```
langchain
langchain-community
langchain-huggingface
faiss-cpu
sentence-transformers
fastapi
uvicorn
pypdf
streamlit
```

---

# Install Ollama

Download and install Ollama

[https://ollama.com](https://ollama.com)

Verify installation

```
ollama --version
```

---

# Download a Model

Example models

```
ollama pull phi3
```

or

```
ollama pull tinyllama
```

Update `config.py` with the selected model.

---

# Add Knowledge Base Documents

Place documents inside the folder

```
knowledge_base/
```

Supported document types include

* PDF
* TXT
* Markdown
* Internal documentation exports

---

# Index the Knowledge Base

Run the ingestion script

```
cd backend
python ingest.py
```

This will:

1. Load documents
2. Split them into chunks
3. Convert chunks into embeddings
4. Store embeddings in FAISS

---

# Start Backend API

```
cd backend
uvicorn app:app --reload
```

Backend API runs at

```
http://localhost:8000
```

Swagger documentation

```
http://localhost:8000/docs
```

---

# Start Frontend Chat Interface

Open a new terminal

```
cd frontend
streamlit run streamlit_app.py
```

Streamlit UI runs at

```
http://localhost:8501
```

---

# Example Query

User question

```
How do I generate a license?
```

System process

1. Search vector database
2. Retrieve relevant document chunks
3. Inject documentation into LLM prompt
4. Generate contextual answer

Example output

```
To generate a license follow these steps:

1. Login to the management console
2. Navigate to the License Manager
3. Select Generate License
4. Enter the required system details
5. Download the generated license file
```

---

# RAG Pipeline Overview

The Retrieval-Augmented Generation pipeline works as follows

```
User Question
      │
      ▼
Vector Search
      │
      ▼
Relevant Documents
      │
      ▼
Prompt Construction
      │
      ▼
LLM Response
```

---

# Conversation Memory

The system maintains short conversation history.

Example

```
User: How do I generate a license?
Assistant: Follow these steps...

User: Where can I upload the license?
Assistant: You can upload it from the license management section.
```

---

# Configuration

Example `config.py`

```
MODEL_NAME = "phi3"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

VECTOR_DB_PATH = "../vectorstore"

DOCS_PATH = "../knowledge_base"

TOP_K = 4

SIMILARITY_THRESHOLD = 1.0
```

---

# Possible Improvements

* Hybrid search (vector + keyword)
* Document reranking
* Streaming responses
* Authentication system
* Knowledge base auto-sync
* Slack or Microsoft Teams integration

---

# Deployment

Possible deployment platforms

* HuggingFace Spaces
* Render
* Railway
* VPS servers

---

# Use Cases

This chatbot architecture can be used for

* IT helpdesk assistants
* DevOps documentation bots
* Security operations knowledge assistants
* Internal enterprise documentation search

---

# License

MIT License

---

# Author

Victor
Cybersecurity Analyst / Developer

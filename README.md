# 🎓 MCP Course Advisor — C-Clarke Institute AI Advisor & Agentic Toolkit

## Model Context Protocol (MCP) + LangChain Course Advisory & Multi-Agent System

An AI-powered academic course advisor and multi-agent integration workspace built with Model Context Protocol (MCP) and LangChain for C-Clarke Institute, combining standardized MCP tool servers with RAG knowledge pipelines, structured LLM outputs, local Ollama inference, and domain-specific AI agents.

The system combines:

- Standardized Model Context Protocol (MCP) integration (`mcp-integration/`)
- LangChain agent orchestration, structured output & local Ollama modules (`llm_calling_with_structured_output.py`, `ollama_chat.py`, `my_first_agent.py`)
- Multi-source RAG & specialized domain agents (`rag_pipeline.py`, `rag_pipeline_pinecone.py`, `personal_finance_agent.py`, `ceylon_travel_agent.py`, `fastapi_youtube_video_analyzer.py`)

---

# 📌 Project Overview

Academic advising and enterprise AI assistants require standardized access to multiple tools, policy documents, and structured reasoning pipelines due to:

- Fragmented course syllabi, institutional policies, and student query workflows
- Need for a universal protocol (MCP) to connect LLMs cleanly to external tools and data sources
- Balancing cloud LLM structured outputs with private local inference via Ollama
- Integrating RAG document retrieval alongside specialized tool-calling agents

This repository implements the C-Clarke Institute MCP Course Advisor alongside a complete suite of modular MCP, RAG, and agentic AI components.

The advisory and agentic capabilities are powered by:

- Model Context Protocol server/client integration (`mcp-integration/`)
- Grounded RAG document & policy pipelines (`rag_ingestion.py`, `rag_pipeline.py`, `rag_pipeline_pinecone.py`)
- Structured LLM response generation (`llm_calling_with_structured_output.py`) & local Ollama chat (`ollama_chat.py`)
- Modular domain agents (`personal_finance_agent.py`, `ceylon_travel_agent.py`, `fastapi_youtube_video_analyzer.py`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Build an AI Course Advisor for C-Clarke Institute powered by Model Context Protocol (MCP) and LangChain
- Standardize tool discovery and execution across agents using MCP (`mcp-integration/`)
- Combine RAG document retrieval (`hrdocument.pdf`, `leave_policy_overview.txt`) with tool-using AI agents
- Support both structured schema outputs and local offline inference via Ollama
- Provide a clean, modular Python workspace for building and testing multi-agent workflows

---

# 🧠 AI & MCP Architecture

## Core Protocol & Agent Engine

### Model Context Protocol (MCP) + LangChain + RAG

The system uses a modular MCP and LangChain architecture because:

- Decouples AI reasoning models from external tools and institutional data via `mcp-integration/`
- Enforces predictable, schema-validated responses via `llm_calling_with_structured_output.py`
- Supports hybrid vector retrieval (`rag_pipeline.py` & `rag_pipeline_pinecone.py`) for grounded Q&A
- Enables privacy-preserving local model execution through `ollama_chat.py`

---

# 🔍 Core Modules & Capabilities

The repository organizes MCP integrations, RAG pipelines, and specialized agents into clean modules.

## MCP Course Advisor Integration (`mcp-integration/`)

Includes:

- Standardized MCP server and client tool definitions
- C-Clarke Institute course guidance, curriculum lookup, and student advisory workflows
- Seamless tool invocation between LangChain agents and MCP endpoints

---

## RAG Knowledge & Policy Pipelines

Institutional and policy documents are indexed and queried for grounded answers:

- Document chunking & embedding ingestion (`rag_ingestion.py`)
- Local and Pinecone cloud vector retrieval (`rag_pipeline.py`, `rag_pipeline_pinecone.py`)
- Grounded Q&A over reference documents (`hrdocument.pdf`, `leave_policy_overview.txt`)

---

## Specialized Agents & LLM Utilities

Modular standalone scripts demonstrate diverse agentic patterns:

- **Base Agent Foundations:** `my_first_agent.py` & `main.py`
- **Structured Output & Local LLMs:** `llm_calling_with_structured_output.py` & `ollama_chat.py`
- **Domain Tool Agents:** `personal_finance_agent.py`, `ceylon_travel_agent.py`, and `fastapi_youtube_video_analyzer.py`

---

# 🏗 System Architecture

```text
Student / User Query
 ↓
LangChain Agent Orchestrator (main.py / mcp-integration/)
 ↓
Model Context Protocol (MCP) Tool Layer
 ├── Course & Advisory Tools (mcp-integration/)
 ├── RAG Knowledge Retrieval (rag_pipeline.py / rag_pipeline_pinecone.py)
 ├── Structured Output & Local LLM (llm_calling_with_structured_output.py / ollama_chat.py)
 └── Domain Sub-Agents (Finance, Travel, YouTube Analyzer)
 ↓
Grounded Academic Advice & Structured Tool Responses
```

---

# 🖥 User Interface & Interaction

The system supports interactive CLI, MCP client, and FastAPI/web integrations.

Users and developers can:

- Query the C-Clarke Institute MCP Course Advisor for program and module guidance
- Connect MCP-compatible clients to `mcp-integration/` tool servers
- Run RAG ingestion and policy Q&A over institutional documents
- Test structured LLM outputs, local Ollama chat, and domain agents independently

---

# ✨ Key Features

## Standardized MCP Tooling

- Plug-and-play tool exposure via Model Context Protocol (`mcp-integration/`)
- Clean separation between LLM reasoning and external data/API actions

## Multi-Backend AI Flexibility

- Supports cloud LLMs with structured outputs (`llm_calling_with_structured_output.py`)
- Supports local open-source LLMs via Ollama (`ollama_chat.py`)
- Supports both standard and Pinecone vector stores (`rag_pipeline.py`, `rag_pipeline_pinecone.py`)

---

# 🛠 Technology Stack

## Programming

- Python

## Protocol & Agent Orchestration

- Model Context Protocol (`mcp-integration/`)
- LangChain

## Vector Search & RAG

- Pinecone (`rag_pipeline_pinecone.py`)
- Document Ingestion & Embedding Pipelines (`rag_ingestion.py`, `rag_pipeline.py`)

## LLMs & APIs

- Structured Output LLMs (`llm_calling_with_structured_output.py`)
- Ollama Local LLMs (`ollama_chat.py`)
- FastAPI (`fastapi_youtube_video_analyzer.py`)

## Development Tools

- Visual Studio Code
- Git

---

# 📂 Project Structure

```text
MCP-Course-Advisor/
│
├── mcp-integration/
│     Model Context Protocol (MCP) server, client & Course Advisor tools
│
├── main.py
│     Primary application & MCP Course Advisor entry point
│
├── my_first_agent.py
│     Core agent setup and tool-calling workflow
│
├── llm_calling_with_structured_output.py
│     Schema-enforced structured LLM output pipeline
│
├── ollama_chat.py
│     Local Ollama LLM chat & inference module
│
├── rag_ingestion.py
│     Document chunking, embedding & vector store ingestion
│
├── rag_pipeline.py
│     Core Retrieval-Augmented Generation (RAG) pipeline
│
├── rag_pipeline_pinecone.py
│     Pinecone cloud vector database RAG retrieval pipeline
│
├── personal_finance_agent.py
│     Autonomous personal finance advisory agent module
│
├── ceylon_travel_agent.py
│     Sri Lankan travel itinerary planning agent module
│
├── fastapi_youtube_video_analyzer.py
│     YouTube transcript extraction & AI video analysis service
│
├── hrdocument.pdf
│     Reference PDF document for RAG indexing
│
├── leave_policy_overview.txt
│     Text policy corpus for RAG retrieval testing
│
├── requirements.txt
│     Project dependencies
│
├── .gitignore
│     Git ignore rules
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure environment variables

Set your API keys in a `.env` file or system environment:

```env
OPENAI_API_KEY=your_api_key_here
PINECONE_API_KEY=your_pinecone_key_here
```

*(If running `ollama_chat.py`, ensure Ollama is installed and running locally.)*

---

# ▶ Run Application

## Start the main MCP Course Advisor

```bash
python main.py
```

## Run RAG Ingestion (Optional)

```bash
python rag_ingestion.py
```

---

# 🔄 System Workflow

```text
Student / User Request
        ↓
MCP Course Advisor & LangChain Router
        ↓
MCP Tool Server (mcp-integration/) / RAG Index
        ↓
Structured LLM or Local Ollama Reasoning
        ↓
Verified Course Guidance & Tool Response
```

---

# 📊 System Evaluation

The MCP Course Advisor is evaluated using:

## MCP Tool Invocation Accuracy

Verifies that user queries trigger the correct MCP tools with valid arguments.

---

## Grounded Advisory Quality

Ensures course and policy answers reflect actual curriculum and document facts.

---

## Modular Extensibility

Confirms new MCP tools, RAG sources, and sub-agents integrate cleanly without breaking existing workflows.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, MCP integration modules, RAG pipelines, and agentic workflows are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- Dedicated Streamlit web portal for C-Clarke Institute students and academic advisors
- Live student enrollment, prerequisite checking, and timetable database MCP server
- Multi-turn persistent session memory per student profile
- Automated PDF syllabus ingestion pipeline
- Cloud deployment with Docker

---

# 👨‍💻 Developed By

 Model Context Protocol (MCP) + LangChain + RAG Application Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 14]

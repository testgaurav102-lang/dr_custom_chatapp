# LangGraph + MCP + FastAPI Document Agent

A production-ready, easy-to-understand template for building AI agents using:

- urlLangGraphhttps://langchain-ai.github.io/langgraph/
- urlFastAPIhttps://fastapi.tiangolo.com/
- Model Context Protocol (MCP) inspired tool registry
- Modular Python architecture
- Docker containerization
- Unit testing

This project demonstrates how to build a document-processing AI agent that can:

1. Read documents
2. Analyze document statistics
3. Summarize content
4. Generate detailed documentation

The codebase is intentionally simple so that beginners can understand it quickly and experienced developers can extend it easily.

---

# Table of Contents

1. Project Overview
2. Architecture
3. Folder Structure
4. File-by-File Explanation
5. Request Flow
6. Installation
7. Running the Application
8. API Usage
9. Docker Usage
10. Running Tests
11. How to Add New Tools
12. Production Recommendations

---

# Project Overview

The application exposes a REST API built with FastAPI.

When a request is sent:

1. FastAPI receives the request.
2. Service layer validates and forwards it.
3. Agent invokes a LangGraph workflow.
4. LangGraph selects the appropriate MCP tool.
5. Tool processes the document.
6. Response is returned to the client.

---

# Architecture

```text
Client Request
      ↓
FastAPI Route
      ↓
Service Layer
      ↓
Document Agent
      ↓
LangGraph Workflow
      ↓
MCP Tool Registry
      ↓
Selected Tool
      ↓
Response
```

---

# Folder Structure

```text
langgraph_mcp_fastapi_app/
├── app/
│   ├── agents/
│   │   ├── __init__.py
│   │   └── document_agent.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   │
│   ├── graphs/
│   │   ├── __init__.py
│   │   └── document_graph.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── document_service.py
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── document_reader.py
│   │   ├── document_analyzer.py
│   │   ├── summarizer.py
│   │   ├── document_writer.py
│   │   └── registry.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── docs/
│   └── architecture.md
│
├── tests/
│   └── test_api.py
│
├── uploads/
│   └── .gitkeep
│
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# File-by-File Explanation

## Root Files

### README.md
Comprehensive project documentation.

### requirements.txt
Python dependencies required to run the application.

### .env.example
Example environment variables.

### Dockerfile
Instructions to build a Docker image.

### docker-compose.yml
Runs the application using Docker Compose.

---

## app/main.py
Application entry point.

Responsibilities:
- Creates FastAPI application
- Loads configuration
- Registers API routes

---

# app/core

## config.py
Loads application settings from environment variables using Pydantic Settings.

Settings include:
- APP_NAME
- APP_VERSION
- MODEL_NAME
- OPENAI_API_KEY

---

# app/models

## schemas.py
Defines request and response models.

### DocumentRequest
```json
{
  "content": "text to process",
  "task": "summarize"
}
```

### DocumentResponse
```json
{
  "task": "summarize",
  "result": "summary output"
}
```

---

# app/api

## routes.py
Defines REST endpoints.

### POST /api/v1/documents/process
Processes content using the selected task.

---

# app/services

## document_service.py
Contains business logic and acts as an abstraction layer between API and Agent.

---

# app/agents

## document_agent.py
Wrapper around LangGraph workflow.

Responsibilities:
- Initialize graph
- Execute workflow
- Return final result

---

# app/graphs

## document_graph.py
Defines the LangGraph workflow.

### Graph State
- content
- task
- result

### process_node()
Selects the appropriate tool based on task.

### build_graph()
Creates and compiles the LangGraph state machine.

---

# app/tools

## base.py
Abstract base class for all tools.

## document_reader.py
Returns cleaned document content.

## document_analyzer.py
Calculates:
- Character count
- Word count
- Line count

## summarizer.py
Generates a simple summary using the first few sentences.

## document_writer.py
Creates structured Markdown documentation.

## registry.py
Implements an MCP-inspired tool registry.

Available tools:
- read
- analyze
- summarize
- write_docs

---

# docs

## architecture.md
High-level architecture notes.

---

# tests

## test_api.py
Unit test for the document processing API.

---

# uploads

Stores uploaded documents in future enhancements.

---

# Request Flow in Detail

## Example Request

```json
{
  "content": "LangGraph is a framework for building AI workflows.",
  "task": "summarize"
}
```

## Execution Steps

1. Request reaches `/api/v1/documents/process`
2. `routes.py` calls `DocumentService`
3. `DocumentService` calls `DocumentAgent`
4. `DocumentAgent` invokes LangGraph
5. `document_graph.py` chooses `summarizer`
6. `SummarizerTool` processes content
7. Result is returned as JSON

---

# Installation

## 1. Create Virtual Environment

```bash
python -m venv .venv
```

## 2. Activate Virtual Environment

### Windows
```bash
.venv\Scripts\activate
```

### Linux / macOS
```bash
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Create Environment File

```bash
cp .env.example .env
```

On Windows:
```powershell
copy .env.example .env
```

---

# Running the Application

Start the API server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- http://localhost:8000
- http://localhost:8000/docs
- http://localhost:8000/redoc

---

# API Usage

## Summarize Document

```bash
curl -X POST "http://localhost:8000/api/v1/documents/process" \
-H "Content-Type: application/json" \
-d '{
  "content": "LangGraph is a framework for building stateful AI workflows.",
  "task": "summarize"
}'
```

## Analyze Document

Use:

```json
{
  "content": "Your text here",
  "task": "analyze"
}
```

## Generate Documentation

Use:

```json
{
  "content": "Project details...",
  "task": "write_docs"
}
```

---

# Docker Usage

## Build and Run

```bash
docker-compose up --build
```

Or manually:

```bash
docker build -t document-agent .
docker run -p 8000:8000 --env-file .env document-agent
```

---

# Running Tests

```bash
pytest -v
```

---

# How to Add a New Tool

## Step 1: Create Tool File

Create `app/tools/keyword_extractor.py`

```python
from app.tools.base import BaseTool

class KeywordExtractorTool(BaseTool):
    name = "keyword_extractor"

    def run(self, content: str) -> str:
        words = content.split()
        return ", ".join(sorted(set(words[:10])))
```

## Step 2: Register Tool

Update `app/tools/registry.py`

```python
"keywords": KeywordExtractorTool(),
```

## Step 3: Update Task Map

In `app/graphs/document_graph.py`

```python
"keywords": "keywords",
```

## Step 4: Use API

```json
{
  "content": "AI and machine learning...",
  "task": "keywords"
}
```

---

# Production Recommendations

For enterprise-grade deployments, consider adding:

- Real LLM integration using urlOpenAI APIhttps://platform.openai.com/docs/overview
- PDF and DOCX support
- Authentication and authorization
- Rate limiting
- Logging and monitoring
- Background jobs
- Database persistence
- CI/CD pipelines
- Kubernetes deployment

---

# Why This Architecture Is Effective

- Clear separation of concerns
- Highly modular
- Easy to test
- Easy to extend
- Suitable for small and large projects
- Beginner-friendly

---

# Learning Objectives

By studying this project, you will understand:

- FastAPI application design
- LangGraph workflows
- MCP-inspired tool systems
- Agent abstraction patterns
- Docker-based deployment
- Unit testing strategies

---

# License

Use this project as a starting point for your own AI applications.

# AI Policy & Compliance Assistant

An enterprise-grade AI assistant that uses Retrieval-Augmented Generation (RAG), vector databases, and agentic workflows to help organizations retrieve policy information, validate compliance requirements, analyze regulatory risks, and generate audit reports.

## Features

- **Policy Search** -- Semantic search across internal policies, SOPs, security standards, and governance frameworks
- **Compliance Validation** -- Analyze releases, deployments, and workflows against policy requirements
- **Risk Assessment** -- Generate compliance risk scores with severity classifications and mitigation suggestions
- **Audit Reports** -- Create executive summaries, evidence reports, and compliance checklists
- **Conversational Queries** -- Ask natural-language questions about encryption, accessibility, approvals, and more
- **Source Citations** -- Every answer is grounded in retrieved policy documents with traceable citations

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, FastAPI, SQLAlchemy, Pydantic |
| Frontend | Next.js, React, TailwindCSS |
| RAG Pipeline | LangChain, sentence-transformers |
| Vector Database | Qdrant |
| Database | PostgreSQL |
| LLM Providers | OpenAI, Anthropic Claude, Ollama |
| Deployment | Docker, docker-compose |
| CI/CD | GitHub Actions |

## Quick Start

### Prerequisites

- Docker and docker-compose
- Python 3.11+
- Node.js 18+ (for frontend)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/AI-Policy-Compliance-Assistant.git
   cd AI-Policy-Compliance-Assistant
   ```

2. Copy the environment file and configure it:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and settings
   ```

3. Start all services:
   ```bash
   docker-compose -f deployment/docker-compose.yml up -d
   ```

4. Seed the sample knowledge base:
   ```bash
   python scripts/seed_knowledge_base.py
   ```

5. Open the application:
   - Backend API: http://localhost:8000/docs
   - Streamlit MVP: http://localhost:8501
   - Qdrant Dashboard: http://localhost:6333/dashboard

## Project Structure

```
├── backend/                  # FastAPI backend (Python)
│   ├── src/app/
│   │   ├── api/              # HTTP endpoints
│   │   ├── agents/           # AI agent orchestration
│   │   ├── core/             # Logging, security, errors
│   │   ├── db/               # Database models & engine
│   │   ├── embeddings/       # Embedding provider abstraction
│   │   ├── ingestion/        # Document parsing & chunking
│   │   ├── llm/              # LLM provider abstraction
│   │   ├── rag/              # Retrieval & generation pipeline
│   │   ├── repositories/     # Data access layer
│   │   ├── schemas/          # Pydantic models
│   │   └── services/         # Business logic
│   └── tests/
├── frontend/                 # Next.js frontend
├── streamlit_app/            # Streamlit MVP frontend
├── sample_knowledge_base/    # Enterprise policy documents
├── sample_scenarios/         # Test compliance scenarios
├── evaluation/               # RAG evaluation framework
├── deployment/               # Docker & compose files
├── scripts/                  # Utility scripts
└── docs/                     # Documentation
```

## Development

### Backend

```bash
cd backend
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

### Running Tests

```bash
cd backend
pytest --cov=app
```

### Linting

```bash
ruff check backend/
ruff format backend/
```

## License

MIT

# CommunityHub

**A Multi-Agent AI Community Club Network**

> Demonstrating multi-agent orchestration, MCP tools, RAG, and cost-optimized LLM usage.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Overview

CommunityHub is a **production-grade multi-agent AI system** for managing community clubs and memberships. Members can belong to multiple clubs (Sports, Reading, Tech, etc.), and the system uses AI to:

- **Extract profiles** from unstructured text/voice input
- **Match members** to clubs using RAG (semantic search)
- **Generate insights** about club health and engagement
- **Answer questions** via conversational chat interface

### Key Skills Demonstrated

| Skill | Implementation |
|-------|----------------|
| **Multi-Agent Architecture** | 4 LLM-powered agents with distinct responsibilities |
| **MCP Protocol** | 20+ tools for members, clubs, RAG operations |
| **RAG** | Semantic search over member interests using Qdrant |
| **Cost Optimization** | Local → Groq → OpenAI model tiering |
| **Configuration-Driven** | Plug-and-play providers via config.yaml |
| **Modern UI** | React.js + D3.js network visualization |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                       REACT FRONTEND                             │
│   Dashboard │ Clubs │ Members │ Network (D3) │ Chat             │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
┌─────────────────────────────────▼───────────────────────────────┐
│                      FASTAPI BACKEND                             │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
┌─────────────────────────────────▼───────────────────────────────┐
│                       AGENT LAYER                                │
│   IntakeAgent │ MatchmakerAgent │ InsightsAgent │ ChatAgent     │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
┌─────────────────────────────────▼───────────────────────────────┐
│                       MCP TOOLS                                  │
│   member_tools │ club_tools │ rag_tools │ insight_tools         │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
┌─────────────────────────────────▼───────────────────────────────┐
│                       DATA LAYER                                 │
│   SQLite (Members, Clubs) │ GraphLite (Relations) │ Qdrant (RAG)│
└─────────────────────────────────────────────────────────────────┘
```

---

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend)
- Ollama (for local LLM)
- Qdrant (for vector search)

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/community-hub.git
cd community-hub

# Set up environment
cp .env.example .env
# Edit .env with your API keys

# Install Python dependencies
uv sync

# Start Ollama (if using local models)
ollama pull qwen3:8b

# Start Qdrant (Docker)
docker run -p 6333:6333 qdrant/qdrant

# Run backend
uv run python -m backend.src.main

# In another terminal, run frontend
cd frontend
npm install
npm run dev
```

### Configuration

Edit `config.yaml` to switch providers:

```yaml
# Speech-to-Text: local_whisper | groq_whisper | openai_whisper
stt:
  provider: local_whisper

# LLM: ollama | groq | openai
llm:
  provider: ollama

# Embeddings: local | openai | ollama
embeddings:
  provider: local
```

**No code changes needed** - just update config and restart.

---

## Features

### Agents

| Agent | Purpose |
|-------|---------|
| **IntakeAgent** | Extract member profiles from text/voice |
| **MatchmakerAgent** | Suggest clubs based on interests (RAG) |
| **InsightsAgent** | Generate engagement reports |
| **ChatAgent** | Multi-turn conversational Q&A |

### Club Types

- **Sports** - Volleyball, Badminton, Running, etc.
- **Reading** - Book clubs with genre focus
- **Tech** - Coding, AI, DevOps groups
- **Social** - Networking, events, outings
- **Hobby** - Photography, cooking, gardening
- **Professional** - Industry networking, mentorship

### STT Providers (Plug & Play)

| Provider | Cost | Speed |
|----------|------|-------|
| Local Whisper | Free | Medium |
| Groq Whisper | ~$0.001/min | Fast |
| OpenAI Whisper | ~$0.006/min | Fast |

### LLM Providers (Plug & Play)

| Provider | Cost | Use Case |
|----------|------|----------|
| Ollama (local) | Free | Development |
| Groq | ~$0.001/1K tokens | Fast inference |
| OpenAI | ~$0.01/1K tokens | High accuracy |

---

## Project Structure

```
community-hub/
├── backend/
│   └── src/
│       ├── agents/         # AI agents
│       ├── config/         # Configuration loader
│       ├── services/       # Business logic
│       ├── mcp/            # MCP tool servers
│       ├── models/         # Data models
│       └── db/             # Database
├── frontend/
│   └── src/
│       ├── components/     # React components
│       └── ...
├── config.yaml             # App configuration
├── .env.example            # Environment template
└── pyproject.toml          # Dependencies
```

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | React.js, D3.js, TailwindCSS |
| Backend | FastAPI, Python 3.11+ |
| Agents | Google ADK, LiteLLM |
| MCP | FastMCP |
| Database | SQLite, GraphLite |
| Vector Store | Qdrant |
| STT | Whisper (local/Groq/OpenAI) |

---

## Author

**Shrinivas Deshpande**

- GitHub: [@shdeshpa](https://github.com/shdeshpa)
- LinkedIn: [Connect](https://linkedin.com/in/shrinivas-deshpande)

---

## License

MIT License - see [LICENSE](LICENSE) for details.

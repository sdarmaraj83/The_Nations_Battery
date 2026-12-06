# Free-Tier AI Orchestrator

A complete AI application platform using only free-tier services. Features multi-provider LLM routing, RAG, document intelligence pipelines, evaluation, and orchestration - all at $0/month.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    FREE-AI-ORCHESTRATOR                         │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │   CLI/API    │  │ Orchestration│  │   Evaluation         │  │
│  │  (FastAPI)   │  │  (Prefect)   │  │  (kilo-eval)         │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│         │                │                     │                │
│         ▼                ▼                     ▼                │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    SERVICES LAYER                         │  │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌────────────────┐  │  │
│  │  │  LLM    │ │ Embed   │ │ Vector  │ │  Guardrails/   │  │  │
│  │  │ Router  │ │ dings   │ │ DB      │ │  Eval          │  │  │
│  │  └─────────┘ └─────────┘ └─────────┘ └────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│         │                │                │                    │
│         ▼                ▼                ▼                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    PROVIDERS (FREE TIER)                  │  │
│  │  Groq  Together  OpenRouter  Ollama  Jina  Voyage  Qdrant │  │
│  │  Prefect  Supabase  Upstash  Meilisearch  Langfuse        │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Free Tier Services Used

| Category | Service | Free Limit |
|----------|---------|------------|
| **LLM** | Groq | 14,400 req/day, 30 RPM |
| **LLM** | Together.ai | $1 credit (~1M tokens) |
| **LLM** | OpenRouter | ~100 req/day free models |
| **LLM** | Ollama (local) | Unlimited (your GPU) |
| **Embeddings** | Jina AI | 1M tokens/month |
| **Embeddings** | Voyage AI | 200M tokens (one-time) |
| **Embeddings** | Local MiniLM | Unlimited |
| **Vector DB** | Qdrant Cloud | 1GB (~1M vectors) |
| **Vector DB** | Chroma Local | Unlimited |
| **Orchestration** | Prefect Cloud | 20K task runs/month |
| **Database** | Supabase | 500MB Postgres |
| **Cache/Queue** | Upstash Redis | 10K req/day |
| **Search** | Meilisearch | 10K docs |
| **Observability** | Langfuse (self-host) | Unlimited |

## Quick Start

### 1. Install Dependencies

```bash
cd free-ai-orchestrator
pip install -e .
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your free API keys:
# - GROQ_API_KEY (https://console.groq.com)
# - TOGETHER_API_KEY (https://api.together.xyz)
# - OPENROUTER_API_KEY (https://openrouter.ai)
# - JINA_API_KEY (https://jina.ai)
# - VOYAGE_API_KEY (https://voyageai.com)
# - QDRANT_URL + QDRANT_API_KEY (https://cloud.qdrant.io)
# - PREFECT_API_KEY (https://prefect.cloud)
```

### 3. Start Local Services (Optional)

```bash
# Start Ollama, Chroma, Redis locally
docker-compose up -d ollama chroma redis

# Pull local models
docker exec -it ollama ollama pull llama3.1:70b
docker exec -it ollama ollama pull deepseek-r1:70b
```

### 4. Run the Orchestrator

```bash
# Interactive chat with LLM
orchestrator chat --chain llm_fast

# Document intelligence pipeline
orchestrator pipeline docs/proposal.pdf

# Batch process multiple documents
orchestrator batch "doc1.pdf,doc2.pdf,doc3.pdf"

# RAG search
orchestrator rag "What are the risks?"

# Run kilo CLI command
orchestrator kilo "analyze this proposal" --worktree eval-1
```

### 5. Start API Server

```bash
uvicorn api.main:app --reload
# Visit http://localhost:8000/docs for Swagger UI
```

## CLI Commands

```bash
# Chat with different model chains
orchestrator chat --chain llm_fast      # Groq -> Together -> OpenRouter -> Ollama
orchestrator chat --chain llm_smart     # Together 405B -> Groq Mixtral -> OpenRouter -> Ollama
orchestrator chat --chain llm_reasoning # DeepSeek R1 -> Together 405B
orchestrator chat --chain llm_local_only # Ollama only

# Document pipeline (analyze -> evaluate -> store -> synthesize)
orchestrator pipeline docs/proposal.pdf --collection my_docs --tasks "summarize,extract_key_points,identify_risks"

# Batch processing
orchestrator batch "doc1.pdf,doc2.pdf,doc3.pdf"

# RAG search
orchestrator rag "pricing details" --collection my_docs -k 10

# Kilo CLI integration
orchestrator kilo "summarize the document" --worktree eval-summary
```

## API Endpoints

```bash
# Chat
POST /chat
{"message": "Hello", "chain": "llm_fast", "stream": true}

# RAG Search
POST /rag
{"query": "risks", "collection": "documents", "k": 5}

# Document Pipeline
POST /pipeline
{"document_path": "docs/proposal.pdf", "collection": "documents"}

# Check Pipeline Status
GET /pipeline/{run_id}

# Upload Document
POST /upload (multipart/form-data)

# Health Check
GET /health
```

## Provider Fallback Chains

The system automatically falls back through providers:

```
llm_fast:       Groq 70B -> Together 70B -> OpenRouter 70B -> Ollama 70B
llm_smart:      Together 405B -> Groq Mixtral -> OpenRouter Gemma -> Ollama 72B
llm_reasoning:  Ollama DeepSeek R1 -> Together 405B
llm_local_only: Ollama 70B -> Ollama 72B

embeddings:     Voyage -> Jina -> Local MiniLM
vector_db:      Qdrant Cloud -> Chroma Local
orchestration:  Prefect Cloud -> Prefect Local
```

## Evaluation (kilo-eval)

Every response can be evaluated:

```python
from services.evaluation import KiloEval

evaluator = KiloEval()
result = evaluator.evaluate("Summarize the doc", "The doc says...")

print(f"Passed: {result.overall_pass}")
print(f"Score: {result.overall_score}")
print(f"Issues: {result.results}")
```

Default checks: PII detection, profanity, length, JSON validity, citations.
LLM judges (when enabled): factual accuracy, completeness, actionable advice, security.

## Project Structure

```
free-ai-orchestrator/
├── config/
│   └── providers.yaml          # All free-tier service config
├── services/
│   ├── llm_router.py           # Multi-provider LLM with fallback
│   ├── embeddings.py           # Multi-provider embeddings
│   ├── vector_db.py            # Qdrant/Chroma abstraction
│   ├── kilo_cli.py             # Kilo CLI integration
│   └── evaluation.py           # kilo-eval integration
├── orchestration/
│   └── flows.py                # Prefect flows for pipelines
├── api/
│   └── main.py                 # FastAPI application
├── eval/
│   └── rules.yaml              # kilo-eval rules
├── cli/
│   └── main.py                 # CLI entry point
├── docker-compose.yml          # Local services (Ollama, Chroma, etc.)
├── pyproject.toml
└── .env.example
```

## Adding New Providers

1. Add provider config to `config/providers.yaml`
2. Add to appropriate chain in `config/providers.yaml`
3. The router automatically picks up new providers

## Monitoring & Observability

- **Prefect UI**: `prefect server start` -> http://localhost:4200
- **Langfuse**: `docker-compose up langfuse` -> http://localhost:3000
- **Logs**: Check `./logs/` for kilo-eval results

## Production Considerations

| Need | Free Tier | Paid Upgrade |
|------|-----------|--------------|
| >500 analyses/day | Groq limit | Groq paid ($0.27/M tokens) |
| >1M vectors | Qdrant 1GB | Qdrant Cloud ($25/mo) or self-host |
| >20K pipelines/mo | Prefect limit | Prefect Cloud ($450/mo) or self-host |
| >500MB DB | Supabase limit | Supabase ($25/mo) or Neon/PlanetScale |
| Custom domain/SSL | Cloudflare/Vercel free | Free |

## License

MIT
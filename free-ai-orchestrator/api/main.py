"""FastAPI application with free-tier services."""
from __future__ import annotations
from fastapi import FastAPI, BackgroundTasks, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid
import os
from pathlib import Path

from services.llm_router import LLMRouter
from services.embeddings import EmbeddingService
from services.vector_db import VectorDB
from orchestration.flows import document_intelligence_pipeline

app = FastAPI(title="Free-Tier AI Orchestrator", version="1.0.0")

# Initialize services
llm = LLMRouter()
embedder = EmbeddingService()
vectordb = VectorDB()

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    chain: str = "llm_fast"  # llm_fast, llm_smart, llm_reasoning, llm_local_only
    stream: bool = False
    max_tokens: Optional[int] = None
    temperature: float = 0.7


class RAGRequest(BaseModel):
    query: str
    collection: str = "documents"
    k: int = 5
    chain: str = "embeddings_default"


class PipelineRequest(BaseModel):
    document_path: str
    collection: str = "documents"
    tasks: Optional[List[str]] = None


class PipelineStatus(BaseModel):
    run_id: str
    status: str
    result: Optional[dict] = None


# In-memory job store (use Redis in production)
jobs = {}


@app.post("/chat")
async def chat(req: ChatRequest):
    """Chat with LLM using free-tier providers."""
    messages = [{"role": "user", "content": req.message}]

    if req.stream:
        from fastapi.responses import StreamingResponse
        async def gen():
            async for chunk in llm.stream(messages, req.chain,
                                         max_tokens=req.max_tokens,
                                         temperature=req.temperature):
                yield f"data: {chunk}\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(gen(), media_type="text/event-stream")

    response = await llm.chat(messages, req.chain,
                             max_tokens=req.max_tokens,
                             temperature=req.temperature)
    return {"response": response, "chain": req.chain}


@app.post("/rag")
async def rag_search(req: RAGRequest):
    """RAG search with embeddings + vector DB."""
    query_emb = await embedder.embed([req.query])
    results = vectordb.search(req.collection, query_emb[0], req.k)

    formatted = []
    for r in results:
        if hasattr(r, 'payload'):
            formatted.append({
                "text": r.payload.get("text", ""),
                "score": r.score,
                "metadata": {k: v for k, v in r.payload.items() if k != "text"}
            })
        elif isinstance(r, dict):
            formatted.append(r)

    return {"results": formatted, "collection": req.collection}


@app.post("/pipeline")
async def run_pipeline(background: BackgroundTasks, req: PipelineRequest):
    """Start document intelligence pipeline."""
    run_id = str(uuid.uuid4())
    jobs[run_id] = {"status": "running", "result": None}

    async def run():
        try:
            result = await document_intelligence_pipeline(
                req.document_path,
                req.collection,
                req.tasks
            )
            jobs[run_id] = {"status": "completed", "result": result}
        except Exception as e:
            jobs[run_id] = {"status": "failed", "result": {"error": str(e)}}

    background.add_task(run)
    return {"run_id": run_id, "status": "started"}


@app.get("/pipeline/{run_id}")
async def get_pipeline_status(run_id: str):
    if run_id not in jobs:
        raise HTTPException(404, "Run not found")
    return jobs[run_id]


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload document for processing."""
    upload_dir = Path("./uploads")
    upload_dir.mkdir(exist_ok=True)

    doc_id = str(uuid.uuid4())
    path = upload_dir / f"{doc_id}_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    return {"document_id": doc_id, "path": str(path), "filename": file.filename}


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "services": {
            "llm": "ready",
            "embeddings": "ready",
            "vector_db": "ready",
            "orchestration": "ready"
        }
    }


# Cleanup on shutdown
@app.on_event("shutdown")
async def shutdown():
    await llm.close()
"""Prefect flows for document intelligence pipeline."""
from __future__ import annotations
from prefect import flow, task, get_run_logger
from prefect.task_runners import ConcurrentTaskRunner
from typing import List, Dict
import json

# Import services
from services.llm_router import LLMRouter
from services.embeddings import EmbeddingService
from services.vector_db import VectorDB
from services.kilo_cli import KiloCLI
from services.evaluation import KiloEval

# Initialize services (singleton pattern)
llm = LLMRouter()
embedder = EmbeddingService()
vectordb = VectorDB()
kilo = KiloCLI()
evaluator = KiloEval()


@task(retries=2, retry_delay_seconds=10, timeout_seconds=300)
def kilo_analyze(doc_path: str, task_type: str, worktree: str = None) -> Dict:
    """Run Kilo analysis task."""
    logger = get_run_logger()
    prompt = f"{task_type} the document at {doc_path}"

    if worktree:
        output = kilo.run(prompt, worktree=worktree)
    else:
        output = kilo.run(prompt)

    logger.info(f"Completed {task_type} for {doc_path}")
    return {"task": task_type, "output": output, "prompt": prompt}


@task(retries=1, timeout_seconds=60)
def evaluate_output(prompt: str, response: str) -> Dict:
    """Run kilo-eval on response."""
    result = evaluator.evaluate(prompt, response)
    return {
        "passed": result.overall_pass,
        "score": result.overall_score,
        "issues": [r["message"] for r in result.results if not r["passed"]]
    }


@task
def store_results(collection: str, results: List[Dict]) -> int:
    """Embed and store results in vector DB."""
    texts = [r["output"] for r in results]
    metadatas = [{"task": r["task"], "eval_score": r.get("eval", {}).get("score", 0)}
                 for r in results]

    embeddings = embedder.embed(texts)
    vectordb.ensure_collection(collection, len(embeddings[0]))
    vectordb.upsert(collection, texts, embeddings, metadatas)

    return len(texts)


@flow(task_runner=ConcurrentTaskRunner(), name="document-intelligence")
async def document_intelligence_pipeline(
    doc_path: str,
    collection: str = "documents",
    tasks: List[str] = None
) -> Dict:
    """Main pipeline: analyze -> evaluate -> store -> synthesize."""
    logger = get_run_logger()
    tasks = tasks or ["summarize", "extract_key_points", "identify_risks", "extract_entities"]

    logger.info(f"Starting pipeline for {doc_path}")

    # Parallel analysis tasks
    analyze_tasks = [kilo_analyze.submit(doc_path, t, worktree=f"eval-{t}") for t in tasks]
    analyze_results = [t.result() for t in analyze_tasks]

    # Evaluate each (parallel)
    eval_tasks = [evaluate_output.submit(r["prompt"], r["output"]) for r in analyze_results]
    eval_results = [t.result() for t in eval_tasks]

    # Combine results
    combined = []
    for a, e in zip(analyze_results, eval_results):
        combined.append({**a, "eval": e})

    # Store in vector DB
    stored = store_results.submit(collection, combined).result()

    # Synthesize final report
    synthesis_prompt = f"Synthesize these analyses into a final report:\n\n" + \
        "\n\n".join(f"{r['task'].upper()}:\n{r['output']}" for r in combined)

    final_output = kilo.run(synthesis_prompt, worktree="eval-synthesis")
    final_eval = evaluate_output.submit(synthesis_prompt, final_output).result()

    logger.info(f"Pipeline complete. Final score: {final_eval['score']}")

    return {
        "document": doc_path,
        "analyses": {r["task"]: r["output"] for r in combined},
        "evaluations": {r["task"]: r["eval"] for r in combined},
        "final_report": final_output,
        "final_evaluation": final_eval,
        "stored_count": stored
    }


@flow(name="batch-document-processing")
async def batch_pipeline(doc_paths: List[str], collection: str = "documents") -> List[Dict]:
    """Process multiple documents in parallel."""
    return await document_intelligence_pipeline.map(doc_paths, collection=collection)


# CLI entry point
if __name__ == "__main__":
    import sys
    doc = sys.argv[1] if len(sys.argv) > 1 else "docs/proposal.pdf"
    result = document_intelligence_pipeline(doc)
    print(json.dumps(result, indent=2, default=str))
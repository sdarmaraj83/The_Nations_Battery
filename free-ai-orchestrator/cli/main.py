"""CLI entry point for the orchestrator."""
from __future__ import annotations
import asyncio
import sys
import argparse
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestration.flows import document_intelligence_pipeline, batch_pipeline
from services.llm_router import LLMRouter
from services.embeddings import EmbeddingService
from services.vector_db import VectorDB
from services.kilo_cli import KiloCLI


def cmd_chat(args):
    """Interactive chat with LLM."""
    llm = LLMRouter()

    print(f"Chat mode (chain: {args.chain}). Type 'exit' to quit.")
    while True:
        try:
            user = input("\n> ").strip()
            if user.lower() in ('exit', 'quit'):
                break
            if not user:
                continue

            if args.stream:
                async def stream():
                    async for chunk in llm.stream(
                        [{"role": "user", "content": user}],
                        args.chain
                    ):
                        print(chunk, end="", flush=True)
                    print()
                asyncio.run(stream())
            else:
                response = asyncio.run(llm.chat(
                    [{"role": "user", "content": user}],
                    args.chain
                ))
                print(f"\n{response}")
        except KeyboardInterrupt:
            break
    asyncio.run(llm.close())


def cmd_pipeline(args):
    """Run document intelligence pipeline."""
    result = asyncio.run(document_intelligence_pipeline(
        args.document,
        collection=args.collection,
        tasks=args.tasks.split(",") if args.tasks else None
    ))
    import json
    print(json.dumps(result, indent=2, default=str))


def cmd_batch(args):
    """Run batch pipeline on multiple documents."""
    docs = [d.strip() for d in args.documents.split(",")]
    results = asyncio.run(batch_pipeline(docs, args.collection))
    import json
    print(json.dumps(results, indent=2, default=str))


def cmd_rag(args):
    """RAG search."""
    embedder = EmbeddingService()
    vectordb = VectorDB()

    query_emb = asyncio.run(embedder.embed([args.query]))
    results = vectordb.search(args.collection, query_emb[0], args.k)

    for i, r in enumerate(results):
        if hasattr(r, 'payload'):
            print(f"{i+1}. [{r.score:.3f}] {r.payload.get('text', '')[:200]}...")
        else:
            print(f"{i+1}. {r}")


def cmd_kilo(args):
    """Run kilo CLI command."""
    kilo = KiloCLI()
    output = kilo.run(args.prompt, worktree=args.worktree, model=args.model)
    print(output)


def main():
    parser = argparse.ArgumentParser(prog="orchestrator", description="Free-tier AI Orchestrator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Chat
    p_chat = subparsers.add_parser("chat", help="Interactive chat")
    p_chat.add_argument("--chain", default="llm_fast",
                       choices=["llm_fast", "llm_smart", "llm_reasoning", "llm_local_only"])
    p_chat.add_argument("--stream", action="store_true")
    p_chat.set_defaults(func=cmd_chat)

    # Pipeline
    p_pipe = subparsers.add_parser("pipeline", help="Run document pipeline")
    p_pipe.add_argument("document", help="Path to document")
    p_pipe.add_argument("--collection", default="documents")
    p_pipe.add_argument("--tasks", help="Comma-separated tasks")
    p_pipe.set_defaults(func=cmd_pipeline)

    # Batch
    p_batch = subparsers.add_parser("batch", help="Batch process documents")
    p_batch.add_argument("documents", help="Comma-separated document paths")
    p_batch.add_argument("--collection", default="documents")
    p_batch.set_defaults(func=cmd_batch)

    # RAG
    p_rag = subparsers.add_parser("rag", help="Search vector DB")
    p_rag.add_argument("query", help="Search query")
    p_rag.add_argument("--collection", default="documents")
    p_rag.add_argument("-k", type=int, default=5)
    p_rag.set_defaults(func=cmd_rag)

    # Kilo
    p_kilo = subparsers.add_parser("kilo", help="Run kilo CLI")
    p_kilo.add_argument("prompt", help="Prompt for kilo")
    p_kilo.add_argument("--worktree", help="Worktree name")
    p_kilo.add_argument("--model", help="Model to use")
    p_kilo.set_defaults(func=cmd_kilo)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
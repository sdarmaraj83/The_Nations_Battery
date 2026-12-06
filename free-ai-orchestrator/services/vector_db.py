"""Vector database abstraction (Qdrant Cloud + Chroma Local)."""
from __future__ import annotations
import os
import uuid
from typing import List, Dict, Optional
from pathlib import Path


class VectorDB:
    def __init__(self, config_path: str = "config/providers.yaml"):
        import yaml
        with open(config_path) as f:
            self.config = yaml.safe_load(f)
        self._init_clients()

    def _init_clients(self):
        self.clients = {}

        # Qdrant Cloud
        qdrant_cfg = self.config.get("vector_databases", {}).get("qdrant_cloud", {})
        if qdrant_cfg.get("enabled") and os.getenv(qdrant_cfg.get("url_env")):
            from qdrant_client import QdrantClient
            self.clients["qdrant_cloud"] = QdrantClient(
                url=os.getenv(qdrant_cfg["url_env"]),
                api_key=os.getenv(qdrant_cfg.get("api_key_env"))
            )

        # Chroma Local
        chroma_cfg = self.config.get("vector_databases", {}).get("chroma_local", {})
        if chroma_cfg.get("enabled"):
            try:
                import chromadb
                self.clients["chroma_local"] = chromadb.PersistentClient(
                    path=chroma_cfg.get("path", "./data/chroma")
                )
            except ImportError:
                pass

    def get_chain(self) -> list[str]:
        return self.config.get("chains", {}).get("vector_db_default", [])

    def ensure_collection(self, name: str, dim: int):
        for db_name in self.get_chain():
            if db_name not in self.clients:
                continue
            client = self.clients[db_name]
            try:
                if db_name == "qdrant_cloud":
                    from qdrant_client.models import Distance, VectorParams
                    collections = client.get_collections().collections
                    if name not in [c.name for c in collections]:
                        client.create_collection(
                            collection_name=name,
                            vectors_config=VectorParams(size=dim, distance=Distance.COSINE)
                        )
                elif db_name == "chroma_local":
                    collections = client.list_collections()
                    if name not in [c.name for c in collections]:
                        client.create_collection(name=name)
            except Exception as e:
                print(f"Collection ensure failed on {db_name}: {e}")

    def upsert(self, collection: str, texts: List[str], embeddings: List[List[float]],
               metadatas: List[Dict] = None):
        metadatas = metadatas or [{}] * len(texts)

        for db_name in self.get_chain():
            if db_name not in self.clients:
                continue
            client = self.clients[db_name]
            try:
                if db_name == "qdrant_cloud":
                    from qdrant_client.models import PointStruct
                    points = [
                        PointStruct(
                            id=str(uuid.uuid4()),
                            vector=emb,
                            payload={"text": txt, **meta}
                        )
                        for txt, emb, meta in zip(texts, embeddings, metadatas)
                    ]
                    client.upsert(collection_name=collection, points=points)

                elif db_name == "chroma_local":
                    col = client.get_collection(collection)
                    col.add(
                        ids=[str(uuid.uuid4()) for _ in texts],
                        documents=texts,
                        embeddings=embeddings,
                        metadatas=metadatas
                    )
            except Exception as e:
                print(f"Upsert failed on {db_name}: {e}")

    def search(self, collection: str, query_vector: List[float], limit: int = 5):
        for db_name in self.get_chain():
            if db_name not in self.clients:
                continue
            client = self.clients[db_name]
            try:
                if db_name == "qdrant_cloud":
                    return client.search(
                        collection_name=collection,
                        query_vector=query_vector,
                        limit=limit,
                        with_payload=True
                    )
                elif db_name == "chroma_local":
                    col = client.get_collection(collection)
                    return col.query(
                        query_embeddings=[query_vector],
                        n_results=limit
                    )
            except Exception as e:
                print(f"Search failed on {db_name}: {e}")
        return []
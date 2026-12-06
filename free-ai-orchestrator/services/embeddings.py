"""Multi-provider embedding service with fallback."""
from __future__ import annotations
import os
import httpx
from typing import List
from pathlib import Path


class EmbeddingService:
    def __init__(self, config_path: str = "config/providers.yaml"):
        import yaml
        with open(config_path) as f:
            self.config = yaml.safe_load(f)
        self._local_model = None
        self._init_providers()

    def _init_providers(self):
        self.providers = {}
        for name, cfg in self.config.get("embedding_providers", {}).items():
            if not cfg.get("enabled", True):
                continue
            api_key = os.getenv(cfg.get("api_key_env", ""))
            if api_key or cfg.get("type") == "sentence_transformers":
                self.providers[name] = cfg

    def get_chain(self) -> list[str]:
        return self.config.get("chains", {}).get("embeddings_default", [])

    async def embed(self, texts: List[str], provider: str = None) -> List[List[float]]:
        chain = [provider] if provider else self.get_chain()

        for pname in chain:
            if pname not in self.providers:
                continue
            try:
                cfg = self.providers[pname]
                if cfg["type"] == "jina":
                    return await self._jina_embed(texts, cfg)
                elif cfg["type"] == "voyage":
                    return await self._voyage_embed(texts, cfg)
                elif cfg["type"] == "sentence_transformers":
                    return await self._local_embed(texts, cfg)
            except Exception as e:
                print(f"Embedding provider {pname} failed: {e}")
                continue
        raise RuntimeError("All embedding providers failed")

    async def _jina_embed(self, texts: List[str], cfg: dict) -> List[List[float]]:
        api_key = os.getenv(cfg["api_key_env"])
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                "https://api.jina.ai/v1/embeddings",
                headers={"Authorization": f"Bearer {api_key}"},
                json={"model": cfg["model"], "input": texts},
                timeout=60
            )
            resp.raise_for_status()
            return [d["embedding"] for d in resp.json()["data"]]

    async def _voyage_embed(self, texts: List[str], cfg: dict) -> List[List[float]]:
        api_key = os.getenv(cfg["api_key_env"])
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                "https://api.voyageai.com/v1/embeddings",
                headers={"Authorization": f"Bearer {api_key}"},
                json={"model": cfg["model"], "input": texts},
                timeout=60
            )
            resp.raise_for_status()
            return [d["embedding"] for d in resp.json()["data"]]

    async def _local_embed(self, texts: List[str], cfg: dict) -> List[List[float]]:
        if self._local_model is None:
            from sentence_transformers import SentenceTransformer
            self._local_model = SentenceTransformer(cfg["model"])
        return self._local_model.encode(texts).tolist()
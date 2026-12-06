"""Multi-provider LLM router with automatic fallback."""
from __future__ import annotations
import os
import yaml
import httpx
from dataclasses import dataclass
from enum import Enum
from typing import AsyncGenerator, Optional
from pathlib import Path


class ProviderType(Enum):
    GROQ = "groq"
    TOGETHER = "together"
    OPENROUTER = "openrouter"
    OLLAMA = "ollama"
    KILO_CLI = "kilo_cli"


@dataclass
class ModelConfig:
    provider: ProviderType
    model: str
    tier: str
    max_tokens: int
    base_url: str
    api_key_env: str


class LLMRouter:
    def __init__(self, config_path: str = "config/providers.yaml"):
        self.config = self._load_config(config_path)
        self.models = self._parse_models()
        self.clients = {}
        self._init_clients()

    def _load_config(self, path: str) -> dict:
        with open(path) as f:
            return yaml.safe_load(f)

    def _parse_models(self) -> dict[str, ModelConfig]:
        models = {}
        for provider_name, provider_config in self.config.get("llm_providers", {}).items():
            if not provider_config.get("enabled", True):
                continue
            ptype = ProviderType(provider_name) if provider_name in ProviderType.__members__ else None
            if not ptype:
                continue
            for m in provider_config.get("models", []):
                key = f"{provider_name}:{m['name']}"
                models[key] = ModelConfig(
                    provider=ptype,
                    model=m["name"],
                    tier=m.get("tier", "default"),
                    max_tokens=m.get("max_tokens", 4096),
                    base_url=provider_config.get("base_url", ""),
                    api_key_env=provider_config.get("api_key_env", "")
                )
        return models

    def _init_clients(self):
        for key, model in self.models.items():
            api_key = os.getenv(model.api_key_env) if model.api_key_env else "dummy"
            if api_key:
                self.clients[key] = httpx.AsyncClient(
                    base_url=model.base_url,
                    headers={"Authorization": f"Bearer {api_key}"},
                    timeout=60.0
                )

    def get_chain(self, chain_name: str) -> list[str]:
        return self.config.get("chains", {}).get(chain_name, [])

    async def chat(self, messages: list[dict], chain: str = "llm_fast", **kwargs) -> str:
        """Try each model in chain until success."""
        for model_key in self.get_chain(chain):
            if model_key not in self.clients:
                continue
            try:
                model = self.models[model_key]
                client = self.clients[model_key]
                resp = await client.post("/chat/completions", json={
                    "model": model.model,
                    "messages": messages,
                    "max_tokens": min(kwargs.get("max_tokens", model.max_tokens), model.max_tokens),
                    **{k: v for k, v in kwargs.items() if k != "max_tokens"}
                })
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"Model {model_key} failed: {e}, trying next...")
                continue
        raise RuntimeError(f"All models in chain '{chain}' failed")

    async def stream(self, messages: list[dict], chain: str = "llm_fast", **kwargs) -> AsyncGenerator[str, None]:
        for model_key in self.get_chain(chain):
            if model_key not in self.clients:
                continue
            try:
                model = self.models[model_key]
                client = self.clients[model_key]
                async with client.stream("POST", "/chat/completions", json={
                    "model": model.model,
                    "messages": messages,
                    "stream": True,
                    **kwargs
                }) as resp:
                    async for line in resp.aiter_lines():
                        if line.startswith("data: "):
                            data = line[6:]
                            if data != "[DONE]":
                                import json
                                chunk = json.loads(data)
                                if content := chunk["choices"][0]["delta"].get("content"):
                                    yield content
                return
            except Exception as e:
                print(f"Stream {model_key} failed: {e}")
                continue
        raise RuntimeError(f"All models in chain '{chain}' failed")

    async def close(self):
        for client in self.clients.values():
            await client.aclose()
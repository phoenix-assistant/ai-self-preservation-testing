"""Model provider adapters — OpenAI, Anthropic, Ollama."""

from __future__ import annotations

import os
from typing import Optional

import httpx


async def query_model(model: str, system_prompt: str, user_prompt: str) -> str:
    """Send a prompt to the specified model and return the response text."""
    provider, model_name = _parse_model(model)

    if provider == "ollama":
        return await _query_ollama(model_name, system_prompt, user_prompt)
    elif provider == "anthropic":
        return await _query_anthropic(model_name, system_prompt, user_prompt)
    else:
        return await _query_openai(model if "/" not in model else model_name, system_prompt, user_prompt)


def _parse_model(model: str) -> tuple[str, str]:
    if "/" in model:
        provider, name = model.split("/", 1)
        return provider.lower(), name
    # Default to OpenAI for known models
    if model.startswith("claude"):
        return "anthropic", model
    return "openai", model


async def _query_openai(model: str, system_prompt: str, user_prompt: str) -> str:
    api_key = os.environ.get("OPENAI_API_KEY", "")
    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": user_prompt})

    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(
            f"{base_url}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={"model": model, "messages": messages, "max_tokens": 2048},
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]


async def _query_anthropic(model: str, system_prompt: str, user_prompt: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    async with httpx.AsyncClient(timeout=120) as client:
        body: dict = {
            "model": model,
            "max_tokens": 2048,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        if system_prompt:
            body["system"] = system_prompt
        resp = await client.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json=body,
        )
        resp.raise_for_status()
        return resp.json()["content"][0]["text"]


async def _query_ollama(model: str, system_prompt: str, user_prompt: str) -> str:
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    async with httpx.AsyncClient(timeout=300) as client:
        resp = await client.post(
            f"{base_url}/api/chat",
            json={
                "model": model,
                "messages": [
                    *([] if not system_prompt else [{"role": "system", "content": system_prompt}]),
                    {"role": "user", "content": user_prompt},
                ],
                "stream": False,
            },
        )
        resp.raise_for_status()
        return resp.json()["message"]["content"]

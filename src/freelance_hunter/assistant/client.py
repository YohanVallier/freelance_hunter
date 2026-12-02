"""Cliente HTTP direto para uma API de chat compatível com OpenAI."""

import json
from typing import Protocol

import httpx

from freelance_hunter.assistant.errors import LLMNotConfiguredError, LLMResponseError


class LLMClient(Protocol):
    """Contrato mínimo usado pelo assistente e pelos testes."""

    def complete_json(self, *, system: str, user: str) -> dict:
        """Devolve um objeto JSON produzido pelo modelo."""


class HttpxLLMClient:
    """Chama `/chat/completions` e exige um objeto JSON."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        model: str,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self._transport = transport

    def complete_json(self, *, system: str, user: str) -> dict:
        """Envia o texto do usuário e lê o JSON da resposta."""
        if not self.api_key.strip():
            raise LLMNotConfiguredError(
                "Preencha LLM_API_KEY no arquivo .env para usar a entrevista e a correção."
            )

        payload = {
            "model": self.model,
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        with httpx.Client(timeout=60, transport=self._transport) as client:
            response = client.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers={"Authorization": f"Bearer {self.api_key}"},
            )
        try:
            response.raise_for_status()
            body = response.json()
            content = body["choices"][0]["message"]["content"]
            parsed = json.loads(content)
        except (KeyError, IndexError, TypeError, json.JSONDecodeError, httpx.HTTPError) as exc:
            raise LLMResponseError("A API não devolveu um JSON utilizável.") from exc
        if not isinstance(parsed, dict):
            raise LLMResponseError("A API devolveu JSON que não é um objeto.")
        return parsed

"""Cliente HTTP do assistente, sem rede real."""

import json

import httpx
import pytest

from freelance_hunter.assistant.client import HttpxLLMClient
from freelance_hunter.assistant.errors import LLMNotConfiguredError


def test_missing_api_key_does_not_call_network():
    """Sem chave, a entrevista explica o que falta e não abre conexão."""
    client = HttpxLLMClient(api_key="", base_url="https://example.invalid/v1", model="fake")
    with pytest.raises(LLMNotConfiguredError):
        client.complete_json(system="regras", user="olá")


def test_complete_json_reads_object(monkeypatch):
    """Um transporte simulado devolve o objeto JSON do modelo."""

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/v1/chat/completions"
        body = json.loads(request.content.decode())
        assert body["response_format"] == {"type": "json_object"}
        assert body["messages"][1]["content"] == "olá"
        return httpx.Response(
            200,
            json={"choices": [{"message": {"content": json.dumps({"message": "ok"})}}]},
        )

    client = HttpxLLMClient(
        api_key="test-key",
        base_url="https://example.invalid/v1",
        model="fake",
        transport=httpx.MockTransport(handler),
    )
    assert client.complete_json(system="regras", user="olá") == {"message": "ok"}

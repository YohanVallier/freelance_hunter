"""Erros do assistente simples."""


class LLMNotConfiguredError(RuntimeError):
    """A chave da API não foi informada."""


class LLMResponseError(RuntimeError):
    """A resposta do modelo não pôde ser validada."""


class OnboardingIncompleteError(RuntimeError):
    """A entrevista ainda não tem os dados mínimos para gravar."""

    def __init__(self, missing: list[str]) -> None:
        self.missing = missing
        super().__init__("Faltam dados: " + ", ".join(missing))

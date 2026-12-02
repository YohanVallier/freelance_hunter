"""Erros de domínio da aplicação."""


class SensitiveDataError(ValueError):
    """Erro levantado quando dados sensíveis são detectados no payload."""
    pass

"""Validação de dados sensíveis."""
from typing import Set


# Campos proibidos universalmente
UNIVERSAL_FORBIDDEN: Set[str] = {
    "national_id",
    "tax_id",
    "ssn",
    "cpf",
    "rg",
    "date_of_birth",
    "birth_date",
    "age",
    "marital_status",
    "gender",
    "sex",
    "ethnicity",
    "race",
    "religion",
    "health",
    "disability",
    "biometric",
    "sexual_orientation",
    "political_opinion",
    "photo",
}

# Campos proibidos por país (ISO 3166-1 alpha-2)
COUNTRY_FORBIDDEN: dict[str, Set[str]] = {
    "US": {"nationality", "visa_status", "salary_history"},
    "CA": {"nationality", "social_insurance_number"},
    "GB": {"nationality", "national_insurance_number"},
    "BR": {"pis", "titulo_eleitor", "reservista"},
    "DE": {"konfession"},
    "FR": {"social_security_number"},
}


def forbidden_fields(country_code: str | None) -> Set[str]:
    """
    Retorna conjunto de campos proibidos para o país especificado.
    
    Args:
        country_code: Código ISO 3166-1 alpha-2 do país (ex: "BR", "US")
        
    Returns:
        Conjunto de campos proibidos
    """
    forbidden = UNIVERSAL_FORBIDDEN.copy()
    
    if country_code and country_code in COUNTRY_FORBIDDEN:
        forbidden.update(COUNTRY_FORBIDDEN[country_code])
        
    return forbidden


def validate_contact_payload(payload: dict) -> None:
    """
    Valida se o payload contém campos sensíveis proibidos.
    
    Args:
        payload: Dicionário com dados de contato
        
    Raises:
        SensitiveDataError: Se o payload contiver campos proibidos
    """
    from freelance_hunter.domain.errors import SensitiveDataError
    
    country_code = payload.get("country_code")
    forbidden = forbidden_fields(country_code)
    
    for key in payload.keys():
        if key in forbidden:
            raise SensitiveDataError(
                f"Campo '{key}' não é permitido para o país '{country_code or 'desconhecido'}'"
            )

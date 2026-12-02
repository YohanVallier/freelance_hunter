"""Contratos Pydantic das respostas estruturadas do assistente."""

from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, field_validator

from freelance_hunter.database.enums import ExperienceType, ResumeFormat, SearchType, SkillLevel


def _blank_to_none(value: object) -> object:
    """Converte texto vazio em ausência, sem inventar conteúdo."""
    if isinstance(value, str) and not value.strip():
        return None
    return value


class ExtractedExperience(BaseModel):
    """Experiência só com o que o texto declarou."""

    model_config = ConfigDict(extra="ignore")

    experience_type: Optional[ExperienceType] = None
    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

    @field_validator("title", "company", "description", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedEducation(BaseModel):
    """Formação declarada."""

    model_config = ConfigDict(extra="ignore")

    institution: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

    @field_validator("institution", "degree", "field_of_study", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedCertification(BaseModel):
    """Curso ou certificação declarados."""

    model_config = ConfigDict(extra="ignore")

    name: Optional[str] = None
    issuer: Optional[str] = None
    credential_url: Optional[str] = None
    issue_date: Optional[date] = None

    @field_validator("name", "issuer", "credential_url", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedLanguage(BaseModel):
    """Idioma declarado."""

    model_config = ConfigDict(extra="ignore")

    name: Optional[str] = None
    level: Optional[SkillLevel] = None

    @field_validator("name", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedCompetency(BaseModel):
    """Competência com nível explícito."""

    model_config = ConfigDict(extra="ignore")

    name: Optional[str] = None
    level: Optional[SkillLevel] = None

    @field_validator("name", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedProjectLink(BaseModel):
    """Link declarado de um projeto."""

    model_config = ConfigDict(extra="ignore")

    url: Optional[str] = None
    label: Optional[str] = None

    @field_validator("url", "label", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedProject(BaseModel):
    """Projeto de portfólio declarado."""

    model_config = ConfigDict(extra="ignore")

    name: Optional[str] = None
    description: Optional[str] = None
    links: list[ExtractedProjectLink] = []

    @field_validator("name", "description", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedMinimum(BaseModel):
    """Valor mínimo declarado para uma moeda."""

    model_config = ConfigDict(extra="ignore")

    currency_code: Optional[str] = None
    minimum_amount: Optional[Decimal] = None

    @field_validator("currency_code", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ExtractedCommercial(BaseModel):
    """Preferências comerciais declaradas."""

    model_config = ConfigDict(extra="ignore")

    application_country: Optional[str] = None
    application_language: Optional[str] = None
    resume_format: Optional[ResumeFormat] = None
    minimums: list[ExtractedMinimum] = []

    @field_validator("application_country", "application_language", mode="before")
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class ProfileExtraction(BaseModel):
    """Trecho de perfil extraído do texto do usuário."""

    model_config = ConfigDict(extra="ignore")

    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    postal_code: Optional[str] = None
    country_code: Optional[str] = None
    experiences: list[ExtractedExperience] = []
    educations: list[ExtractedEducation] = []
    certifications: list[ExtractedCertification] = []
    languages: list[ExtractedLanguage] = []
    competencies: list[ExtractedCompetency] = []
    projects: list[ExtractedProject] = []
    commercial: Optional[ExtractedCommercial] = None

    @field_validator(
        "full_name",
        "email",
        "phone",
        "city",
        "region",
        "postal_code",
        "country_code",
        mode="before",
    )
    @classmethod
    def clean_text(cls, value: object) -> object:
        return _blank_to_none(value)


class SearchSetup(BaseModel):
    """Configuração de busca ainda parcial."""

    model_config = ConfigDict(extra="ignore")

    search_type: Optional[SearchType] = None
    area_name: Optional[str] = None
    subarea_names: list[str] = []
    positive_keywords: list[str] = []
    negative_keywords: list[str] = []

    @field_validator("area_name", mode="before")
    @classmethod
    def clean_area(cls, value: object) -> object:
        return _blank_to_none(value)


class OnboardingExtraction(BaseModel):
    """JSON único devolvido pelo modelo durante a entrevista."""

    model_config = ConfigDict(extra="ignore")

    search: Optional[SearchSetup] = None
    profile: Optional[ProfileExtraction] = None


class OnboardingDraft(BaseModel):
    """Rascunho acumulado antes da confirmação."""

    model_config = ConfigDict(extra="ignore")

    search: SearchSetup = SearchSetup()
    profile: ProfileExtraction = ProfileExtraction()


class RouteCorrectionProposal(BaseModel):
    """Ajuste de busca proposto a partir de uma queixa."""

    model_config = ConfigDict(extra="ignore")

    explanation: str
    area_name: Optional[str] = None
    subarea_names: Optional[list[str]] = None
    add_positive_keywords: list[str] = []
    add_negative_keywords: list[str] = []
    remove_keywords: list[str] = []
    guidelines: list[str] = []
    profile_fact_changes: list[str] = []

    @field_validator("explanation", mode="before")
    @classmethod
    def clean_explanation(cls, value: object) -> object:
        cleaned = _blank_to_none(value)
        if cleaned is None:
            raise ValueError("A explicação do ajuste não pode ficar vazia.")
        return cleaned


class HelpReply(BaseModel):
    """Resposta curta de orientação."""

    model_config = ConfigDict(extra="ignore")

    message: str

    @field_validator("message", mode="before")
    @classmethod
    def clean_message(cls, value: object) -> object:
        cleaned = _blank_to_none(value)
        if cleaned is None:
            raise ValueError("A resposta de ajuda não pode ficar vazia.")
        return cleaned

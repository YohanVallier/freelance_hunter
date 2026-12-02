"""Schemas Pydantic para perfis."""
from datetime import datetime, date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator, ConfigDict
from freelance_hunter.database.enums import SkillLevel, ExperienceType, ResumeFormat


# Profile schemas
class ProfileCreate(BaseModel):
    """Schema para criação de perfil."""
    
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    postal_code: Optional[str] = None
    country_code: str
    
    model_config = ConfigDict(extra="forbid")
    
    @field_validator("country_code")
    @classmethod
    def validate_country_code(cls, v: str) -> str:
        """Valida que country_code tem 2 caracteres."""
        if len(v) != 2:
            raise ValueError("country_code deve ter 2 caracteres")
        return v


class ProfileUpdate(BaseModel):
    """Schema para atualização de perfil."""
    
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    postal_code: Optional[str] = None
    country_code: Optional[str] = None
    
    model_config = ConfigDict(extra="forbid")
    
    @field_validator("country_code")
    @classmethod
    def validate_country_code(cls, v: Optional[str]) -> Optional[str]:
        """Valida que country_code tem 2 caracteres."""
        if v is not None and len(v) != 2:
            raise ValueError("country_code deve ter 2 caracteres")
        return v


class ProfileRead(BaseModel):
    """Schema para leitura de perfil."""
    
    id: int
    full_name: str
    email: str
    phone: Optional[str]
    city: Optional[str]
    region: Optional[str]
    postal_code: Optional[str]
    country_code: str
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Experience schemas
class ExperienceCreate(BaseModel):
    """Schema para criação de experiência."""
    
    profile_id: int
    experience_type: ExperienceType
    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class ExperienceUpdate(BaseModel):
    """Schema para atualização de experiência."""
    
    experience_type: Optional[ExperienceType] = None
    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class ExperienceRead(BaseModel):
    """Schema para leitura de experiência."""
    
    id: int
    profile_id: int
    experience_type: ExperienceType
    title: Optional[str]
    company: Optional[str]
    description: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    
    model_config = ConfigDict(from_attributes=True)


# Education schemas
class EducationCreate(BaseModel):
    """Schema para criação de formação."""
    
    profile_id: int
    institution: str
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class EducationUpdate(BaseModel):
    """Schema para atualização de formação."""
    
    institution: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class EducationRead(BaseModel):
    """Schema para leitura de formação."""
    
    id: int
    profile_id: int
    institution: str
    degree: Optional[str]
    field_of_study: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    
    model_config = ConfigDict(from_attributes=True)


# Certification schemas
class CertificationCreate(BaseModel):
    """Schema para criação de certificação."""
    
    profile_id: int
    name: str
    issuer: Optional[str] = None
    credential_url: Optional[str] = None
    issue_date: Optional[date] = None


class CertificationUpdate(BaseModel):
    """Schema para atualização de certificação."""
    
    name: Optional[str] = None
    issuer: Optional[str] = None
    credential_url: Optional[str] = None
    issue_date: Optional[date] = None


class CertificationRead(BaseModel):
    """Schema para leitura de certificação."""
    
    id: int
    profile_id: int
    name: str
    issuer: Optional[str]
    credential_url: Optional[str]
    issue_date: Optional[date]
    
    model_config = ConfigDict(from_attributes=True)


# Language schemas
class LanguageCreate(BaseModel):
    """Schema para criação de idioma."""
    
    profile_id: int
    name: str
    level: SkillLevel


class LanguageUpdate(BaseModel):
    """Schema para atualização de idioma."""
    
    name: Optional[str] = None
    level: Optional[SkillLevel] = None


class LanguageRead(BaseModel):
    """Schema para leitura de idioma."""
    
    id: int
    profile_id: int
    name: str
    level: SkillLevel
    
    model_config = ConfigDict(from_attributes=True)


# Competency schemas
class CompetencyCreate(BaseModel):
    """Schema para criação de competência."""
    
    profile_id: int
    name: str
    level: SkillLevel


class CompetencyUpdate(BaseModel):
    """Schema para atualização de competência."""
    
    name: Optional[str] = None
    level: Optional[SkillLevel] = None


class CompetencyRead(BaseModel):
    """Schema para leitura de competência."""
    
    id: int
    profile_id: int
    name: str
    level: SkillLevel
    
    model_config = ConfigDict(from_attributes=True)


# Portfolio schemas
class PortfolioLinkCreate(BaseModel):
    """Schema para criação de link de portfólio."""
    
    project_id: int
    url: str
    label: Optional[str] = None


class PortfolioLinkUpdate(BaseModel):
    """Schema para atualização de link de portfólio."""
    
    url: Optional[str] = None
    label: Optional[str] = None


class PortfolioLinkRead(BaseModel):
    """Schema para leitura de link de portfólio."""
    
    id: int
    project_id: int
    url: str
    label: Optional[str]
    
    model_config = ConfigDict(from_attributes=True)


class PortfolioProjectCreate(BaseModel):
    """Schema para criação de projeto de portfólio."""
    
    profile_id: int
    name: str
    description: Optional[str] = None


class PortfolioProjectUpdate(BaseModel):
    """Schema para atualização de projeto de portfólio."""
    
    name: Optional[str] = None
    description: Optional[str] = None


class PortfolioProjectRead(BaseModel):
    """Schema para leitura de projeto de portfólio."""
    
    id: int
    profile_id: int
    name: str
    description: Optional[str]
    links: list[PortfolioLinkRead] = []
    
    model_config = ConfigDict(from_attributes=True)


# Commercial schemas
class CommercialMinimumCreate(BaseModel):
    """Schema para criação de valor mínimo comercial."""
    
    commercial_preference_id: int
    currency_code: str
    minimum_amount: Decimal
    
    @field_validator("currency_code")
    @classmethod
    def validate_currency_code(cls, v: str) -> str:
        """Valida que currency_code tem 3 caracteres."""
        if len(v) != 3:
            raise ValueError("currency_code deve ter 3 caracteres")
        return v


class CommercialMinimumUpdate(BaseModel):
    """Schema para atualização de valor mínimo comercial."""
    
    currency_code: Optional[str] = None
    minimum_amount: Optional[Decimal] = None
    
    @field_validator("currency_code")
    @classmethod
    def validate_currency_code(cls, v: Optional[str]) -> Optional[str]:
        """Valida que currency_code tem 3 caracteres."""
        if v is not None and len(v) != 3:
            raise ValueError("currency_code deve ter 3 caracteres")
        return v


class CommercialMinimumRead(BaseModel):
    """Schema para leitura de valor mínimo comercial."""
    
    id: int
    commercial_preference_id: int
    currency_code: str
    minimum_amount: Decimal
    
    model_config = ConfigDict(from_attributes=True)


class CommercialPreferenceCreate(BaseModel):
    """Schema para criação de preferências comerciais."""
    
    profile_id: int
    application_country: Optional[str] = None
    application_language: Optional[str] = None
    resume_format: Optional[ResumeFormat] = None
    
    @field_validator("application_country")
    @classmethod
    def validate_application_country(cls, v: Optional[str]) -> Optional[str]:
        """Valida que application_country tem 2 caracteres."""
        if v is not None and len(v) != 2:
            raise ValueError("application_country deve ter 2 caracteres")
        return v


class CommercialPreferenceUpdate(BaseModel):
    """Schema para atualização de preferências comerciais."""
    
    application_country: Optional[str] = None
    application_language: Optional[str] = None
    resume_format: Optional[ResumeFormat] = None
    
    @field_validator("application_country")
    @classmethod
    def validate_application_country(cls, v: Optional[str]) -> Optional[str]:
        """Valida que application_country tem 2 caracteres."""
        if v is not None and len(v) != 2:
            raise ValueError("application_country deve ter 2 caracteres")
        return v


class CommercialPreferenceRead(BaseModel):
    """Schema para leitura de preferências comerciais."""
    
    id: int
    profile_id: int
    application_country: Optional[str]
    application_language: Optional[str]
    resume_format: Optional[ResumeFormat]
    minimums: list[CommercialMinimumRead] = []
    
    model_config = ConfigDict(from_attributes=True)


# Full profile schema
class FullProfileRead(BaseModel):
    """Schema consolidado para leitura completa de perfil."""
    
    id: int
    full_name: str
    email: str
    phone: Optional[str]
    city: Optional[str]
    region: Optional[str]
    postal_code: Optional[str]
    country_code: str
    created_at: datetime
    updated_at: datetime
    experiences: list[ExperienceRead] = []
    educations: list[EducationRead] = []
    certifications: list[CertificationRead] = []
    languages: list[LanguageRead] = []
    competencies: list[CompetencyRead] = []
    portfolio_projects: list[PortfolioProjectRead] = []
    commercial_preference: Optional[CommercialPreferenceRead] = None
    
    model_config = ConfigDict(from_attributes=True)

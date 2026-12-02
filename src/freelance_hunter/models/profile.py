"""Modelos relacionados ao perfil do usuário."""
from datetime import datetime, date
from decimal import Decimal
from typing import List, Optional
from sqlalchemy import (
    String, Text, Date, Numeric, ForeignKey, 
    UniqueConstraint, Enum as SQLEnum, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from freelance_hunter.database.base import Base
from freelance_hunter.database.enums import SkillLevel, ExperienceType, ResumeFormat


class Profile(Base):
    """Perfil do usuário."""
    
    __tablename__ = "profiles"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    phone: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    region: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    postal_code: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_code: Mapped[str] = mapped_column(String(2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())
    
    # Relacionamentos
    experiences: Mapped[List["Experience"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    educations: Mapped[List["Education"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    certifications: Mapped[List["Certification"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    languages: Mapped[List["Language"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    competencies: Mapped[List["Competency"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    portfolio_projects: Mapped[List["PortfolioProject"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    commercial_preference: Mapped[Optional["CommercialPreference"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan", uselist=False
    )
    learned_guidelines: Mapped[List["LearnedGuideline"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan"
    )
    search_config: Mapped[Optional["SearchConfig"]] = relationship(
        back_populates="profile", cascade="all, delete-orphan", uselist=False
    )


class Experience(Base):
    """Experiência profissional."""
    
    __tablename__ = "experiences"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    experience_type: Mapped[ExperienceType] = mapped_column(
        SQLEnum(ExperienceType, native_enum=False), nullable=False
    )
    title: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    company: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    end_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="experiences")


class Education(Base):
    """Formação educacional."""
    
    __tablename__ = "educations"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    institution: Mapped[str] = mapped_column(String, nullable=False)
    degree: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    field_of_study: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    end_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="educations")


class Certification(Base):
    """Certificação profissional."""
    
    __tablename__ = "certifications"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    issuer: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    credential_url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    issue_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="certifications")


class Language(Base):
    """Idioma."""
    
    __tablename__ = "languages"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    level: Mapped[SkillLevel] = mapped_column(
        SQLEnum(SkillLevel, native_enum=False), nullable=False
    )
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="languages")


class Competency(Base):
    """Competência técnica."""
    
    __tablename__ = "competencies"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    level: Mapped[SkillLevel] = mapped_column(
        SQLEnum(SkillLevel, native_enum=False), nullable=False
    )
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="competencies")
    
    __table_args__ = (
        UniqueConstraint("profile_id", "name", name="uq_competency_profile_name"),
    )


class PortfolioProject(Base):
    """Projeto de portfólio."""
    
    __tablename__ = "portfolio_projects"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="portfolio_projects")
    links: Mapped[List["PortfolioLink"]] = relationship(
        back_populates="project", cascade="all, delete-orphan"
    )


class PortfolioLink(Base):
    """Link de projeto de portfólio."""
    
    __tablename__ = "portfolio_links"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("portfolio_projects.id", ondelete="CASCADE"), nullable=False)
    url: Mapped[str] = mapped_column(String, nullable=False)
    label: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    
    # Relacionamentos
    project: Mapped["PortfolioProject"] = relationship(back_populates="links")


class CommercialPreference(Base):
    """Preferências comerciais."""
    
    __tablename__ = "commercial_preferences"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, unique=True)
    application_country: Mapped[Optional[str]] = mapped_column(String(2), nullable=True)
    application_language: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    resume_format: Mapped[Optional[ResumeFormat]] = mapped_column(
        SQLEnum(ResumeFormat, native_enum=False), nullable=True
    )
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="commercial_preference")
    minimums: Mapped[List["CommercialMinimum"]] = relationship(
        back_populates="commercial_preference", cascade="all, delete-orphan"
    )


class CommercialMinimum(Base):
    """Valor mínimo por moeda."""
    
    __tablename__ = "commercial_minimums"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    commercial_preference_id: Mapped[int] = mapped_column(
        ForeignKey("commercial_preferences.id", ondelete="CASCADE"), nullable=False
    )
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False)
    minimum_amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    
    # Relacionamentos
    commercial_preference: Mapped["CommercialPreference"] = relationship(back_populates="minimums")
    
    __table_args__ = (
        UniqueConstraint("commercial_preference_id", "currency_code", name="uq_minimum_preference_currency"),
    )


# Import necessário para evitar circular import
from freelance_hunter.models.memory import LearnedGuideline, SearchConfig

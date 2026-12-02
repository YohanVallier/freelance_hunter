"""Modelos relacionados à memória e configuração de busca."""
from datetime import datetime
from typing import List, Optional
from sqlalchemy import (
    String, Text, Boolean, ForeignKey, 
    Table, Column, Integer, Enum as SQLEnum, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from freelance_hunter.database.base import Base
from freelance_hunter.database.enums import SearchType, FilterPolarity


# Tabela de associação para configuração de busca e subáreas
search_config_sub_areas = Table(
    "search_config_sub_areas",
    Base.metadata,
    Column("search_config_id", Integer, ForeignKey("search_configs.id", ondelete="CASCADE"), primary_key=True),
    Column("sub_area_id", Integer, ForeignKey("sub_areas.id", ondelete="CASCADE"), primary_key=True),
)


class SearchConfig(Base):
    """Configuração de busca."""
    
    __tablename__ = "search_configs"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, unique=True)
    search_type: Mapped[SearchType] = mapped_column(
        SQLEnum(SearchType, native_enum=False), nullable=False
    )
    primary_area_id: Mapped[int] = mapped_column(ForeignKey("areas.id"), nullable=False)
    onboarding_completed: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default="0")
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="search_config")
    primary_area: Mapped["Area"] = relationship()
    sub_areas: Mapped[List["SubArea"]] = relationship(secondary=search_config_sub_areas)
    filters: Mapped[List["SearchFilter"]] = relationship(
        back_populates="search_config", cascade="all, delete-orphan"
    )


class SearchFilter(Base):
    """Filtro de busca."""
    
    __tablename__ = "search_filters"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    search_config_id: Mapped[int] = mapped_column(ForeignKey("search_configs.id", ondelete="CASCADE"), nullable=False)
    polarity: Mapped[FilterPolarity] = mapped_column(
        SQLEnum(FilterPolarity, native_enum=False), nullable=False
    )
    keyword: Mapped[str] = mapped_column(String, nullable=False)
    
    # Relacionamentos
    search_config: Mapped["SearchConfig"] = relationship(back_populates="filters")


class LearnedGuideline(Base):
    """Diretriz aprendida."""
    
    __tablename__ = "learned_guidelines"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False)
    guideline_text: Mapped[str] = mapped_column(Text, nullable=False)
    origin: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    # Relacionamentos
    profile: Mapped["Profile"] = relationship(back_populates="learned_guidelines")


# Imports necessários para evitar circular imports
from freelance_hunter.models.profile import Profile
from freelance_hunter.models.taxonomy import Area, SubArea

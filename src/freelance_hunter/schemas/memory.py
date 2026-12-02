"""Schemas Pydantic para memória e configuração de busca."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, field_validator, ConfigDict
from freelance_hunter.database.enums import SearchType, FilterPolarity
from freelance_hunter.schemas.taxonomy import AreaRead, SubAreaRead


# SearchConfig schemas
class SearchConfigCreate(BaseModel):
    """Schema para criação de configuração de busca."""
    
    profile_id: int
    search_type: SearchType
    primary_area_id: int
    onboarding_completed: bool = False


class SearchConfigUpdate(BaseModel):
    """Schema para atualização de configuração de busca."""
    
    search_type: Optional[SearchType] = None
    primary_area_id: Optional[int] = None
    onboarding_completed: Optional[bool] = None
    sub_area_ids: Optional[list[int]] = None


class SearchConfigRead(BaseModel):
    """Schema para leitura de configuração de busca."""
    
    id: int
    profile_id: int
    search_type: SearchType
    primary_area_id: int
    onboarding_completed: bool
    
    model_config = ConfigDict(from_attributes=True)


# SearchFilter schemas
class SearchFilterCreate(BaseModel):
    """Schema para criação de filtro de busca."""
    
    search_config_id: int
    polarity: FilterPolarity
    keyword: str
    
    @field_validator("keyword")
    @classmethod
    def validate_keyword(cls, v: str) -> str:
        """Valida que keyword não é vazia."""
        if not v or not v.strip():
            raise ValueError("keyword não pode ser vazio")
        return v


class SearchFilterUpdate(BaseModel):
    """Schema para atualização de filtro de busca."""
    
    polarity: Optional[FilterPolarity] = None
    keyword: Optional[str] = None
    
    @field_validator("keyword")
    @classmethod
    def validate_keyword(cls, v: Optional[str]) -> Optional[str]:
        """Valida que keyword não é vazia."""
        if v is not None and (not v or not v.strip()):
            raise ValueError("keyword não pode ser vazio")
        return v


class SearchFilterRead(BaseModel):
    """Schema para leitura de filtro de busca."""
    
    id: int
    search_config_id: int
    polarity: FilterPolarity
    keyword: str
    
    model_config = ConfigDict(from_attributes=True)


# LearnedGuideline schemas
class LearnedGuidelineCreate(BaseModel):
    """Schema para criação de diretriz aprendida."""
    
    profile_id: int
    guideline_text: str
    origin: Optional[str] = None
    
    @field_validator("guideline_text")
    @classmethod
    def validate_guideline_text(cls, v: str) -> str:
        """Valida que guideline_text não é vazio."""
        if not v or not v.strip():
            raise ValueError("guideline_text não pode ser vazio")
        return v


class LearnedGuidelineUpdate(BaseModel):
    """Schema para atualização de diretriz aprendida."""
    
    guideline_text: Optional[str] = None
    origin: Optional[str] = None
    
    @field_validator("guideline_text")
    @classmethod
    def validate_guideline_text(cls, v: Optional[str]) -> Optional[str]:
        """Valida que guideline_text não é vazio."""
        if v is not None and (not v or not v.strip()):
            raise ValueError("guideline_text não pode ser vazio")
        return v


class LearnedGuidelineRead(BaseModel):
    """Schema para leitura de diretriz aprendida."""
    
    id: int
    profile_id: int
    guideline_text: str
    origin: Optional[str]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Consolidated schemas
class ActiveConfigurationRead(BaseModel):
    """Schema consolidado para configuração ativa."""
    
    id: int
    profile_id: int
    search_type: SearchType
    primary_area: AreaRead
    subareas: list[SubAreaRead] = []
    positive_filters: list[str] = []
    negative_filters: list[str] = []
    onboarding_completed: bool


class MemoryStateRead(BaseModel):
    """Schema consolidado para estado de memória."""
    
    profile_id: int
    onboarding_completed: bool
    active_configuration: Optional[ActiveConfigurationRead] = None
    learned_guidelines: list[LearnedGuidelineRead] = []

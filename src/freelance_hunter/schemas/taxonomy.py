"""Schemas Pydantic para taxonomia."""
from typing import Optional
from pydantic import BaseModel, ConfigDict


# Area schemas
class AreaCreate(BaseModel):
    """Schema para criação de área."""
    
    name: str


class AreaUpdate(BaseModel):
    """Schema para atualização de área."""
    
    name: Optional[str] = None


class AreaRead(BaseModel):
    """Schema para leitura de área."""
    
    id: int
    name: str
    
    model_config = ConfigDict(from_attributes=True)


# SubArea schemas
class SubAreaCreate(BaseModel):
    """Schema para criação de subárea."""
    
    area_id: int
    name: str


class SubAreaUpdate(BaseModel):
    """Schema para atualização de subárea."""
    
    area_id: Optional[int] = None
    name: Optional[str] = None


class SubAreaRead(BaseModel):
    """Schema para leitura de subárea."""
    
    id: int
    area_id: int
    name: str
    
    model_config = ConfigDict(from_attributes=True)

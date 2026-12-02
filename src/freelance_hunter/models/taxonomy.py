"""Modelos de taxonomia (áreas e subáreas)."""
from typing import List, Optional
from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from freelance_hunter.database.base import Base


class Area(Base):
    """Área de atuação."""
    
    __tablename__ = "areas"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    
    # Relacionamentos
    sub_areas: Mapped[List["SubArea"]] = relationship(
        back_populates="area", cascade="all, delete-orphan"
    )


class SubArea(Base):
    """Subárea de atuação."""
    
    __tablename__ = "sub_areas"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    area_id: Mapped[int] = mapped_column(ForeignKey("areas.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    
    # Relacionamentos
    area: Mapped["Area"] = relationship(back_populates="sub_areas")
    
    __table_args__ = (
        UniqueConstraint("area_id", "name", name="uq_subarea_area_name"),
    )

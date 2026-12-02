"""Repositório de taxonomia."""
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from freelance_hunter.models.taxonomy import Area, SubArea
from freelance_hunter.schemas.taxonomy import (
    AreaCreate, AreaUpdate, AreaRead,
    SubAreaCreate, SubAreaUpdate, SubAreaRead
)


class TaxonomyRepository:
    """Repositório para operações relacionadas a taxonomia."""
    
    def __init__(self, session: Session):
        """
        Inicializa o repositório.
        
        Args:
            session: Sessão do SQLAlchemy
        """
        self.session = session
    
    def seed_initial_taxonomy(self) -> None:
        """
        Popula a taxonomia inicial de forma idempotente.
        Cria áreas e subáreas somente se ainda não existirem.
        """
        # Área Tecnologia da Informação
        ti_area = self.get_area_by_name("Tecnologia da Informação")
        if not ti_area:
            ti_area = Area(name="Tecnologia da Informação")
            self.session.add(ti_area)
            self.session.flush()
        
        # Subáreas de TI
        ti_subareas = [
            "Ciência/Análise de Dados",
            "Automação Python",
            "Automação de Workflows/Integrações",
            "Web Scraping",
            "IA/NLP",
            "Desenvolvimento de Aplicações/APIs"
        ]
        
        for subarea_name in ti_subareas:
            existing = self.session.scalar(
                select(SubArea)
                .where(SubArea.area_id == ti_area.id)
                .where(SubArea.name == subarea_name)
            )
            if not existing:
                subarea = SubArea(area_id=ti_area.id, name=subarea_name)
                self.session.add(subarea)
        
        # Área Administração
        admin_area = self.get_area_by_name("Administração")
        if not admin_area:
            admin_area = Area(name="Administração")
            self.session.add(admin_area)
        
        self.session.commit()
    
    # Area operations
    def create_area(self, area_data: AreaCreate) -> AreaRead:
        """
        Cria uma nova área.
        
        Args:
            area_data: Dados da área
            
        Returns:
            Área criada
        """
        area = Area(**area_data.model_dump())
        self.session.add(area)
        self.session.commit()
        self.session.refresh(area)
        return AreaRead.model_validate(area)
    
    def get_area(self, area_id: int) -> Optional[AreaRead]:
        """
        Obtém uma área por ID.
        
        Args:
            area_id: ID da área
            
        Returns:
            Área encontrada ou None
        """
        area = self.session.get(Area, area_id)
        if area:
            return AreaRead.model_validate(area)
        return None
    
    def get_area_by_name(self, name: str) -> Optional[Area]:
        """
        Obtém uma área por nome.
        
        Args:
            name: Nome da área
            
        Returns:
            Área encontrada ou None
        """
        return self.session.scalar(
            select(Area).where(Area.name == name)
        )
    
    def list_areas(self) -> list[AreaRead]:
        """
        Lista todas as áreas.
        
        Returns:
            Lista de áreas
        """
        areas = self.session.scalars(select(Area)).all()
        return [AreaRead.model_validate(area) for area in areas]
    
    def update_area(self, area_id: int, area_data: AreaUpdate) -> Optional[AreaRead]:
        """
        Atualiza uma área existente.
        
        Args:
            area_id: ID da área
            area_data: Dados atualizados
            
        Returns:
            Área atualizada ou None
        """
        area = self.session.get(Area, area_id)
        if not area:
            return None
        
        update_data = area_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(area, key, value)
        
        self.session.commit()
        self.session.refresh(area)
        return AreaRead.model_validate(area)
    
    def delete_area(self, area_id: int) -> bool:
        """
        Remove uma área.
        
        Args:
            area_id: ID da área
            
        Returns:
            True se removida, False se não encontrada
        """
        area = self.session.get(Area, area_id)
        if not area:
            return False
        
        self.session.delete(area)
        self.session.commit()
        return True
    
    # SubArea operations
    def create_sub_area(self, sub_area_data: SubAreaCreate) -> SubAreaRead:
        """
        Cria uma nova subárea.
        
        Args:
            sub_area_data: Dados da subárea
            
        Returns:
            Subárea criada
        """
        sub_area = SubArea(**sub_area_data.model_dump())
        self.session.add(sub_area)
        self.session.commit()
        self.session.refresh(sub_area)
        return SubAreaRead.model_validate(sub_area)
    
    def get_sub_area(self, sub_area_id: int) -> Optional[SubAreaRead]:
        """
        Obtém uma subárea por ID.
        
        Args:
            sub_area_id: ID da subárea
            
        Returns:
            Subárea encontrada ou None
        """
        sub_area = self.session.get(SubArea, sub_area_id)
        if sub_area:
            return SubAreaRead.model_validate(sub_area)
        return None
    
    def update_sub_area(self, sub_area_id: int, sub_area_data: SubAreaUpdate) -> Optional[SubAreaRead]:
        """
        Atualiza uma subárea existente.
        
        Args:
            sub_area_id: ID da subárea
            sub_area_data: Dados atualizados
            
        Returns:
            Subárea atualizada ou None
        """
        sub_area = self.session.get(SubArea, sub_area_id)
        if not sub_area:
            return None
        
        update_data = sub_area_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(sub_area, key, value)
        
        self.session.commit()
        self.session.refresh(sub_area)
        return SubAreaRead.model_validate(sub_area)
    
    def delete_sub_area(self, sub_area_id: int) -> bool:
        """
        Remove uma subárea.
        
        Args:
            sub_area_id: ID da subárea
            
        Returns:
            True se removida, False se não encontrada
        """
        sub_area = self.session.get(SubArea, sub_area_id)
        if not sub_area:
            return False
        
        self.session.delete(sub_area)
        self.session.commit()
        return True

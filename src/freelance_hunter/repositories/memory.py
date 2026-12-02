"""Repositório de memória e configuração de busca."""
from typing import Optional
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from freelance_hunter.models.memory import SearchConfig, SearchFilter, LearnedGuideline
from freelance_hunter.models.taxonomy import Area, SubArea
from freelance_hunter.schemas.memory import (
    SearchConfigCreate, SearchConfigUpdate, SearchConfigRead,
    SearchFilterCreate, SearchFilterUpdate, SearchFilterRead,
    LearnedGuidelineCreate, LearnedGuidelineUpdate, LearnedGuidelineRead,
    ActiveConfigurationRead, MemoryStateRead
)
from freelance_hunter.schemas.taxonomy import AreaRead, SubAreaRead
from freelance_hunter.database.enums import FilterPolarity


class MemoryRepository:
    """Repositório para operações relacionadas à memória."""
    
    def __init__(self, session: Session):
        """
        Inicializa o repositório.
        
        Args:
            session: Sessão do SQLAlchemy
        """
        self.session = session
    
    # SearchConfig operations
    def create_search_config(self, config_data: SearchConfigCreate) -> SearchConfigRead:
        """
        Cria uma nova configuração de busca.
        
        Args:
            config_data: Dados da configuração
            
        Returns:
            Configuração criada
        """
        config = SearchConfig(**config_data.model_dump(exclude={'sub_area_ids'}))
        self.session.add(config)
        self.session.commit()
        self.session.refresh(config)
        return SearchConfigRead.model_validate(config)
    
    def get_search_config(self, config_id: int) -> Optional[SearchConfigRead]:
        """
        Obtém uma configuração de busca por ID.
        
        Args:
            config_id: ID da configuração
            
        Returns:
            Configuração encontrada ou None
        """
        config = self.session.get(SearchConfig, config_id)
        if config:
            return SearchConfigRead.model_validate(config)
        return None
    
    def get_search_config_by_profile(self, profile_id: int) -> Optional[SearchConfig]:
        """
        Obtém a configuração de busca de um perfil.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Configuração encontrada ou None
        """
        return self.session.scalar(
            select(SearchConfig).where(SearchConfig.profile_id == profile_id)
        )
    
    def update_search_config(self, config_id: int, config_data: SearchConfigUpdate) -> Optional[SearchConfigRead]:
        """
        Atualiza uma configuração de busca existente.
        
        Args:
            config_id: ID da configuração
            config_data: Dados atualizados
            
        Returns:
            Configuração atualizada ou None
        """
        config = self.session.get(SearchConfig, config_id)
        if not config:
            return None
        
        update_data = config_data.model_dump(exclude_unset=True, exclude={'sub_area_ids'})
        for key, value in update_data.items():
            setattr(config, key, value)
        
        self.session.commit()
        self.session.refresh(config)
        return SearchConfigRead.model_validate(config)
    
    def set_subareas(self, config_id: int, sub_area_ids: list[int]) -> Optional[SearchConfigRead]:
        """
        Define as subáreas de uma configuração de busca.
        Substitui completamente as subáreas atuais.
        
        Args:
            config_id: ID da configuração
            sub_area_ids: IDs das subáreas
            
        Returns:
            Configuração atualizada ou None
        """
        config = self.session.get(SearchConfig, config_id)
        if not config:
            return None
        
        # Buscar todas as subáreas
        sub_areas = self.session.scalars(
            select(SubArea).where(SubArea.id.in_(sub_area_ids))
        ).all()
        
        # Substituir subáreas
        config.sub_areas = list(sub_areas)
        
        self.session.commit()
        self.session.refresh(config)
        return SearchConfigRead.model_validate(config)
    
    def delete_search_config(self, config_id: int) -> bool:
        """
        Remove uma configuração de busca.
        
        Args:
            config_id: ID da configuração
            
        Returns:
            True se removida, False se não encontrada
        """
        config = self.session.get(SearchConfig, config_id)
        if not config:
            return False
        
        self.session.delete(config)
        self.session.commit()
        return True
    
    # SearchFilter operations
    def add_filter(self, filter_data: SearchFilterCreate) -> SearchFilterRead:
        """
        Adiciona um filtro de busca.
        
        Args:
            filter_data: Dados do filtro
            
        Returns:
            Filtro criado
        """
        filter_obj = SearchFilter(**filter_data.model_dump())
        self.session.add(filter_obj)
        self.session.commit()
        self.session.refresh(filter_obj)
        return SearchFilterRead.model_validate(filter_obj)
    
    def remove_filter(self, filter_id: int) -> bool:
        """
        Remove um filtro de busca.
        
        Args:
            filter_id: ID do filtro
            
        Returns:
            True se removido, False se não encontrado
        """
        filter_obj = self.session.get(SearchFilter, filter_id)
        if not filter_obj:
            return False
        
        self.session.delete(filter_obj)
        self.session.commit()
        return True
    
    def get_filter(self, filter_id: int) -> Optional[SearchFilterRead]:
        """
        Obtém um filtro por ID.
        
        Args:
            filter_id: ID do filtro
            
        Returns:
            Filtro encontrado ou None
        """
        filter_obj = self.session.get(SearchFilter, filter_id)
        if filter_obj:
            return SearchFilterRead.model_validate(filter_obj)
        return None
    
    def update_filter(self, filter_id: int, filter_data: SearchFilterUpdate) -> Optional[SearchFilterRead]:
        """
        Atualiza um filtro existente.
        
        Args:
            filter_id: ID do filtro
            filter_data: Dados atualizados
            
        Returns:
            Filtro atualizado ou None
        """
        filter_obj = self.session.get(SearchFilter, filter_id)
        if not filter_obj:
            return None
        
        update_data = filter_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(filter_obj, key, value)
        
        self.session.commit()
        self.session.refresh(filter_obj)
        return SearchFilterRead.model_validate(filter_obj)
    
    # LearnedGuideline operations
    def create_guideline(self, guideline_data: LearnedGuidelineCreate) -> LearnedGuidelineRead:
        """
        Cria uma nova diretriz aprendida.
        O texto é persistido exatamente como fornecido, sem transformação.
        
        Args:
            guideline_data: Dados da diretriz
            
        Returns:
            Diretriz criada
        """
        guideline = LearnedGuideline(**guideline_data.model_dump())
        self.session.add(guideline)
        self.session.commit()
        self.session.refresh(guideline)
        return LearnedGuidelineRead.model_validate(guideline)
    
    def list_guidelines(self, profile_id: int) -> list[LearnedGuidelineRead]:
        """
        Lista todas as diretrizes de um perfil.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Lista de diretrizes
        """
        guidelines = self.session.scalars(
            select(LearnedGuideline)
            .where(LearnedGuideline.profile_id == profile_id)
            .order_by(LearnedGuideline.created_at)
        ).all()
        return [LearnedGuidelineRead.model_validate(g) for g in guidelines]
    
    def get_guideline(self, guideline_id: int) -> Optional[LearnedGuidelineRead]:
        """
        Obtém uma diretriz por ID.
        
        Args:
            guideline_id: ID da diretriz
            
        Returns:
            Diretriz encontrada ou None
        """
        guideline = self.session.get(LearnedGuideline, guideline_id)
        if guideline:
            return LearnedGuidelineRead.model_validate(guideline)
        return None
    
    def update_guideline(
        self, guideline_id: int, guideline_data: LearnedGuidelineUpdate
    ) -> Optional[LearnedGuidelineRead]:
        """
        Atualiza uma diretriz existente.
        
        Args:
            guideline_id: ID da diretriz
            guideline_data: Dados atualizados
            
        Returns:
            Diretriz atualizada ou None
        """
        guideline = self.session.get(LearnedGuideline, guideline_id)
        if not guideline:
            return None
        
        update_data = guideline_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(guideline, key, value)
        
        self.session.commit()
        self.session.refresh(guideline)
        return LearnedGuidelineRead.model_validate(guideline)
    
    def delete_guideline(self, guideline_id: int) -> bool:
        """
        Remove uma diretriz.
        
        Args:
            guideline_id: ID da diretriz
            
        Returns:
            True se removida, False se não encontrada
        """
        guideline = self.session.get(LearnedGuideline, guideline_id)
        if not guideline:
            return False
        
        self.session.delete(guideline)
        self.session.commit()
        return True
    
    # Consolidated queries
    def get_active_configuration(self, profile_id: int) -> Optional[ActiveConfigurationRead]:
        """
        Obtém a configuração ativa de um perfil.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Configuração ativa ou None
        """
        stmt = (
            select(SearchConfig)
            .options(
                selectinload(SearchConfig.primary_area),
                selectinload(SearchConfig.sub_areas),
                selectinload(SearchConfig.filters)
            )
            .where(SearchConfig.profile_id == profile_id)
        )
        config = self.session.scalar(stmt)
        
        if not config:
            return None
        
        # Separar filtros por polaridade
        positive_filters = [
            f.keyword for f in config.filters 
            if f.polarity == FilterPolarity.POSITIVE
        ]
        negative_filters = [
            f.keyword for f in config.filters 
            if f.polarity == FilterPolarity.NEGATIVE
        ]
        
        return ActiveConfigurationRead(
            id=config.id,
            profile_id=config.profile_id,
            search_type=config.search_type,
            primary_area=AreaRead.model_validate(config.primary_area),
            subareas=[SubAreaRead.model_validate(sa) for sa in config.sub_areas],
            positive_filters=positive_filters,
            negative_filters=negative_filters,
            onboarding_completed=config.onboarding_completed
        )
    
    def get_memory_state(self, profile_id: int) -> MemoryStateRead:
        """
        Obtém o estado completo de memória de um perfil.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Estado de memória
        """
        active_config = self.get_active_configuration(profile_id)
        guidelines = self.list_guidelines(profile_id)
        
        onboarding_completed = active_config.onboarding_completed if active_config else False
        
        return MemoryStateRead(
            profile_id=profile_id,
            onboarding_completed=onboarding_completed,
            active_configuration=active_config,
            learned_guidelines=guidelines
        )

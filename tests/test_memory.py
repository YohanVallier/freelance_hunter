"""Testes para operações de memória e configuração."""
import pytest
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.schemas.profile import ProfileCreate
from freelance_hunter.schemas.memory import (
    SearchConfigCreate, SearchFilterCreate, LearnedGuidelineCreate
)
from freelance_hunter.database.enums import SearchType, FilterPolarity


def test_filters_persist_separately(
    profile_repo: ProfileRepository,
    seeded_taxonomy: TaxonomyRepository,
    memory_repo: MemoryRepository
):
    """Teste 12: Filtro positivo e negativo persistem separados. keyword vazio falha."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Obter área de TI
    ti_area = seeded_taxonomy.get_area_by_name("Tecnologia da Informação")
    
    # Criar configuração
    config = memory_repo.create_search_config(
        SearchConfigCreate(
            profile_id=profile.id,
            search_type=SearchType.FREELANCE,
            primary_area_id=ti_area.id
        )
    )
    
    # Adicionar filtros
    positive = memory_repo.add_filter(
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.POSITIVE,
            keyword="Python"
        )
    )
    
    negative = memory_repo.add_filter(
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.NEGATIVE,
            keyword="Java"
        )
    )
    
    # Verificar separação
    assert positive.polarity == FilterPolarity.POSITIVE
    assert negative.polarity == FilterPolarity.NEGATIVE
    
    # keyword vazio deve falhar
    with pytest.raises(Exception):
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.POSITIVE,
            keyword=""
        )
    
    with pytest.raises(Exception):
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.POSITIVE,
            keyword="   "
        )


def test_onboarding_not_completed_by_bootstrap(
    profile_repo: ProfileRepository,
    seeded_taxonomy: TaxonomyRepository,
    memory_repo: MemoryRepository
):
    """Teste 13: Bootstrap não completa onboarding. Memory state sem config:
    onboarding_completed False e active_configuration None."""
    # Criar perfil (bootstrap não cria config)
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Obter memory state
    state = memory_repo.get_memory_state(profile.id)
    
    assert state.onboarding_completed is False
    assert state.active_configuration is None


def test_memory_state_reflects_data(
    profile_repo: ProfileRepository,
    seeded_taxonomy: TaxonomyRepository,
    memory_repo: MemoryRepository
):
    """Teste 14: Após criar config, filtros e guideline, get_memory_state e
    get_active_configuration refletem exatamente o gravado, guideline_text idêntico,
    origin None se omitida."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Obter área de TI
    ti_area = seeded_taxonomy.get_area_by_name("Tecnologia da Informação")
    
    # Criar configuração
    config = memory_repo.create_search_config(
        SearchConfigCreate(
            profile_id=profile.id,
            search_type=SearchType.BOTH,
            primary_area_id=ti_area.id,
            onboarding_completed=True
        )
    )
    
    # Adicionar filtros
    memory_repo.add_filter(
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.POSITIVE,
            keyword="Python"
        )
    )
    
    memory_repo.add_filter(
        SearchFilterCreate(
            search_config_id=config.id,
            polarity=FilterPolarity.NEGATIVE,
            keyword="Assembler"
        )
    )
    
    # Criar guideline sem origin
    guideline1 = memory_repo.create_guideline(
        LearnedGuidelineCreate(
            profile_id=profile.id,
            guideline_text="Sempre use type hints"
        )
    )
    
    # Criar guideline com origin
    guideline2 = memory_repo.create_guideline(
        LearnedGuidelineCreate(
            profile_id=profile.id,
            guideline_text="Prefira async/await",
            origin="user_feedback"
        )
    )
    
    # Obter configuração ativa
    active_config = memory_repo.get_active_configuration(profile.id)
    assert active_config is not None
    assert active_config.search_type == SearchType.BOTH
    assert active_config.onboarding_completed is True
    assert active_config.primary_area.name == "Tecnologia da Informação"
    assert "Python" in active_config.positive_filters
    assert "Assembler" in active_config.negative_filters
    
    # Obter memory state
    state = memory_repo.get_memory_state(profile.id)
    assert state.onboarding_completed is True
    assert state.active_configuration is not None
    assert len(state.learned_guidelines) == 2
    
    # Verificar guidelines
    guidelines_dict = {g.guideline_text: g for g in state.learned_guidelines}
    assert "Sempre use type hints" in guidelines_dict
    assert guidelines_dict["Sempre use type hints"].origin is None
    assert "Prefira async/await" in guidelines_dict
    assert guidelines_dict["Prefira async/await"].origin == "user_feedback"


def test_guideline_text_not_empty(memory_repo: MemoryRepository, profile_repo: ProfileRepository):
    """Teste adicional: guideline_text não pode ser vazio."""
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Texto vazio deve falhar
    with pytest.raises(Exception):
        LearnedGuidelineCreate(
            profile_id=profile.id,
            guideline_text=""
        )
    
    # Texto só com espaços deve falhar
    with pytest.raises(Exception):
        LearnedGuidelineCreate(
            profile_id=profile.id,
            guideline_text="   "
        )

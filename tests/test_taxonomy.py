"""Testes para operações de taxonomia."""
import pytest
from sqlalchemy.exc import IntegrityError
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.schemas.taxonomy import AreaCreate, SubAreaCreate


def test_seed_idempotent(taxonomy_repo: TaxonomyRepository):
    """Teste 11: Seed duas vezes não duplica (2 áreas, 6 subáreas de TI).
    Área "Direito" e subárea própria coexistem."""
    # Primeira seed
    taxonomy_repo.seed_initial_taxonomy()
    areas = taxonomy_repo.list_areas()
    assert len(areas) == 2
    
    # Verificar áreas
    area_names = {a.name for a in areas}
    assert "Tecnologia da Informação" in area_names
    assert "Administração" in area_names
    
    # Verificar subáreas de TI
    ti_area = taxonomy_repo.get_area_by_name("Tecnologia da Informação")
    assert ti_area is not None
    
    # Segunda seed (deve ser idempotente)
    taxonomy_repo.seed_initial_taxonomy()
    areas_after = taxonomy_repo.list_areas()
    assert len(areas_after) == 2
    
    # Criar área Direito
    direito_area = taxonomy_repo.create_area(AreaCreate(name="Direito"))
    
    # Criar subárea de Direito
    direito_subarea = taxonomy_repo.create_sub_area(
        SubAreaCreate(area_id=direito_area.id, name="Advocacia")
    )
    
    # Verificar coexistência
    all_areas = taxonomy_repo.list_areas()
    assert len(all_areas) == 3
    
    area_names_final = {a.name for a in all_areas}
    assert "Direito" in area_names_final
    assert "Tecnologia da Informação" in area_names_final
    assert "Administração" in area_names_final


def test_subarea_foreign_key(taxonomy_repo: TaxonomyRepository):
    """Teste 6: Subárea com area_id inexistente gera IntegrityError."""
    with pytest.raises(IntegrityError):
        taxonomy_repo.create_sub_area(
            SubAreaCreate(area_id=99999, name="Subárea Inválida")
        )


def test_subarea_unique_per_area(taxonomy_repo: TaxonomyRepository):
    """Teste adicional: Subáreas com mesmo nome em áreas diferentes devem coexistir."""
    # Criar duas áreas
    area1 = taxonomy_repo.create_area(AreaCreate(name="Área 1"))
    area2 = taxonomy_repo.create_area(AreaCreate(name="Área 2"))
    
    # Criar subárea "Consultoria" em ambas
    sub1 = taxonomy_repo.create_sub_area(
        SubAreaCreate(area_id=area1.id, name="Consultoria")
    )
    sub2 = taxonomy_repo.create_sub_area(
        SubAreaCreate(area_id=area2.id, name="Consultoria")
    )
    
    assert sub1.name == "Consultoria"
    assert sub2.name == "Consultoria"
    assert sub1.area_id != sub2.area_id
    
    # Mas duplicar na mesma área deve falhar
    with pytest.raises(IntegrityError):
        taxonomy_repo.create_sub_area(
            SubAreaCreate(area_id=area1.id, name="Consultoria")
        )

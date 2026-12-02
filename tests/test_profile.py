"""Testes para operações de perfil."""
import pytest
from decimal import Decimal
from sqlalchemy.exc import IntegrityError
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.schemas.profile import (
    ProfileCreate, ProfileUpdate, ExperienceCreate, ExperienceUpdate,
    EducationCreate, CertificationCreate, LanguageCreate,
    CompetencyCreate, CompetencyUpdate, PortfolioProjectCreate, PortfolioLinkCreate,
    CommercialPreferenceCreate, CommercialMinimumCreate
)
from freelance_hunter.database.enums import SkillLevel, ExperienceType, ResumeFormat
from freelance_hunter.domain.errors import SensitiveDataError


def test_create_and_read_profile(profile_repo: ProfileRepository):
    """Teste 1: Cria perfil válido e leitura devolve os mesmos dados."""
    profile_data = ProfileCreate(
        full_name="João Silva",
        email="joao@example.com",
        phone="+5511999999999",
        city="São Paulo",
        region="SP",
        postal_code="01310-100",
        country_code="BR"
    )
    
    created = profile_repo.create_profile(profile_data)
    assert created.full_name == "João Silva"
    assert created.email == "joao@example.com"
    assert created.phone == "+5511999999999"
    assert created.country_code == "BR"
    
    read = profile_repo.get_profile(created.id)
    assert read is not None
    assert read.full_name == created.full_name
    assert read.email == created.email


def test_profile_missing_required_fields(profile_repo: ProfileRepository):
    """Teste 2: ProfileCreate sem email, sem full_name ou sem country_code falha."""
    # Sem email
    with pytest.raises(Exception):
        ProfileCreate(
            full_name="João Silva",
            country_code="BR"
        )
    
    # Sem full_name
    with pytest.raises(Exception):
        ProfileCreate(
            email="joao@example.com",
            country_code="BR"
        )
    
    # Sem country_code
    with pytest.raises(Exception):
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com"
        )


def test_experience_validation(profile_repo: ProfileRepository):
    """Teste 3: Experience sem experience_type falha. Com type e sem company persiste company NULL."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Sem experience_type deve falhar
    with pytest.raises(Exception):
        ExperienceCreate(
            profile_id=profile.id,
            title="Desenvolvedor"
        )
    
    # Com type e sem company deve persistir company NULL
    exp_data = ExperienceCreate(
        profile_id=profile.id,
        experience_type=ExperienceType.FREELANCE,
        title="Desenvolvedor"
    )
    created_exp = profile_repo.create_experience(exp_data)
    assert created_exp.company is None
    assert created_exp.title == "Desenvolvedor"


def test_required_fields_validation(profile_repo: ProfileRepository):
    """Teste 4: Certification sem name, Project sem name, Language sem name/level, 
    Competency sem level, Education sem institution."""
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Certification sem name
    with pytest.raises(Exception):
        CertificationCreate(profile_id=profile.id, issuer="Oracle")
    
    # Project sem name
    with pytest.raises(Exception):
        PortfolioProjectCreate(profile_id=profile.id, description="Projeto legal")
    
    # Language sem name
    with pytest.raises(Exception):
        LanguageCreate(profile_id=profile.id, level=SkillLevel.INTERMEDIATE)
    
    # Competency sem level
    with pytest.raises(Exception):
        CompetencyCreate(profile_id=profile.id, name="Python")
    
    # Education sem institution
    with pytest.raises(Exception):
        EducationCreate(profile_id=profile.id, degree="Bacharel")


def test_foreign_key_constraints(profile_repo: ProfileRepository):
    """Teste 5: Experience com profile_id inexistente gera IntegrityError."""
    exp_data = ExperienceCreate(
        profile_id=99999,
        experience_type=ExperienceType.FORMAL_EMPLOYMENT,
        title="Desenvolvedor"
    )
    
    with pytest.raises(IntegrityError):
        profile_repo.create_experience(exp_data)


def test_update_preserves_existing_data(profile_repo: ProfileRepository):
    """Teste 7: Update de phone preserva email, nome e experiências já gravadas."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Criar experiência
    exp = profile_repo.create_experience(
        ExperienceCreate(
            profile_id=profile.id,
            experience_type=ExperienceType.FREELANCE,
            title="Desenvolvedor"
        )
    )
    
    # Atualizar apenas phone
    updated = profile_repo.update_profile(
        profile.id,
        ProfileUpdate(phone="+5511888888888")
    )
    
    assert updated.phone == "+5511888888888"
    assert updated.email == "joao@example.com"
    assert updated.full_name == "João Silva"
    
    # Verificar que experiência permanece
    full_profile = profile_repo.get_full_profile(profile.id)
    assert len(full_profile.experiences) == 1
    assert full_profile.experiences[0].title == "Desenvolvedor"


def test_competency_level_update(profile_repo: ProfileRepository):
    """Teste 8 e 9: Update de competency omitindo level mantém nível atual.
    Update explícito de level grava o novo valor."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Criar competência com nível BASIC_INTRODUCTORY
    comp = profile_repo.create_competency(
        CompetencyCreate(
            profile_id=profile.id,
            name="Python",
            level=SkillLevel.BASIC_INTRODUCTORY
        )
    )
    assert comp.level == SkillLevel.BASIC_INTRODUCTORY
    
    # Update omitindo level (deve manter BASIC_INTRODUCTORY)
    updated = profile_repo.update_competency(
        comp.id,
        CompetencyUpdate(name="Python 3")
    )
    assert updated.level == SkillLevel.BASIC_INTRODUCTORY
    assert updated.name == "Python 3"
    
    # Update explícito para INTERMEDIATE
    updated2 = profile_repo.update_competency(
        comp.id,
        CompetencyUpdate(level=SkillLevel.INTERMEDIATE)
    )
    assert updated2.level == SkillLevel.INTERMEDIATE


def test_full_profile_with_links_and_minimums(profile_repo: ProfileRepository):
    """Teste 15: Full profile consolidado inclui links do projeto e mínimos comerciais,
    e não inventa experiência."""
    # Criar perfil
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Criar projeto
    project = profile_repo.create_portfolio_project(
        PortfolioProjectCreate(
            profile_id=profile.id,
            name="Meu Projeto"
        )
    )
    
    # Criar links do projeto
    link1 = profile_repo.create_portfolio_link(
        PortfolioLinkCreate(
            project_id=project.id,
            url="https://github.com/user/repo",
            label="GitHub"
        )
    )
    
    # Criar preferência comercial
    pref = profile_repo.create_commercial_preference(
        CommercialPreferenceCreate(
            profile_id=profile.id,
            application_country="BR"
        )
    )
    
    # Criar mínimos
    min1 = profile_repo.create_commercial_minimum(
        CommercialMinimumCreate(
            commercial_preference_id=pref.id,
            currency_code="BRL",
            minimum_amount=Decimal("100.00")
        )
    )
    
    # Obter perfil completo
    full = profile_repo.get_full_profile(profile.id)
    
    assert len(full.portfolio_projects) == 1
    assert len(full.portfolio_projects[0].links) == 1
    assert full.portfolio_projects[0].links[0].url == "https://github.com/user/repo"
    
    assert full.commercial_preference is not None
    assert len(full.commercial_preference.minimums) == 1
    assert full.commercial_preference.minimums[0].currency_code == "BRL"
    assert full.commercial_preference.minimums[0].minimum_amount == Decimal("100.00")
    
    # Não deve inventar experiências
    assert len(full.experiences) == 0


def test_commercial_minimum_validation(profile_repo: ProfileRepository):
    """Teste 16: Mínimo comercial sem currency_code ou sem amount falha."""
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    pref = profile_repo.create_commercial_preference(
        CommercialPreferenceCreate(profile_id=profile.id)
    )
    
    # Sem currency_code
    with pytest.raises(Exception):
        CommercialMinimumCreate(
            commercial_preference_id=pref.id,
            minimum_amount=Decimal("100.00")
        )
    
    # Sem minimum_amount
    with pytest.raises(Exception):
        CommercialMinimumCreate(
            commercial_preference_id=pref.id,
            currency_code="BRL"
        )


def test_resume_format_null(profile_repo: ProfileRepository):
    """Teste 17: resume_format omitido permanece NULL."""
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR"
        )
    )
    
    # Criar preferência sem resume_format
    pref = profile_repo.create_commercial_preference(
        CommercialPreferenceCreate(profile_id=profile.id)
    )
    
    read_pref = profile_repo.get_commercial_preference(pref.id)
    assert read_pref.resume_format is None
    
    # Criar preferência com resume_format
    profile2 = profile_repo.create_profile(
        ProfileCreate(
            full_name="Maria Silva",
            email="maria@example.com",
            country_code="BR"
        )
    )
    
    pref2 = profile_repo.create_commercial_preference(
        CommercialPreferenceCreate(
            profile_id=profile2.id,
            resume_format=ResumeFormat.ONE_PAGE
        )
    )
    
    read_pref2 = profile_repo.get_commercial_preference(pref2.id)
    assert read_pref2.resume_format == ResumeFormat.ONE_PAGE

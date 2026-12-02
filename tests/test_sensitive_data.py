"""Testes para validação de dados sensíveis."""
import pytest
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.schemas.profile import ProfileCreate, ProfileUpdate
from freelance_hunter.domain.errors import SensitiveDataError


def test_br_rejects_sensitive_fields(profile_repo: ProfileRepository):
    """Teste 10 (parcial): BR rejeita payload com cpf ou pis."""
    # BR rejeita cpf
    with pytest.raises(SensitiveDataError) as exc_info:
        profile_repo.create_profile(
            ProfileCreate(
                full_name="João Silva",
                email="joao@example.com",
                country_code="BR",
                cpf="123.456.789-00"  # type: ignore
            )
        )
    assert "cpf" in str(exc_info.value).lower()
    
    # BR rejeita pis
    with pytest.raises(SensitiveDataError) as exc_info:
        profile_repo.create_profile(
            ProfileCreate(
                full_name="João Silva",
                email="joao@example.com",
                country_code="BR",
                pis="123.45678.90-1"  # type: ignore
            )
        )
    assert "pis" in str(exc_info.value).lower()


def test_us_rejects_nationality(profile_repo: ProfileRepository):
    """Teste 10 (parcial): US rejeita nationality."""
    with pytest.raises(SensitiveDataError) as exc_info:
        profile_repo.create_profile(
            ProfileCreate(
                full_name="John Doe",
                email="john@example.com",
                country_code="US",
                nationality="American"  # type: ignore
            )
        )
    assert "nationality" in str(exc_info.value).lower()


def test_de_rejects_konfession(profile_repo: ProfileRepository):
    """Teste 10 (parcial): DE rejeita konfession."""
    with pytest.raises(SensitiveDataError) as exc_info:
        profile_repo.create_profile(
            ProfileCreate(
                full_name="Hans Schmidt",
                email="hans@example.com",
                country_code="DE",
                konfession="Catholic"  # type: ignore
            )
        )
    assert "konfession" in str(exc_info.value).lower()


def test_unknown_country_rejects_universal(profile_repo: ProfileRepository):
    """Teste 10 (parcial): País desconhecido rejeita ssn."""
    with pytest.raises(SensitiveDataError) as exc_info:
        profile_repo.create_profile(
            ProfileCreate(
                full_name="Test User",
                email="test@example.com",
                country_code="XX",
                ssn="123-45-6789"  # type: ignore
            )
        )
    assert "ssn" in str(exc_info.value).lower()


def test_br_accepts_postal_code(profile_repo: ProfileRepository):
    """Teste 10 (parcial): BR aceita postal_code."""
    # Deve funcionar sem erro
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR",
            postal_code="01310-100"
        )
    )
    assert profile.postal_code == "01310-100"


def test_no_sensitive_data_stored(profile_repo: ProfileRepository):
    """Teste 10 (final): Nenhum valor proibido aparece no banco."""
    # Tentar criar com campo proibido deve falhar antes de persistir
    with pytest.raises(SensitiveDataError):
        profile_repo.create_profile(
            ProfileCreate(
                full_name="João Silva",
                email="joao@example.com",
                country_code="BR",
                cpf="123.456.789-00"  # type: ignore
            )
        )
    
    # Criar perfil válido
    profile = profile_repo.create_profile(
        ProfileCreate(
            full_name="João Silva",
            email="joao@example.com",
            country_code="BR",
            postal_code="01310-100"
        )
    )
    
    # Tentar atualizar com campo proibido
    with pytest.raises(SensitiveDataError):
        profile_repo.update_profile(
            profile.id,
            ProfileUpdate(pis="123.45678.90-1")  # type: ignore
        )
    
    # Verificar que perfil não foi alterado
    read_profile = profile_repo.get_profile(profile.id)
    assert read_profile.full_name == "João Silva"
    assert read_profile.postal_code == "01310-100"

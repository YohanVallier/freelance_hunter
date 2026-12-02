"""Entrevista inicial com um modelo simulado."""

import pytest

from freelance_hunter.assistant.errors import OnboardingIncompleteError
from freelance_hunter.assistant.onboarding import OnboardingService
from freelance_hunter.assistant.schemas import OnboardingDraft
from freelance_hunter.assistant.simple_assistant import SimpleAssistantAI
from freelance_hunter.database.enums import SkillLevel


class ScriptedLLM:
    """Devolve JSON fixo, na ordem das chamadas."""

    def __init__(self, payloads: list[dict]) -> None:
        self.payloads = payloads
        self.calls = 0

    def complete_json(self, *, system: str, user: str) -> dict:
        self.calls += 1
        return self.payloads[self.calls - 1]


def _service(profile_repo, taxonomy_repo, memory_repo, payloads) -> tuple[OnboardingService, ScriptedLLM]:
    client = ScriptedLLM(payloads)
    return OnboardingService(
        profile_repo,
        taxonomy_repo,
        memory_repo,
        SimpleAssistantAI(client),
    ), client


def test_interview_saves_only_stated_facts(profile_repo, taxonomy_repo, memory_repo, seeded_taxonomy):
    """A entrevista grava o que foi dito e não cria experiência inventada."""
    payload = {
        "search": {
            "search_type": "FREELANCE",
            "area_name": "Tecnologia da Informação",
            "subarea_names": ["Automação Python", "IA/NLP"],
            "positive_keywords": [],
            "negative_keywords": [],
        },
        "profile": {
            "full_name": "Ana Souza",
            "email": "ana@example.com",
            "country_code": "Brasil",
            "competencies": [{"name": "Python", "level": "BASIC_INTRODUCTORY"}],
        },
    }
    service, client = _service(profile_repo, taxonomy_repo, memory_repo, [payload])
    draft = OnboardingDraft()
    assert "freelancer" in service.next_question(draft).lower()

    areas = [item.name for item in taxonomy_repo.list_areas()]
    draft = service.apply_user_text(draft, "Quero freelancer em TI com Python básico.", areas, {})
    assert client.calls == 1
    assert service.missing_requirements(draft) == []
    summary = service.summary_text(draft)
    assert "Ana Souza" in summary
    assert "nenhuma informada" in summary
    assert "Acme" not in summary

    profile_id = service.commit(draft)
    full = profile_repo.get_full_profile(profile_id)
    assert full is not None
    assert full.country_code == "BR"
    assert full.experiences == []
    assert full.competencies[0].level == SkillLevel.BASIC_INTRODUCTORY
    state = memory_repo.get_memory_state(profile_id)
    assert state.onboarding_completed is True
    assert state.active_configuration is not None
    assert {item.name for item in state.active_configuration.subareas} == {
        "Automação Python",
        "IA/NLP",
    }


def test_commit_rejects_missing_email(profile_repo, taxonomy_repo, memory_repo, seeded_taxonomy):
    """Sem e-mail a memória de onboarding não é gravada."""
    service, _client = _service(profile_repo, taxonomy_repo, memory_repo, [])
    draft = OnboardingDraft.model_validate(
        {
            "search": {"search_type": "FREELANCE", "area_name": "Administração"},
            "profile": {
                "full_name": "Ana Souza",
                "country_code": "BR",
                "competencies": [{"name": "Excel", "level": "BASIC_INTRODUCTORY"}],
            },
        }
    )
    with pytest.raises(OnboardingIncompleteError):
        service.commit(draft)
    assert profile_repo.get_profile(1) is None

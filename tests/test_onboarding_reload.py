"""Depois da confirmação, a entrevista não chama o modelo de novo."""

import pytest

from freelance_hunter.assistant.onboarding import OnboardingService
from freelance_hunter.assistant.schemas import OnboardingDraft
from freelance_hunter.assistant.simple_assistant import SimpleAssistantAI


class RaisingLLM:
    """Falha se a recarga tentar falar com o modelo."""

    def complete_json(self, *, system: str, user: str) -> dict:
        raise AssertionError("A recarga não deve chamar o modelo.")


class ScriptedLLM:
    """Uma resposta completa para concluir a entrevista."""

    def complete_json(self, *, system: str, user: str) -> dict:
        return {
            "search": {
                "search_type": "JOB",
                "area_name": "Administração",
                "subarea_names": [],
            },
            "profile": {
                "full_name": "Bruno Lima",
                "email": "bruno@example.com",
                "country_code": "BR",
                "competencies": [{"name": "Planilhas", "level": "INTERMEDIATE"}],
            },
        }


def test_reload_skips_interview(profile_repo, taxonomy_repo, memory_repo, seeded_taxonomy):
    """Com onboarding concluído, a memória volta sem nova pergunta ao modelo."""
    service = OnboardingService(
        profile_repo, taxonomy_repo, memory_repo, SimpleAssistantAI(ScriptedLLM())
    )
    draft = service.apply_user_text(OnboardingDraft(), "emprego em administração", [], {})
    profile_id = service.commit(draft)

    reloaded = OnboardingService(
        profile_repo, taxonomy_repo, memory_repo, SimpleAssistantAI(RaisingLLM())
    )
    assert reloaded.needs_interview(profile_id) is False
    state = memory_repo.get_memory_state(profile_id)
    assert state.onboarding_completed is True
    assert state.active_configuration is not None
    assert state.active_configuration.primary_area.name == "Administração"
    with pytest.raises(AssertionError):
        RaisingLLM().complete_json(system="", user="")

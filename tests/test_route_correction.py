"""Correção de rota grava a busca e preserva o perfil."""

from freelance_hunter.assistant.onboarding import OnboardingService
from freelance_hunter.assistant.route_correction import apply_route_correction
from freelance_hunter.assistant.schemas import OnboardingDraft, RouteCorrectionProposal
from freelance_hunter.assistant.simple_assistant import SimpleAssistantAI, merge_draft
from freelance_hunter.assistant.schemas import OnboardingExtraction
from freelance_hunter.database.enums import FilterPolarity, SkillLevel


class ScriptedLLM:
    """Resposta mínima para deixar o onboarding pronto."""

    def complete_json(self, *, system: str, user: str) -> dict:
        return {
            "search": {
                "search_type": "FREELANCE",
                "area_name": "Tecnologia da Informação",
                "subarea_names": ["Automação Python"],
                "positive_keywords": ["python"],
            },
            "profile": {
                "full_name": "Ana Souza",
                "email": "ana@example.com",
                "country_code": "BR",
                "competencies": [{"name": "Python", "level": "BASIC_INTRODUCTORY"}],
            },
        }


def test_route_correction_updates_memory_not_profile(
    profile_repo, taxonomy_repo, memory_repo, seeded_taxonomy
):
    """Palavra negativa e diretriz entram na memória. O nome do perfil fica."""
    service = OnboardingService(
        profile_repo, taxonomy_repo, memory_repo, SimpleAssistantAI(ScriptedLLM())
    )
    draft = service.apply_user_text(OnboardingDraft(), "texto", [], {})
    profile_id = service.commit(draft)

    proposal = RouteCorrectionProposal(
        explanation="Vou evitar freelas de apostas.",
        add_negative_keywords=["apostas"],
        guidelines=["Não enviar currículo para vagas de apostas."],
        profile_fact_changes=["Mudar o nome para outro"],
    )
    result = apply_route_correction(taxonomy_repo, memory_repo, profile_id, proposal)

    state = memory_repo.get_memory_state(profile_id)
    assert state.active_configuration is not None
    assert "apostas" in state.active_configuration.negative_filters
    assert "python" in state.active_configuration.positive_filters
    assert state.learned_guidelines[0].guideline_text == "Não enviar currículo para vagas de apostas."
    assert state.learned_guidelines[0].origin == "modulo_2"
    assert profile_repo.get_profile(profile_id).full_name == "Ana Souza"
    assert result.pending_profile_changes == ["Mudar o nome para outro"]
    assert FilterPolarity.NEGATIVE.value == "NEGATIVE"


def test_merge_does_not_promote_level_or_invent_experience():
    """Nível já dito permanece e experiência sem tipo não entra."""
    first = OnboardingExtraction.model_validate(
        {
            "profile": {
                "competencies": [{"name": "Python", "level": "BASIC_INTRODUCTORY"}],
            }
        }
    )
    draft = merge_draft(OnboardingDraft(), first)
    second = OnboardingExtraction.model_validate(
        {
            "profile": {
                "competencies": [{"name": "Python", "level": "EXPERT"}],
                "experiences": [{"company": "Acme"}],
            }
        }
    )
    merged = merge_draft(draft, second)
    assert merged.profile.competencies[0].level == SkillLevel.BASIC_INTRODUCTORY
    assert merged.profile.experiences == []

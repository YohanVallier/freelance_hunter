"""Acesso ao banco e textos fixos da interface."""

from pathlib import Path

import streamlit as st
from sqlalchemy import select

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.assistant.client import HttpxLLMClient
from freelance_hunter.assistant.onboarding import OnboardingService
from freelance_hunter.assistant.simple_assistant import SimpleAssistantAI
from freelance_hunter.assistant.stubs import ProspectingStub
from freelance_hunter.bootstrap import bootstrap
from freelance_hunter.core.config import Settings
from freelance_hunter.database.session import create_session_factory
from freelance_hunter.models.profile import Profile
from freelance_hunter.models.taxonomy import SubArea
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository

LOCAL_HELP = (
    "No painel há quatro ações. Iniciar ou pausar só marca a prospecção: nada é enviado. "
    "Corrigir busca muda área, subáreas e palavras para incluir ou evitar. "
    "Editar perfil altera contato, preferências e o nível de uma competência, sem inventar experiência. "
    "Status mostra que ainda não houve envios."
)


@st.cache_resource
def session_factory():
    """Cria as tabelas uma vez e devolve a fábrica de sessões."""
    settings = Settings()
    bootstrap(settings.database_url)
    return create_session_factory(settings.database_url)


def settings() -> Settings:
    """Lê a configuração atual, inclusive a chave do modelo."""
    return Settings()


def open_services(session):
    """Monta os repositórios e o assistente para uma sessão."""
    current = settings()
    profiles = ProfileRepository(session)
    taxonomy = TaxonomyRepository(session)
    memory = MemoryRepository(session)
    assistant = SimpleAssistantAI(
        HttpxLLMClient(
            api_key=current.llm_api_key,
            base_url=current.llm_base_url,
            model=current.llm_model,
        )
    )
    service = OnboardingService(profiles, taxonomy, memory, assistant)
    return profiles, taxonomy, memory, assistant, service


def local_profile_id(session) -> int | None:
    """Devolve o primeiro perfil local, se existir."""
    return session.scalar(select(Profile.id).limit(1))


def catalog(taxonomy: TaxonomyRepository) -> tuple[list[str], dict[str, list[str]]]:
    """Lista áreas e subáreas já gravadas para a entrevista."""
    taxonomy.seed_initial_taxonomy()
    areas = [item.name for item in taxonomy.list_areas()]
    subareas: dict[str, list[str]] = {}
    for name in areas:
        area = taxonomy.get_area_by_name(name)
        if area is None:
            continue
        rows = taxonomy.session.scalars(select(SubArea).where(SubArea.area_id == area.id)).all()
        subareas[name] = [row.name for row in rows]
    return areas, subareas


def prospecting() -> ProspectingStub:
    """Mantém o gancho de prospecção entre as páginas."""
    if "prospecting" not in st.session_state:
        st.session_state.prospecting = ProspectingStub()
    return st.session_state.prospecting


def show_help(assistant: SimpleAssistantAI) -> None:
    """Chat curto de orientação. Sem chave, usa o texto local."""
    question = st.text_input("Como uso este programa?", key="help_question")
    if not question:
        return
    if not settings().llm_api_key.strip():
        st.info(LOCAL_HELP)
        return
    try:
        reply = assistant.help_user(question, LOCAL_HELP)
    except Exception as exc:  # noqa: BLE001 - a tela traduz qualquer falha da API
        st.error(str(exc))
        return
    st.write(reply.message)

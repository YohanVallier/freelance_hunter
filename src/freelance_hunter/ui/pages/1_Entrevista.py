"""Entrevista inicial guiada."""

from pathlib import Path

import streamlit as st

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.assistant.errors import LLMNotConfiguredError, LLMResponseError  # noqa: E402
from freelance_hunter.assistant.schemas import OnboardingDraft  # noqa: E402
from freelance_hunter.ui.common import (  # noqa: E402
    catalog,
    local_profile_id,
    open_services,
    session_factory,
    settings,
)

st.set_page_config(page_title="Entrevista", page_icon="💬", layout="centered")
st.title("Vamos configurar sua busca")
st.caption("Responda com frases curtas. Se quiser, cole seu currículo.")

if "draft" not in st.session_state:
    st.session_state.draft = OnboardingDraft()
if "chat" not in st.session_state:
    st.session_state.chat = []

session = session_factory()()
try:
    _profiles, taxonomy, _memory, _assistant, service = open_services(session)
    profile_id = local_profile_id(session)
    if not service.needs_interview(profile_id):
        st.success("Sua configuração já está salva. Não vou repetir as perguntas.")
        if st.button("Ir para o painel"):
            st.switch_page("streamlit_app.py")
        st.stop()

    areas, subareas = catalog(taxonomy)
    draft: OnboardingDraft = st.session_state.draft
    ti_options = subareas.get("Tecnologia da Informação", [])
    if not st.session_state.chat:
        st.session_state.chat.append(
            {"role": "assistant", "text": service.next_question(draft, ti_options)}
        )

    for message in st.session_state.chat:
        with st.chat_message(message["role"]):
            st.write(message["text"])

    if not service.missing_requirements(draft):
        st.info(service.summary_text(draft))
        confirm, redo = st.columns(2)
        with confirm:
            if st.button("Confirmar e salvar"):
                profile_id = service.commit(draft)
                st.session_state.draft = OnboardingDraft()
                st.session_state.chat = []
                st.success("Pronto. Suas respostas foram salvas.")
                st.switch_page("streamlit_app.py")
        with redo:
            if st.button("Quero corrigir"):
                st.session_state.chat.append(
                    {
                        "role": "assistant",
                        "text": "Escreva o que precisa mudar. Eu só altero o que você disser.",
                    }
                )
                st.rerun()

    answer = st.chat_input("Sua resposta")
    if answer:
        if not settings().llm_api_key.strip():
            st.error(
                "Para a entrevista com IA, preencha LLM_API_KEY no arquivo .env e abra de novo."
            )
            st.stop()
        st.session_state.chat.append({"role": "user", "text": answer})
        try:
            draft = service.apply_user_text(draft, answer, areas, subareas)
        except (LLMNotConfiguredError, LLMResponseError) as exc:
            st.error(str(exc))
            st.stop()
        st.session_state.draft = draft
        if service.missing_requirements(draft):
            st.session_state.chat.append(
                {"role": "assistant", "text": service.next_question(draft, ti_options)}
            )
        else:
            st.session_state.chat.append(
                {"role": "assistant", "text": service.summary_text(draft)}
            )
        st.rerun()
finally:
    session.close()

"""Correção de rota da busca."""

from pathlib import Path

import streamlit as st

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.assistant.errors import LLMNotConfiguredError, LLMResponseError  # noqa: E402
from freelance_hunter.assistant.route_correction import (  # noqa: E402
    apply_route_correction,
    describe_search,
)
from freelance_hunter.ui.common import (  # noqa: E402
    local_profile_id,
    open_services,
    session_factory,
    settings,
    show_help,
)

st.set_page_config(page_title="Corrigir busca", page_icon="🧭", layout="centered")
st.title("Corrigir a busca")
st.write("Conte o que está vindo errado. Exemplo: estão aparecendo freelas de apostas.")

session = session_factory()()
try:
    _profiles, taxonomy, memory, assistant, service = open_services(session)
    profile_id = local_profile_id(session)
    if service.needs_interview(profile_id):
        st.switch_page("pages/1_Entrevista.py")

    state = memory.get_memory_state(profile_id)
    st.caption(describe_search(state))
    complaint = st.text_area("O que está errado?")
    if st.button("Ver o ajuste"):
        if not settings().llm_api_key.strip():
            st.error("Preencha LLM_API_KEY no arquivo .env para usar a correção com IA.")
        else:
            try:
                proposal = assistant.propose_route_correction(complaint, describe_search(state))
            except (LLMNotConfiguredError, LLMResponseError) as exc:
                st.error(str(exc))
            else:
                st.session_state.route_proposal = proposal

    proposal = st.session_state.get("route_proposal")
    if proposal is not None:
        st.subheader("Ajuste sugerido")
        st.write(proposal.explanation)
        if proposal.area_name:
            st.write(f"Nova área: {proposal.area_name}")
        if proposal.subarea_names is not None:
            st.write("Subáreas: " + (", ".join(proposal.subarea_names) or "nenhuma"))
        if proposal.add_positive_keywords:
            st.write("Incluir: " + ", ".join(proposal.add_positive_keywords))
        if proposal.add_negative_keywords:
            st.write("Evitar: " + ", ".join(proposal.add_negative_keywords))
        if proposal.guidelines:
            st.write("Diretrizes: " + " ".join(proposal.guidelines))
        if proposal.profile_fact_changes:
            st.warning(
                "Estes pontos mudariam fatos do seu perfil e não foram aplicados: "
                + " ".join(proposal.profile_fact_changes)
            )
        if st.button("Aplicar na busca"):
            result = apply_route_correction(taxonomy, memory, profile_id, proposal)
            for line in result.applied_lines:
                st.write(line)
            if result.pending_profile_changes:
                st.info(
                    "Fatos do perfil continuam iguais. Para mudá-los, use Editar perfil e confirme você mesmo."
                )
            del st.session_state.route_proposal
            st.success("Busca atualizada.")

    st.divider()
    show_help(assistant)
    if st.button("Voltar ao painel"):
        st.switch_page("streamlit_app.py")
finally:
    session.close()

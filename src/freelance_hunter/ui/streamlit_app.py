"""Painel principal do Freelance Hunter."""

from pathlib import Path

import streamlit as st

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.ui.common import (  # noqa: E402
    local_profile_id,
    open_services,
    prospecting,
    session_factory,
    show_help,
)

st.set_page_config(page_title="Freelance Hunter", page_icon="🏹", layout="centered")
st.title("Freelance Hunter")
st.caption("Suas respostas ficam salvas neste computador.")

session = session_factory()()
try:
    _profiles, _taxonomy, memory, assistant, service = open_services(session)
    profile_id = local_profile_id(session)
    if service.needs_interview(profile_id):
        st.switch_page("pages/1_Entrevista.py")
    state = memory.get_memory_state(profile_id)
    config = state.active_configuration
    stub = prospecting()
    status = stub.status()

    if config is not None:
        st.subheader(f"Busca salva: {config.primary_area.name}")
        st.write(f"Tipo: {config.search_type.value}.")
        if config.subareas:
            st.write("Serviços: " + ", ".join(item.name for item in config.subareas) + ".")
    st.write(status.message)

    left, right = st.columns(2)
    with left:
        if status.running:
            if st.button("Pausar prospecção"):
                st.success(stub.pause())
                st.rerun()
        elif st.button("Iniciar prospecção"):
            st.success(stub.start())
            st.rerun()
        if st.button("Corrigir busca com IA"):
            st.switch_page("pages/2_Corrigir_Busca.py")
    with right:
        if st.button("Editar perfil e preferências"):
            st.switch_page("pages/3_Editar_Perfil.py")
        if st.button("Ver status e envios"):
            st.switch_page("pages/4_Status_Envios.py")

    st.divider()
    show_help(assistant)
finally:
    session.close()

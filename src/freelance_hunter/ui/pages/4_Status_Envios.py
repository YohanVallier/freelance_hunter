"""Status local da prospecção e lista vazia de envios."""

from pathlib import Path

import streamlit as st

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.ui.common import (  # noqa: E402
    local_profile_id,
    open_services,
    prospecting,
    session_factory,
)

st.set_page_config(page_title="Status e envios", page_icon="📬", layout="centered")
st.title("Status e envios")

session = session_factory()()
try:
    _profiles, _taxonomy, _memory, _assistant, service = open_services(session)
    profile_id = local_profile_id(session)
    if service.needs_interview(profile_id):
        st.switch_page("pages/1_Entrevista.py")

    status = prospecting().status()
    st.write(status.message)
    st.subheader("Envios")
    if not status.sends:
        st.write("Nenhum envio registrado. O registro de envios chega no próximo módulo.")
    else:
        for item in status.sends:
            st.write(item)
    if st.button("Voltar ao painel"):
        st.switch_page("streamlit_app.py")
finally:
    session.close()

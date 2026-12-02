"""Edição manual de contato, preferências e nível de competência."""

from pathlib import Path

import streamlit as st

from freelance_hunter.ui.bootstrap_path import ensure_src_on_path

ensure_src_on_path(Path(__file__))

from freelance_hunter.database.enums import ResumeFormat, SkillLevel  # noqa: E402
from freelance_hunter.schemas.profile import (  # noqa: E402
    CommercialPreferenceCreate,
    CommercialPreferenceUpdate,
    CompetencyUpdate,
    ProfileUpdate,
)
from freelance_hunter.ui.common import local_profile_id, open_services, session_factory  # noqa: E402

st.set_page_config(page_title="Editar perfil", page_icon="✏️", layout="centered")
st.title("Editar perfil e preferências")
st.caption("Só gravamos o que você alterar aqui. Nada é completado por suposição.")

session = session_factory()()
try:
    profiles, _taxonomy, _memory, _assistant, service = open_services(session)
    profile_id = local_profile_id(session)
    if service.needs_interview(profile_id):
        st.switch_page("pages/1_Entrevista.py")

    full = profiles.get_full_profile(profile_id)
    if full is None:
        st.error("Não encontrei o perfil salvo.")
        st.stop()

    with st.form("contact"):
        full_name = st.text_input("Nome", value=full.full_name)
        email = st.text_input("E-mail", value=full.email)
        phone = st.text_input("Telefone", value=full.phone or "")
        city = st.text_input("Cidade", value=full.city or "")
        region = st.text_input("Estado ou região", value=full.region or "")
        postal_code = st.text_input("CEP", value=full.postal_code or "")
        country_code = st.text_input("País (duas letras)", value=full.country_code)
        preference = full.commercial_preference
        application_country = st.text_input(
            "País da candidatura (duas letras, ou deixe vazio)",
            value=(preference.application_country if preference and preference.application_country else ""),
        )
        application_language = st.text_input(
            "Idioma da candidatura",
            value=(preference.application_language if preference and preference.application_language else ""),
        )
        format_labels = {
            "Não informado": None,
            "1 página": ResumeFormat.ONE_PAGE,
            "2 páginas": ResumeFormat.TWO_PAGES,
            "Conforme a necessidade": ResumeFormat.AS_NEEDED,
        }
        current_format = "Não informado"
        if preference and preference.resume_format is not None:
            current_format = {value: key for key, value in format_labels.items()}[preference.resume_format]
        resume_choice = st.selectbox(
            "Formato do currículo",
            list(format_labels),
            index=list(format_labels).index(current_format),
        )
        save_contact = st.form_submit_button("Salvar contato e preferências")

    if save_contact:
        profiles.update_profile(
            full.id,
            ProfileUpdate(
                full_name=full_name.strip() or full.full_name,
                email=email.strip() or full.email,
                phone=phone.strip() or None,
                city=city.strip() or None,
                region=region.strip() or None,
                postal_code=postal_code.strip() or None,
                country_code=country_code.strip().upper() or full.country_code,
            ),
        )
        country = application_country.strip().upper() or None
        language = application_language.strip() or None
        resume_format = format_labels[resume_choice]
        if preference is None:
            profiles.create_commercial_preference(
                CommercialPreferenceCreate(
                    profile_id=full.id,
                    application_country=country,
                    application_language=language,
                    resume_format=resume_format,
                )
            )
        else:
            profiles.update_commercial_preference(
                preference.id,
                CommercialPreferenceUpdate(
                    application_country=country,
                    application_language=language,
                    resume_format=resume_format,
                ),
            )
        st.success("Contato e preferências salvos.")

    st.subheader("Competências")
    if not full.competencies:
        st.write("Nenhuma competência informada.")
    level_values = list(SkillLevel)
    for competency in full.competencies:
        choice = st.selectbox(
            competency.name,
            level_values,
            index=level_values.index(competency.level),
            format_func=lambda item: item.value,
            key=f"level-{competency.id}",
        )
        if st.button(f"Salvar nível de {competency.name}", key=f"save-{competency.id}"):
            if choice != competency.level:
                profiles.update_competency(competency.id, CompetencyUpdate(level=choice))
                st.success("Nível atualizado com o que você escolheu.")
            else:
                st.info("O nível continua o mesmo.")

    if full.experiences:
        st.subheader("Experiências já informadas")
        for item in full.experiences:
            company = item.company or "empresa não informada"
            title = item.title or "cargo não informado"
            st.write(f"{item.experience_type.value}: {title} — {company}")

    if st.button("Voltar ao painel"):
        st.switch_page("streamlit_app.py")
finally:
    session.close()

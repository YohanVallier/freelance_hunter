"""Entrevista inicial e gravação confirmada no Módulo 1."""

from pydantic import TypeAdapter, ValidationError
from pydantic import EmailStr
from sqlalchemy import select

from freelance_hunter.assistant.errors import OnboardingIncompleteError
from freelance_hunter.assistant.schemas import (
    OnboardingDraft,
    ProfileExtraction,
    SearchSetup,
)
from freelance_hunter.assistant.simple_assistant import SimpleAssistantAI
from freelance_hunter.database.enums import FilterPolarity
from freelance_hunter.models.taxonomy import SubArea
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.schemas.memory import SearchConfigCreate, SearchConfigUpdate, SearchFilterCreate
from freelance_hunter.schemas.profile import (
    CertificationCreate,
    CommercialMinimumCreate,
    CommercialPreferenceCreate,
    CompetencyCreate,
    EducationCreate,
    ExperienceCreate,
    LanguageCreate,
    PortfolioLinkCreate,
    PortfolioProjectCreate,
    ProfileCreate,
)
from freelance_hunter.schemas.taxonomy import AreaCreate, SubAreaCreate

TI_AREA = "Tecnologia da Informação"
_EMAIL = TypeAdapter(EmailStr)
_COUNTRY_ALIASES = {"brasil": "BR", "brazil": "BR", "br": "BR"}


class OnboardingService:
    """Conduz a entrevista e só grava o perfil depois da confirmação."""

    def __init__(
        self,
        profiles: ProfileRepository,
        taxonomy: TaxonomyRepository,
        memory: MemoryRepository,
        assistant: SimpleAssistantAI,
    ) -> None:
        self.profiles = profiles
        self.taxonomy = taxonomy
        self.memory = memory
        self.assistant = assistant

    def needs_interview(self, profile_id: int | None) -> bool:
        """Verdadeiro quando a memória inicial ainda não foi confirmada."""
        if profile_id is None:
            return True
        state = self.memory.get_memory_state(profile_id)
        return not state.onboarding_completed

    def apply_user_text(
        self,
        draft: OnboardingDraft,
        user_text: str,
        catalog_areas: list[str],
        catalog_subareas: dict[str, list[str]],
    ) -> OnboardingDraft:
        """Pede ao assistente para estruturar o texto e acumula o rascunho."""
        return self.assistant.parse_onboarding_input(
            draft, user_text, catalog_areas, catalog_subareas
        )

    def missing_requirements(self, draft: OnboardingDraft) -> list[str]:
        """Lista, em português simples, o que ainda impede gravar a memória."""
        missing: list[str] = []
        search = draft.search
        profile = draft.profile
        if search.search_type is None:
            missing.append("se você busca freelancer, emprego ou ambos")
        if not search.area_name:
            missing.append("a área profissional")
        elif _needs_ti_subarea(search) and not search.subarea_names:
            missing.append("ao menos uma subárea de TI para freelancer")
        if not profile.full_name:
            missing.append("seu nome")
        if not _valid_email(profile.email):
            missing.append("seu e-mail")
        if not _valid_country(profile.country_code):
            missing.append("o país, com duas letras (por exemplo BR)")
        if not any(item.name and item.level for item in profile.competencies):
            missing.append("ao menos uma competência com o nível que você informar")
        return missing

    def next_question(self, draft: OnboardingDraft, catalog_subareas: list[str] | None = None) -> str:
        """Pergunta curta e fixa sobre a primeira lacuna."""
        missing = self.missing_requirements(draft)
        if not missing:
            return "Está tudo certo para eu mostrar o resumo e gravar?"
        first = missing[0]
        if first.startswith("se você busca"):
            return "Você busca trabalho freelancer, um emprego ou os dois?"
        if first == "a área profissional":
            return "Qual é a sua área? Por exemplo: Tecnologia da Informação ou Administração."
        if first.startswith("ao menos uma subárea"):
            options = catalog_subareas or []
            listed = "; ".join(options) if options else "as subáreas que você quiser atender"
            return f"Quais destes serviços você quer oferecer? {listed}."
        if first == "seu nome":
            return "Qual é o seu nome completo?"
        if first == "seu e-mail":
            return "Qual e-mail de contato devo guardar?"
        if first.startswith("o país"):
            return "Em que país você está? Pode responder BR, Brasil ou outra sigla de duas letras."
        return (
            "Cite uma competência e o nível: básico, intermediário, avançado ou especialista. "
            "Exemplo: Python, básico."
        )

    def summary_text(self, draft: OnboardingDraft) -> str:
        """Resume em linguagem simples só o que está no rascunho."""
        profile = draft.profile
        search = draft.search
        lines = [
            f"Nome: {profile.full_name or 'não informado'}.",
            f"E-mail: {profile.email or 'não informado'}.",
            f"País: {normalize_country(profile.country_code) or 'não informado'}.",
            f"Busca: {_search_label(search)}.",
            f"Área: {search.area_name or 'não informada'}.",
            "Subáreas: " + (", ".join(search.subarea_names) if search.subarea_names else "nenhuma informada") + ".",
        ]
        if profile.competencies:
            skills = ", ".join(
                f"{item.name} ({item.level.value})" for item in profile.competencies if item.name and item.level
            )
            lines.append(f"Competências: {skills or 'nenhuma informada'}.")
        else:
            lines.append("Competências: nenhuma informada.")
        stated = [item for item in profile.experiences if item.experience_type]
        if stated:
            lines.append(f"Experiências informadas: {len(stated)}.")
        else:
            lines.append("Experiências: nenhuma informada.")
        lines.append("O que não aparece aqui continua desconhecido. Nada foi inventado.")
        return " ".join(lines)

    def commit(self, draft: OnboardingDraft) -> int:
        """Grava perfil, taxonomia e memória. Só então marca o onboarding."""
        missing = self.missing_requirements(draft)
        if missing:
            raise OnboardingIncompleteError(missing)

        self.taxonomy.seed_initial_taxonomy()
        area = self._ensure_area(draft.search.area_name or "")
        subarea_ids = self._ensure_subareas(area.id, draft.search.subarea_names)
        profile = self.profiles.create_profile(
            ProfileCreate(
                full_name=draft.profile.full_name or "",
                email=draft.profile.email or "",
                phone=draft.profile.phone,
                city=draft.profile.city,
                region=draft.profile.region,
                postal_code=draft.profile.postal_code,
                country_code=normalize_country(draft.profile.country_code) or "",
            )
        )
        self._save_profile_details(profile.id, draft.profile)
        assert draft.search.search_type is not None
        config = self.memory.create_search_config(
            SearchConfigCreate(
                profile_id=profile.id,
                search_type=draft.search.search_type,
                primary_area_id=area.id,
                onboarding_completed=False,
            )
        )
        self.memory.set_subareas(config.id, subarea_ids)
        for keyword in draft.search.positive_keywords:
            self.memory.add_filter(
                SearchFilterCreate(
                    search_config_id=config.id,
                    polarity=FilterPolarity.POSITIVE,
                    keyword=keyword,
                )
            )
        for keyword in draft.search.negative_keywords:
            self.memory.add_filter(
                SearchFilterCreate(
                    search_config_id=config.id,
                    polarity=FilterPolarity.NEGATIVE,
                    keyword=keyword,
                )
            )
        self.memory.update_search_config(
            config.id, SearchConfigUpdate(onboarding_completed=True)
        )
        return profile.id

    def _ensure_area(self, name: str):
        found = self.taxonomy.get_area_by_name(name)
        if found is not None:
            return found
        return self.taxonomy.create_area(AreaCreate(name=name))

    def _ensure_subareas(self, area_id: int, names: list[str]) -> list[int]:
        ids: list[int] = []
        for name in names:
            existing = self.taxonomy.session.scalar(
                select(SubArea).where(SubArea.area_id == area_id, SubArea.name == name)
            )
            if existing is not None:
                ids.append(existing.id)
                continue
            created = self.taxonomy.create_sub_area(SubAreaCreate(area_id=area_id, name=name))
            ids.append(created.id)
        return ids

    def _save_profile_details(self, profile_id: int, profile: ProfileExtraction) -> None:
        for item in profile.competencies:
            if item.name and item.level:
                self.profiles.create_competency(
                    CompetencyCreate(profile_id=profile_id, name=item.name, level=item.level)
                )
        for item in profile.experiences:
            if item.experience_type is None:
                continue
            self.profiles.create_experience(
                ExperienceCreate(
                    profile_id=profile_id,
                    experience_type=item.experience_type,
                    title=item.title,
                    company=item.company,
                    description=item.description,
                    start_date=item.start_date,
                    end_date=item.end_date,
                )
            )
        for item in profile.educations:
            if not item.institution:
                continue
            self.profiles.create_education(
                EducationCreate(
                    profile_id=profile_id,
                    institution=item.institution,
                    degree=item.degree,
                    field_of_study=item.field_of_study,
                    start_date=item.start_date,
                    end_date=item.end_date,
                )
            )
        for item in profile.certifications:
            if not item.name:
                continue
            self.profiles.create_certification(
                CertificationCreate(
                    profile_id=profile_id,
                    name=item.name,
                    issuer=item.issuer,
                    credential_url=item.credential_url,
                    issue_date=item.issue_date,
                )
            )
        for item in profile.languages:
            if item.name and item.level:
                self.profiles.create_language(
                    LanguageCreate(profile_id=profile_id, name=item.name, level=item.level)
                )
        for item in profile.projects:
            if not item.name:
                continue
            project = self.profiles.create_portfolio_project(
                PortfolioProjectCreate(
                    profile_id=profile_id, name=item.name, description=item.description
                )
            )
            for link in item.links:
                if not link.url:
                    continue
                self.profiles.create_portfolio_link(
                    PortfolioLinkCreate(project_id=project.id, url=link.url, label=link.label)
                )
        commercial = profile.commercial
        if commercial is None:
            return
        country = normalize_country(commercial.application_country)
        if country is not None and len(country) != 2:
            country = None
        has_preference = any(
            (country, commercial.application_language, commercial.resume_format)
        )
        minimums = [
            item
            for item in commercial.minimums
            if item.currency_code and len(item.currency_code) == 3 and item.minimum_amount is not None
        ]
        if not has_preference and not minimums:
            return
        preference = self.profiles.create_commercial_preference(
            CommercialPreferenceCreate(
                profile_id=profile_id,
                application_country=country,
                application_language=commercial.application_language,
                resume_format=commercial.resume_format,
            )
        )
        for item in minimums:
            assert item.currency_code is not None and item.minimum_amount is not None
            self.profiles.create_commercial_minimum(
                CommercialMinimumCreate(
                    commercial_preference_id=preference.id,
                    currency_code=item.currency_code.upper(),
                    minimum_amount=item.minimum_amount,
                )
            )


def normalize_country(value: str | None) -> str | None:
    """Aceita Brasil/Brazil como BR. Outros nomes desconhecidos não são convertidos."""
    if value is None:
        return None
    text = value.strip()
    if not text:
        return None
    mapped = _COUNTRY_ALIASES.get(text.casefold())
    if mapped:
        return mapped
    if len(text) == 2 and text.isalpha():
        return text.upper()
    return text


def _valid_email(value: str | None) -> bool:
    if not value:
        return False
    try:
        _EMAIL.validate_python(value)
    except ValidationError:
        return False
    return True


def _valid_country(value: str | None) -> bool:
    normalized = normalize_country(value)
    return normalized is not None and len(normalized) == 2 and normalized.isalpha()


def _needs_ti_subarea(search: SearchSetup) -> bool:
    return search.area_name == TI_AREA and search.search_type in ("FREELANCE", "BOTH")


def _search_label(search: SearchSetup) -> str:
    labels = {"FREELANCE": "freelancer", "JOB": "emprego", "BOTH": "freelancer e emprego"}
    if search.search_type is None:
        return "não informada"
    return labels[search.search_type.value]

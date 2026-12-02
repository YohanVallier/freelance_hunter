"""Aplica correção de rota só na memória de busca."""

from dataclasses import dataclass

from sqlalchemy import select

from freelance_hunter.assistant.schemas import RouteCorrectionProposal
from freelance_hunter.database.enums import FilterPolarity
from freelance_hunter.models.memory import SearchFilter
from freelance_hunter.models.taxonomy import SubArea
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.schemas.memory import (
    LearnedGuidelineCreate,
    SearchConfigUpdate,
    SearchFilterCreate,
)
from freelance_hunter.schemas.memory import MemoryStateRead
from freelance_hunter.schemas.taxonomy import AreaCreate, SubAreaCreate


@dataclass
class ApplyResult:
    """O que foi gravado e o que continua pendente de confirmação."""

    applied_lines: list[str]
    pending_profile_changes: list[str]


def describe_search(state: MemoryStateRead) -> str:
    """Resume a busca atual para o modelo, sem dados inventados."""
    config = state.active_configuration
    if config is None:
        return "Ainda não há configuração de busca."
    subareas = ", ".join(item.name for item in config.subareas) or "nenhuma"
    positive = ", ".join(config.positive_filters) or "nenhuma"
    negative = ", ".join(config.negative_filters) or "nenhuma"
    return (
        f"Tipo {config.search_type.value}. Área {config.primary_area.name}. "
        f"Subáreas: {subareas}. Incluir: {positive}. Evitar: {negative}."
    )


def apply_route_correction(
    taxonomy: TaxonomyRepository,
    memory: MemoryRepository,
    profile_id: int,
    proposal: RouteCorrectionProposal,
) -> ApplyResult:
    """Grava áreas, filtros e diretrizes. Não altera fatos do perfil."""
    config = memory.get_search_config_by_profile(profile_id)
    if config is None:
        raise ValueError("Não há configuração de busca para ajustar.")

    applied: list[str] = []
    area_id = config.primary_area_id
    if proposal.area_name:
        area = taxonomy.get_area_by_name(proposal.area_name)
        if area is None:
            area = taxonomy.create_area(AreaCreate(name=proposal.area_name))
        area_id = area.id
        memory.update_search_config(config.id, SearchConfigUpdate(primary_area_id=area_id))
        applied.append(f"Área principal: {proposal.area_name}.")

    if proposal.subarea_names is not None:
        ids = _ensure_subareas(taxonomy, area_id, proposal.subarea_names)
        memory.set_subareas(config.id, ids)
        applied.append("Subáreas atualizadas: " + (", ".join(proposal.subarea_names) or "nenhuma") + ".")

    existing = list(
        memory.session.scalars(select(SearchFilter).where(SearchFilter.search_config_id == config.id)).all()
    )
    known = {item.keyword.casefold() for item in existing}
    for keyword in proposal.add_positive_keywords:
        cleaned = keyword.strip()
        if not cleaned or cleaned.casefold() in known:
            continue
        memory.add_filter(
            SearchFilterCreate(
                search_config_id=config.id,
                polarity=FilterPolarity.POSITIVE,
                keyword=cleaned,
            )
        )
        known.add(cleaned.casefold())
        applied.append(f"Incluir: {cleaned}.")
    for keyword in proposal.add_negative_keywords:
        cleaned = keyword.strip()
        if not cleaned or cleaned.casefold() in known:
            continue
        memory.add_filter(
            SearchFilterCreate(
                search_config_id=config.id,
                polarity=FilterPolarity.NEGATIVE,
                keyword=cleaned,
            )
        )
        known.add(cleaned.casefold())
        applied.append(f"Evitar: {cleaned}.")

    remove = {keyword.strip().casefold() for keyword in proposal.remove_keywords if keyword.strip()}
    if remove:
        current = list(
            memory.session.scalars(
                select(SearchFilter).where(SearchFilter.search_config_id == config.id)
            ).all()
        )
        for item in current:
            if item.keyword.casefold() in remove:
                memory.remove_filter(item.id)
                applied.append(f"Removida a palavra {item.keyword}.")

    for text in proposal.guidelines:
        cleaned = text.strip()
        if not cleaned:
            continue
        memory.create_guideline(
            LearnedGuidelineCreate(
                profile_id=profile_id,
                guideline_text=cleaned,
                origin="modulo_2",
            )
        )
        applied.append("Diretriz gravada.")

    if not applied:
        applied.append("Nenhum ajuste de busca foi necessário.")
    return ApplyResult(
        applied_lines=applied,
        pending_profile_changes=list(proposal.profile_fact_changes),
    )


def _ensure_subareas(taxonomy: TaxonomyRepository, area_id: int, names: list[str]) -> list[int]:
    ids: list[int] = []
    for name in names:
        cleaned = name.strip()
        if not cleaned:
            continue
        existing = taxonomy.session.scalar(
            select(SubArea).where(SubArea.area_id == area_id, SubArea.name == cleaned)
        )
        if existing is not None:
            ids.append(existing.id)
            continue
        created = taxonomy.create_sub_area(SubAreaCreate(area_id=area_id, name=cleaned))
        ids.append(created.id)
    return ids

"""Enumerações do domínio."""
import enum


class SkillLevel(str, enum.Enum):
    """Níveis de habilidade."""
    
    BASIC_INTRODUCTORY = "BASIC_INTRODUCTORY"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"
    EXPERT = "EXPERT"


class ExperienceType(str, enum.Enum):
    """Tipos de experiência profissional."""
    
    FORMAL_EMPLOYMENT = "FORMAL_EMPLOYMENT"
    FREELANCE = "FREELANCE"


class ResumeFormat(str, enum.Enum):
    """Formatos de currículo."""
    
    ONE_PAGE = "ONE_PAGE"
    TWO_PAGES = "TWO_PAGES"
    AS_NEEDED = "AS_NEEDED"


class SearchType(str, enum.Enum):
    """Tipos de busca de oportunidades."""
    
    FREELANCE = "FREELANCE"
    JOB = "JOB"
    BOTH = "BOTH"


class FilterPolarity(str, enum.Enum):
    """Polaridade de filtros de busca."""
    
    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"

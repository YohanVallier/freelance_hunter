"""Repositório de perfis."""
from typing import Optional
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from freelance_hunter.models.profile import (
    Profile, Experience, Education, Certification,
    Language, Competency, PortfolioProject, PortfolioLink,
    CommercialPreference, CommercialMinimum
)
from freelance_hunter.schemas.profile import (
    ProfileCreate, ProfileUpdate, ProfileRead,
    ExperienceCreate, ExperienceUpdate, ExperienceRead,
    EducationCreate, EducationUpdate, EducationRead,
    CertificationCreate, CertificationUpdate, CertificationRead,
    LanguageCreate, LanguageUpdate, LanguageRead,
    CompetencyCreate, CompetencyUpdate, CompetencyRead,
    PortfolioProjectCreate, PortfolioProjectUpdate, PortfolioProjectRead,
    PortfolioLinkCreate, PortfolioLinkUpdate, PortfolioLinkRead,
    CommercialPreferenceCreate, CommercialPreferenceUpdate, CommercialPreferenceRead,
    CommercialMinimumCreate, CommercialMinimumUpdate, CommercialMinimumRead,
    FullProfileRead
)
from freelance_hunter.core.sensitive_data import validate_contact_payload


class ProfileRepository:
    """Repositório para operações relacionadas a perfis."""
    
    def __init__(self, session: Session):
        """
        Inicializa o repositório.
        
        Args:
            session: Sessão do SQLAlchemy
        """
        self.session = session
    
    # Profile operations
    def create_profile(self, profile_data: ProfileCreate) -> ProfileRead:
        """
        Cria um novo perfil.
        
        Args:
            profile_data: Dados do perfil
            
        Returns:
            Perfil criado
            
        Raises:
            SensitiveDataError: Se o payload contiver dados sensíveis
        """
        # Incluir campos extras no payload para validação
        payload = profile_data.model_dump()
        validate_contact_payload(payload)

        # Rejeitar campos desconhecidos que não sejam sensíveis
        allowed_fields = {
            "full_name",
            "email",
            "phone",
            "city",
            "region",
            "postal_code",
            "country_code",
        }
        unknown = set(payload.keys()) - allowed_fields
        if unknown:
            # Já sabemos que não há campos sensíveis (validação acima), então são desconhecidos
            raise ValueError(f"Campos desconhecidos não permitidos: {', '.join(sorted(unknown))}")

        profile = Profile(**{k: v for k, v in payload.items() if k in allowed_fields})
        self.session.add(profile)
        self.session.commit()
        self.session.refresh(profile)
        return ProfileRead.model_validate(profile)
    
    def get_profile(self, profile_id: int) -> Optional[ProfileRead]:
        """
        Obtém um perfil por ID.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Perfil encontrado ou None
        """
        profile = self.session.get(Profile, profile_id)
        if profile:
            return ProfileRead.model_validate(profile)
        return None
    
    def update_profile(self, profile_id: int, profile_data: ProfileUpdate) -> Optional[ProfileRead]:
        """
        Atualiza um perfil existente.
        
        Args:
            profile_id: ID do perfil
            profile_data: Dados atualizados
            
        Returns:
            Perfil atualizado ou None
            
        Raises:
            SensitiveDataError: Se o payload contiver dados sensíveis
        """
        profile = self.session.get(Profile, profile_id)
        if not profile:
            return None
        
        update_data = profile_data.model_dump(exclude_unset=True)

        # Construir payload para validação que contenha country_code efetivo
        if "country_code" not in update_data:
            update_data_with_country = {**update_data, "country_code": profile.country_code}
        else:
            update_data_with_country = update_data

        validate_contact_payload(update_data_with_country)

        allowed_fields = {
            "full_name",
            "email",
            "phone",
            "city",
            "region",
            "postal_code",
            "country_code",
        }
        unknown = set(update_data.keys()) - allowed_fields
        if unknown:
            raise ValueError(f"Campos desconhecidos não permitidos: {', '.join(sorted(unknown))}")

        # Persistir apenas campos permitidos
        for key, value in update_data.items():
            if key in allowed_fields:
                setattr(profile, key, value)
        
        self.session.commit()
        self.session.refresh(profile)
        return ProfileRead.model_validate(profile)
    
    def get_full_profile(self, profile_id: int) -> Optional[FullProfileRead]:
        """
        Obtém perfil completo com todos os relacionamentos.
        
        Args:
            profile_id: ID do perfil
            
        Returns:
            Perfil completo ou None
        """
        stmt = (
            select(Profile)
            .options(
                selectinload(Profile.experiences),
                selectinload(Profile.educations),
                selectinload(Profile.certifications),
                selectinload(Profile.languages),
                selectinload(Profile.competencies),
                selectinload(Profile.portfolio_projects).selectinload(PortfolioProject.links),
                selectinload(Profile.commercial_preference).selectinload(CommercialPreference.minimums),
            )
            .where(Profile.id == profile_id)
        )
        profile = self.session.scalar(stmt)
        if profile:
            return FullProfileRead.model_validate(profile)
        return None
    
    # Experience operations
    def create_experience(self, experience_data: ExperienceCreate) -> ExperienceRead:
        """
        Cria uma nova experiência.
        
        Args:
            experience_data: Dados da experiência
            
        Returns:
            Experiência criada
        """
        experience = Experience(**experience_data.model_dump())
        self.session.add(experience)
        self.session.commit()
        self.session.refresh(experience)
        return ExperienceRead.model_validate(experience)
    
    def get_experience(self, experience_id: int) -> Optional[ExperienceRead]:
        """
        Obtém uma experiência por ID.
        
        Args:
            experience_id: ID da experiência
            
        Returns:
            Experiência encontrada ou None
        """
        experience = self.session.get(Experience, experience_id)
        if experience:
            return ExperienceRead.model_validate(experience)
        return None
    
    def update_experience(self, experience_id: int, experience_data: ExperienceUpdate) -> Optional[ExperienceRead]:
        """
        Atualiza uma experiência existente.
        
        Args:
            experience_id: ID da experiência
            experience_data: Dados atualizados
            
        Returns:
            Experiência atualizada ou None
        """
        experience = self.session.get(Experience, experience_id)
        if not experience:
            return None
        
        update_data = experience_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(experience, key, value)
        
        self.session.commit()
        self.session.refresh(experience)
        return ExperienceRead.model_validate(experience)
    
    def delete_experience(self, experience_id: int) -> bool:
        """
        Remove uma experiência.
        
        Args:
            experience_id: ID da experiência
            
        Returns:
            True se removida, False se não encontrada
        """
        experience = self.session.get(Experience, experience_id)
        if not experience:
            return False
        
        self.session.delete(experience)
        self.session.commit()
        return True
    
    # Education operations
    def create_education(self, education_data: EducationCreate) -> EducationRead:
        """
        Cria uma nova formação.
        
        Args:
            education_data: Dados da formação
            
        Returns:
            Formação criada
        """
        education = Education(**education_data.model_dump())
        self.session.add(education)
        self.session.commit()
        self.session.refresh(education)
        return EducationRead.model_validate(education)
    
    def get_education(self, education_id: int) -> Optional[EducationRead]:
        """
        Obtém uma formação por ID.
        
        Args:
            education_id: ID da formação
            
        Returns:
            Formação encontrada ou None
        """
        education = self.session.get(Education, education_id)
        if education:
            return EducationRead.model_validate(education)
        return None
    
    def update_education(self, education_id: int, education_data: EducationUpdate) -> Optional[EducationRead]:
        """
        Atualiza uma formação existente.
        
        Args:
            education_id: ID da formação
            education_data: Dados atualizados
            
        Returns:
            Formação atualizada ou None
        """
        education = self.session.get(Education, education_id)
        if not education:
            return None
        
        update_data = education_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(education, key, value)
        
        self.session.commit()
        self.session.refresh(education)
        return EducationRead.model_validate(education)
    
    def delete_education(self, education_id: int) -> bool:
        """
        Remove uma formação.
        
        Args:
            education_id: ID da formação
            
        Returns:
            True se removida, False se não encontrada
        """
        education = self.session.get(Education, education_id)
        if not education:
            return False
        
        self.session.delete(education)
        self.session.commit()
        return True
    
    # Certification operations
    def create_certification(self, certification_data: CertificationCreate) -> CertificationRead:
        """
        Cria uma nova certificação.
        
        Args:
            certification_data: Dados da certificação
            
        Returns:
            Certificação criada
        """
        certification = Certification(**certification_data.model_dump())
        self.session.add(certification)
        self.session.commit()
        self.session.refresh(certification)
        return CertificationRead.model_validate(certification)
    
    def get_certification(self, certification_id: int) -> Optional[CertificationRead]:
        """
        Obtém uma certificação por ID.
        
        Args:
            certification_id: ID da certificação
            
        Returns:
            Certificação encontrada ou None
        """
        certification = self.session.get(Certification, certification_id)
        if certification:
            return CertificationRead.model_validate(certification)
        return None
    
    def update_certification(
        self, certification_id: int, certification_data: CertificationUpdate
    ) -> Optional[CertificationRead]:
        """
        Atualiza uma certificação existente.
        
        Args:
            certification_id: ID da certificação
            certification_data: Dados atualizados
            
        Returns:
            Certificação atualizada ou None
        """
        certification = self.session.get(Certification, certification_id)
        if not certification:
            return None
        
        update_data = certification_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(certification, key, value)
        
        self.session.commit()
        self.session.refresh(certification)
        return CertificationRead.model_validate(certification)
    
    def delete_certification(self, certification_id: int) -> bool:
        """
        Remove uma certificação.
        
        Args:
            certification_id: ID da certificação
            
        Returns:
            True se removida, False se não encontrada
        """
        certification = self.session.get(Certification, certification_id)
        if not certification:
            return False
        
        self.session.delete(certification)
        self.session.commit()
        return True
    
    # Language operations
    def create_language(self, language_data: LanguageCreate) -> LanguageRead:
        """
        Cria um novo idioma.
        
        Args:
            language_data: Dados do idioma
            
        Returns:
            Idioma criado
        """
        language = Language(**language_data.model_dump())
        self.session.add(language)
        self.session.commit()
        self.session.refresh(language)
        return LanguageRead.model_validate(language)
    
    def get_language(self, language_id: int) -> Optional[LanguageRead]:
        """
        Obtém um idioma por ID.
        
        Args:
            language_id: ID do idioma
            
        Returns:
            Idioma encontrado ou None
        """
        language = self.session.get(Language, language_id)
        if language:
            return LanguageRead.model_validate(language)
        return None
    
    def update_language(self, language_id: int, language_data: LanguageUpdate) -> Optional[LanguageRead]:
        """
        Atualiza um idioma existente.
        
        Args:
            language_id: ID do idioma
            language_data: Dados atualizados
            
        Returns:
            Idioma atualizado ou None
        """
        language = self.session.get(Language, language_id)
        if not language:
            return None
        
        update_data = language_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(language, key, value)
        
        self.session.commit()
        self.session.refresh(language)
        return LanguageRead.model_validate(language)
    
    def delete_language(self, language_id: int) -> bool:
        """
        Remove um idioma.
        
        Args:
            language_id: ID do idioma
            
        Returns:
            True se removido, False se não encontrado
        """
        language = self.session.get(Language, language_id)
        if not language:
            return False
        
        self.session.delete(language)
        self.session.commit()
        return True
    
    # Competency operations
    def create_competency(self, competency_data: CompetencyCreate) -> CompetencyRead:
        """
        Cria uma nova competência.
        
        Args:
            competency_data: Dados da competência
            
        Returns:
            Competência criada
        """
        competency = Competency(**competency_data.model_dump())
        self.session.add(competency)
        self.session.commit()
        self.session.refresh(competency)
        return CompetencyRead.model_validate(competency)
    
    def get_competency(self, competency_id: int) -> Optional[CompetencyRead]:
        """
        Obtém uma competência por ID.
        
        Args:
            competency_id: ID da competência
            
        Returns:
            Competência encontrada ou None
        """
        competency = self.session.get(Competency, competency_id)
        if competency:
            return CompetencyRead.model_validate(competency)
        return None
    
    def update_competency(self, competency_id: int, competency_data: CompetencyUpdate) -> Optional[CompetencyRead]:
        """
        Atualiza uma competência existente.
        Se level não estiver presente no payload, mantém o nível atual.
        
        Args:
            competency_id: ID da competência
            competency_data: Dados atualizados
            
        Returns:
            Competência atualizada ou None
        """
        competency = self.session.get(Competency, competency_id)
        if not competency:
            return None
        
        update_data = competency_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(competency, key, value)
        
        self.session.commit()
        self.session.refresh(competency)
        return CompetencyRead.model_validate(competency)
    
    def delete_competency(self, competency_id: int) -> bool:
        """
        Remove uma competência.
        
        Args:
            competency_id: ID da competência
            
        Returns:
            True se removida, False se não encontrada
        """
        competency = self.session.get(Competency, competency_id)
        if not competency:
            return False
        
        self.session.delete(competency)
        self.session.commit()
        return True
    
    # Portfolio Project operations
    def create_portfolio_project(self, project_data: PortfolioProjectCreate) -> PortfolioProjectRead:
        """
        Cria um novo projeto de portfólio.
        
        Args:
            project_data: Dados do projeto
            
        Returns:
            Projeto criado
        """
        project = PortfolioProject(**project_data.model_dump())
        self.session.add(project)
        self.session.commit()
        self.session.refresh(project)
        return PortfolioProjectRead.model_validate(project)
    
    def get_portfolio_project(self, project_id: int) -> Optional[PortfolioProjectRead]:
        """
        Obtém um projeto de portfólio por ID.
        
        Args:
            project_id: ID do projeto
            
        Returns:
            Projeto encontrado ou None
        """
        stmt = (
            select(PortfolioProject)
            .options(selectinload(PortfolioProject.links))
            .where(PortfolioProject.id == project_id)
        )
        project = self.session.scalar(stmt)
        if project:
            return PortfolioProjectRead.model_validate(project)
        return None
    
    def update_portfolio_project(
        self, project_id: int, project_data: PortfolioProjectUpdate
    ) -> Optional[PortfolioProjectRead]:
        """
        Atualiza um projeto de portfólio existente.
        
        Args:
            project_id: ID do projeto
            project_data: Dados atualizados
            
        Returns:
            Projeto atualizado ou None
        """
        project = self.session.get(PortfolioProject, project_id)
        if not project:
            return None
        
        update_data = project_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(project, key, value)
        
        self.session.commit()
        self.session.refresh(project)
        return self.get_portfolio_project(project_id)
    
    def delete_portfolio_project(self, project_id: int) -> bool:
        """
        Remove um projeto de portfólio.
        
        Args:
            project_id: ID do projeto
            
        Returns:
            True se removido, False se não encontrado
        """
        project = self.session.get(PortfolioProject, project_id)
        if not project:
            return False
        
        self.session.delete(project)
        self.session.commit()
        return True
    
    # Portfolio Link operations
    def create_portfolio_link(self, link_data: PortfolioLinkCreate) -> PortfolioLinkRead:
        """
        Cria um novo link de portfólio.
        
        Args:
            link_data: Dados do link
            
        Returns:
            Link criado
        """
        link = PortfolioLink(**link_data.model_dump())
        self.session.add(link)
        self.session.commit()
        self.session.refresh(link)
        return PortfolioLinkRead.model_validate(link)
    
    def get_portfolio_link(self, link_id: int) -> Optional[PortfolioLinkRead]:
        """
        Obtém um link de portfólio por ID.
        
        Args:
            link_id: ID do link
            
        Returns:
            Link encontrado ou None
        """
        link = self.session.get(PortfolioLink, link_id)
        if link:
            return PortfolioLinkRead.model_validate(link)
        return None
    
    def update_portfolio_link(self, link_id: int, link_data: PortfolioLinkUpdate) -> Optional[PortfolioLinkRead]:
        """
        Atualiza um link de portfólio existente.
        
        Args:
            link_id: ID do link
            link_data: Dados atualizados
            
        Returns:
            Link atualizado ou None
        """
        link = self.session.get(PortfolioLink, link_id)
        if not link:
            return None
        
        update_data = link_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(link, key, value)
        
        self.session.commit()
        self.session.refresh(link)
        return PortfolioLinkRead.model_validate(link)
    
    def delete_portfolio_link(self, link_id: int) -> bool:
        """
        Remove um link de portfólio.
        
        Args:
            link_id: ID do link
            
        Returns:
            True se removido, False se não encontrado
        """
        link = self.session.get(PortfolioLink, link_id)
        if not link:
            return False
        
        self.session.delete(link)
        self.session.commit()
        return True
    
    # Commercial Preference operations
    def create_commercial_preference(
        self, preference_data: CommercialPreferenceCreate
    ) -> CommercialPreferenceRead:
        """
        Cria uma nova preferência comercial.
        
        Args:
            preference_data: Dados da preferência
            
        Returns:
            Preferência criada
        """
        preference = CommercialPreference(**preference_data.model_dump())
        self.session.add(preference)
        self.session.commit()
        self.session.refresh(preference)
        return CommercialPreferenceRead.model_validate(preference)
    
    def get_commercial_preference(self, preference_id: int) -> Optional[CommercialPreferenceRead]:
        """
        Obtém uma preferência comercial por ID.
        
        Args:
            preference_id: ID da preferência
            
        Returns:
            Preferência encontrada ou None
        """
        stmt = (
            select(CommercialPreference)
            .options(selectinload(CommercialPreference.minimums))
            .where(CommercialPreference.id == preference_id)
        )
        preference = self.session.scalar(stmt)
        if preference:
            return CommercialPreferenceRead.model_validate(preference)
        return None
    
    def update_commercial_preference(
        self, preference_id: int, preference_data: CommercialPreferenceUpdate
    ) -> Optional[CommercialPreferenceRead]:
        """
        Atualiza uma preferência comercial existente.
        
        Args:
            preference_id: ID da preferência
            preference_data: Dados atualizados
            
        Returns:
            Preferência atualizada ou None
        """
        preference = self.session.get(CommercialPreference, preference_id)
        if not preference:
            return None
        
        update_data = preference_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(preference, key, value)
        
        self.session.commit()
        self.session.refresh(preference)
        return self.get_commercial_preference(preference_id)
    
    def delete_commercial_preference(self, preference_id: int) -> bool:
        """
        Remove uma preferência comercial.
        
        Args:
            preference_id: ID da preferência
            
        Returns:
            True se removida, False se não encontrada
        """
        preference = self.session.get(CommercialPreference, preference_id)
        if not preference:
            return False
        
        self.session.delete(preference)
        self.session.commit()
        return True
    
    # Commercial Minimum operations
    def create_commercial_minimum(self, minimum_data: CommercialMinimumCreate) -> CommercialMinimumRead:
        """
        Cria um novo valor mínimo comercial.
        
        Args:
            minimum_data: Dados do valor mínimo
            
        Returns:
            Valor mínimo criado
        """
        minimum = CommercialMinimum(**minimum_data.model_dump())
        self.session.add(minimum)
        self.session.commit()
        self.session.refresh(minimum)
        return CommercialMinimumRead.model_validate(minimum)
    
    def get_commercial_minimum(self, minimum_id: int) -> Optional[CommercialMinimumRead]:
        """
        Obtém um valor mínimo comercial por ID.
        
        Args:
            minimum_id: ID do valor mínimo
            
        Returns:
            Valor mínimo encontrado ou None
        """
        minimum = self.session.get(CommercialMinimum, minimum_id)
        if minimum:
            return CommercialMinimumRead.model_validate(minimum)
        return None
    
    def update_commercial_minimum(
        self, minimum_id: int, minimum_data: CommercialMinimumUpdate
    ) -> Optional[CommercialMinimumRead]:
        """
        Atualiza um valor mínimo comercial existente.
        
        Args:
            minimum_id: ID do valor mínimo
            minimum_data: Dados atualizados
            
        Returns:
            Valor mínimo atualizado ou None
        """
        minimum = self.session.get(CommercialMinimum, minimum_id)
        if not minimum:
            return None
        
        update_data = minimum_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(minimum, key, value)
        
        self.session.commit()
        self.session.refresh(minimum)
        return CommercialMinimumRead.model_validate(minimum)
    
    def delete_commercial_minimum(self, minimum_id: int) -> bool:
        """
        Remove um valor mínimo comercial.
        
        Args:
            minimum_id: ID do valor mínimo
            
        Returns:
            True se removido, False se não encontrado
        """
        minimum = self.session.get(CommercialMinimum, minimum_id)
        if not minimum:
            return False
        
        self.session.delete(minimum)
        self.session.commit()
        return True

# freelance_hunter

Memória local de perfil profissional que só grava o que foi declarado e recusa campo sensível antes de salvar.

Ferramenta pessoal, sem oferta comercial: existe para guardar informação de perfil sem inventar experiência, data, empresa ou nível. O que não for informado fica vazio.

## O que já funciona hoje

- Banco SQLite com perfil, competências, formação, certificação, idioma e projetos com links.
- Campos de experiência (`FORMAL_EMPLOYMENT` ou `FREELANCE`); cargo, empresa, descrição e datas ficam `NULL` quando não são passados.
- Nível de competência (`BASIC_INTRODUCTORY`, `INTERMEDIATE`, `ADVANCED`, `EXPERT`), preservado quando uma atualização omite o campo.
- Uma configuração de busca por perfil: `FREELANCE`, `JOB` ou `BOTH`, com filtros `POSITIVE` e `NEGATIVE`.
- Taxonomia em árvore, criada por seed sem duplicar ao rodar de novo.
- `learned_guidelines` guarda um texto e uma origem opcional; nada é preenchido automaticamente.
- Os dados sobrevivem ao fechar o programa.
- Testes em `tests/` com pytest.

## Stack

Python, SQLAlchemy, pydantic, pydantic-settings, SQLite e pytest.

## Como rodar

Python 3.11 ou mais novo.

```bash
git clone https://github.com/YohanVallier/freelance_hunter.git
cd freelance_hunter
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
pytest
```

`DATABASE_URL` padrão: `sqlite:///freelance_hunter.db`. `LOG_LEVEL` padrão: `INFO`.

`email-validator` é exigido pelo `EmailStr` e não está na lista `[project].dependencies` do `pyproject.toml`; por isso o comando acima inclui esse pacote. Não há driver de PostgreSQL declarado.

### Uso mínimo

```python
from freelance_hunter.bootstrap import bootstrap
from freelance_hunter.core.config import Settings
from freelance_hunter.database.session import create_session_factory
from freelance_hunter.database.enums import SkillLevel, SearchType
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.schemas.profile import ProfileCreate, CompetencyCreate
from freelance_hunter.schemas.memory import SearchConfigCreate

bootstrap()
session = create_session_factory(Settings().database_url)()
profiles = ProfileRepository(session)

profile = profiles.create_profile(
    ProfileCreate(
        full_name="Pessoa Exemplo",
        email="pessoa@example.com",
        country_code="BR",
        city="Sao Paulo",
    )
)
profiles.create_competency(
    CompetencyCreate(
        profile_id=profile.id,
        name="Python",
        level=SkillLevel.BASIC_INTRODUCTORY,
    )
)
area = TaxonomyRepository(session).get_area_by_name("Tecnologia da Informação")
MemoryRepository(session).create_search_config(
    SearchConfigCreate(
        profile_id=profile.id,
        search_type=SearchType.FREELANCE,
        primary_area_id=area.id,
    )
)
session.close()
```

O exemplo usa dados fictícios de propósito.

### O que o código recusa

`create_profile` e `update_profile` levantam `SensitiveDataError` e não gravam chave proibida.

Em qualquer país: `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo`.

Acréscimos: `nationality` para US, CA e GB; `pis`, `titulo_eleitor` e `reservista` para BR; `konfession` para DE; `social_security_number` para FR.

## Como isso se aplica ao seu caso

Este repositório é ferramenta pessoal e não é usado como serviço. O que dá para aproveitar, se você constrói algo parecido:

| Se o seu caso é | O que aproveitar |
| --- | --- |
| Guardar perfil sem inventar dado | O padrão de campo opcional `NULL` em vez de valor padrão inventado |
| Não armazenar dado pessoal desnecessário | A lista de chaves recusadas e o `SensitiveDataError` |
| Organizar taxonomia de área e subárea | O seed idempotente que não duplica ao rodar de novo |
| Começar pequeno antes de ter tela | Repositórios Python sem CLI nem API HTTP |

## Limites e estado atual

- Módulo 1, versão `0.1.0`, em desenvolvimento; sem cliente real e sem métrica de negócio para citar.
- Ferramenta pessoal de estudo, não um produto.
- Não há tela, CLI nem API HTTP: o uso é chamando os repositórios Python direto.
- Não há coletor de vaga, geração de proposta nem envio automático.
- Módulos previstos e ainda não implementados: assistente de entrevista, triagem de vaga, proposta e currículo, registro de envio.
- A proteção do arquivo é a permissão do SQLite na máquina; não há criptografia neste módulo.
- Não há workflow de CI neste repositório.

## Contato

- E-mail: yohanvallier01@gmail.com
- LinkedIn: https://www.linkedin.com/in/yohan-vallier-895a342b7
- Site: https://yohanvallier.github.io/VALLIERFLUX/

O repositório não tem arquivo de licença aberta: o código não é para reuso sem autorização.

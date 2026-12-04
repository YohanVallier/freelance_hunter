# freelance_hunter

Memória local do meu perfil e da busca de trabalho. Só grava o que eu informar. O que eu não informar fica vazio.

**Status:** Módulo 1, versão `0.1.0`, em desenvolvimento para eu aprender.  
**Quem faz:** Yohan Vallier, desenvolvedor full stack iniciante (front-end e back-end). O código foi escrito com o Cursor.  
**Cliente:** nenhum. Isto é ferramenta pessoal, não um produto.

## Por que existe

Antes de procurar trabalho, eu preciso de um lugar que não invente experiência, data, empresa ou nível. Este módulo é esse lugar: SQLite, perfil, taxonomia e a configuração da busca. Ele sobrevive quando o programa fecha.

Ainda não há tela, não há coletor de vaga, não há proposta e não há envio. Quem for usar chama os repositórios Python direto. Não há CLI nem API HTTP.

## O que o Módulo 1 guarda

- Contato permitido: `full_name`, `email`, `phone`, `city`, `region`, `postal_code`, `country_code`.
- Experiência (`FORMAL_EMPLOYMENT` ou `FREELANCE`), formação, certificação, idioma, competência e projeto com links. Cargo, empresa, descrição e datas ficam `NULL` se eu não passar.
- Nível de competência: `BASIC_INTRODUCTORY`, `INTERMEDIATE`, `ADVANCED`, `EXPERT`. Se uma atualização omitir `level`, o valor antigo permanece.
- Uma configuração de busca por perfil: `FREELANCE`, `JOB` ou `BOTH`, com filtros `POSITIVE` e `NEGATIVE`.
- `onboarding_completed` começa `false`. O `bootstrap()` não marca como concluído e não cria perfil.
- `learned_guidelines` guarda um texto e uma origem opcional. Nenhum laço preenche isso sozinho.

Áreas criadas no seed, sem duplicar se rodar de novo:

| Área | Subáreas |
| --- | --- |
| Tecnologia da Informação | Ciência/Análise de Dados; Automação Python; Automação de Workflows/Integrações; Web Scraping; IA/NLP; Desenvolvimento de Aplicações/APIs |
| Administração | nenhuma |

O meu foco de estudo, hoje, é menor do que essa lista: organizar planilha e automatizar com Python. A taxonomia guarda possibilidades. Ela não é a minha oferta.

## O que o código recusa

`create_profile` e `update_profile` levantam `SensitiveDataError` e não gravam chave proibida.

Em qualquer país: `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo`.

Acréscimos: `nationality` para US, CA e GB; `pis`, `titulo_eleitor` e `reservista` para BR; `konfession` para DE; `social_security_number` para FR.

A proteção do arquivo é a permissão do SQLite na máquina. Não há criptografia neste módulo.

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

Não há driver de PostgreSQL declarado. `email-validator` é exigido pelo `EmailStr` e não está na lista `[project].dependencies` do `pyproject.toml`; por isso o comando de instalação acima inclui esse pacote.

A suíte tem 24 testes em `tests/`. Não há workflow de CI neste repositório. Não há arquivo `LICENSE`: não trate o código como licença aberta.

## Uso mínimo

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

O exemplo usa dados fictícios de propósito. O meu perfil real só deve entrar com fato que eu mesmo declarar.

## O que ainda não existe

- Módulo 2: tela e um assistente para entrevista.
- Módulo 3: coleta e triagem de vagas.
- Módulo 4: proposta e currículo.
- Módulo 5: registro de envio e rotina contínua.

Eu não uso este repositório para disparar candidatura. Quando eu for olhar uma vaga de verdade, a ordem é: ler o pedido, ver se cabe no que eu já consigo fazer, e só então escrever. Este código ainda não faz essa análise.

## Mapa do meu estudo

| Repositório | Função agora |
| --- | --- |
| [AutomatedDataPipeline](https://github.com/YohanVallier/AutomatedDataPipeline) | Frente principal: juntar planilhas de vendas e estoque em um Excel |
| [DataForge](https://github.com/YohanVallier/DataForge) | Frente principal: praticar limpeza, ETL e um modelo simples |
| [BeaconOps](https://github.com/YohanVallier/BeaconOps) | Exploração: verificar se uma API responde |
| [Fábrica n8n de dados](https://github.com/YohanVallier/n8n-multi-agent-software-factory-data-science) | Exploração. O JSON publicado não executa |
| [Fábrica n8n full stack](https://github.com/YohanVallier/n8n-multi-agent-fullstack-factory) | Desenho de fluxo multiagente full stack. O JSON publicado não executa |
| [VALLIERFLUX](https://github.com/YohanVallier/VALLIERFLUX) | Site de estudo |
| [freelance_hunter](https://github.com/YohanVallier/freelance_hunter) | Este repositório |
| [linux-terminal-vim-setup](https://github.com/YohanVallier/linux-terminal-vim-setup) | Ambiente de terminal para estudar no Ubuntu |

## English summary

Module 1 of a personal study tool. It stores a local profile and search settings in SQLite and leaves unknown facts empty. There is no job collector and no proposal writer. Author: Yohan Vallier, a beginner using Cursor. No LICENSE file yet. Sensitive keys such as national id and date of birth are rejected. Details are in Portuguese above.

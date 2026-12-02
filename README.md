<a id="top"></a>
<div align="center">

# 🏹 Freelance Hunter

### Factual profile and search memory · Perfil factual e memória de busca

<p>
  <a href="#english"><kbd>🇺🇸 English Version</kbd></a>
  &nbsp;&nbsp;
  <a href="#portugues"><kbd>🇧🇷 Versão em Português</kbd></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=A855F7&center=true&vCenter=true&width=760&lines=Factual+profile+stays+the+source+of+truth;Missing+facts+stay+unknown;Search+memory+survives+the+next+run;Module+1+foundation+is+in+place" alt="Project Typing Banner" />

<p>
  <kbd>📦 Module 1</kbd>&nbsp;
  <kbd>🐍 Python 3.11+</kbd>&nbsp;
  <kbd>🗄️ SQLite</kbd>&nbsp;
  <kbd>🧪 24 pytest tests</kbd>&nbsp;
  <kbd>📄 No license file</kbd>
</p>

<p>
  <img src="https://skillicons.dev/icons?i=py,sqlite,git,github,linux,bash&theme=dark" alt="Tech Stack" />
</p>

<p>
  <kbd>SQLAlchemy 2</kbd>&nbsp;
  <kbd>Pydantic 2</kbd>&nbsp;
  <kbd>pydantic-settings</kbd>&nbsp;
  <kbd>pytest</kbd>
</p>

</div>

---

<a id="english"></a>

## 🇺🇸 English Documentation

> **Store only what the user stated. Leave the rest unknown.**

Freelance Hunter is a Python 3.11+ package. Module 1 is the local foundation: a SQLite database, a factual professional profile, a multi-area taxonomy, and a persistent search configuration so the first questionnaire does not have to be repeated. There is no graphical interface, no job collector, and no proposal generator in this repository yet.

<p align="center">
  <a href="#en-overview"><kbd>Overview</kbd></a>&nbsp;
  <a href="#en-features"><kbd>Features</kbd></a>&nbsp;
  <a href="#en-stack"><kbd>Stack</kbd></a>&nbsp;
  <a href="#en-architecture"><kbd>Architecture</kbd></a>&nbsp;
  <a href="#en-setup"><kbd>Setup</kbd></a>&nbsp;
  <a href="#en-usage"><kbd>Usage</kbd></a>&nbsp;
  <a href="#en-testing"><kbd>Tests</kbd></a>&nbsp;
  <a href="#en-security"><kbd>Security</kbd></a>&nbsp;
  <a href="#en-roadmap"><kbd>Roadmap</kbd></a>&nbsp;
  <a href="#en-license"><kbd>License</kbd></a>
</p>

<a id="en-overview"></a>

### 🎯 Overview

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Problem addressed</h4>
      <ul>
        <li>A later autonomous hunter needs a durable source of truth before it searches or writes.</li>
        <li>Missing experience, dates, companies, and preferences must stay empty instead of being guessed.</li>
        <li>Search type, area, filters, and onboarding state must still be there after the process restarts.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Who this module is for</h4>
      <ul>
        <li>Developers continuing Freelance Hunter from Module 1.</li>
        <li>A single local user profile, not a multi-tenant product.</li>
        <li>Callers that use the Python repositories directly. There is no CLI and no HTTP API.</li>
      </ul>
    </td>
  </tr>
</table>

> [!NOTE]
> Package version in `pyproject.toml` is `0.1.0`. The implemented scope is Module 1 only.

<a id="en-features"></a>

### ✨ Key Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Factual profile</h4>
      <ul>
        <li>Contact and location: <code>full_name</code>, <code>email</code>, <code>phone</code>, <code>city</code>, <code>region</code>, <code>postal_code</code>, <code>country_code</code>.</li>
        <li>Experiences split by <code>FORMAL_EMPLOYMENT</code> and <code>FREELANCE</code>. Title, company, description, and dates stay <code>NULL</code> when omitted.</li>
        <li>Education, certifications, languages, and portfolio projects with multiple links.</li>
        <li>Commercial preferences: application country, application language, resume format, and one minimum amount per currency.</li>
        <li>Competency levels: <code>BASIC_INTRODUCTORY</code>, <code>INTERMEDIATE</code>, <code>ADVANCED</code>, <code>EXPERT</code>. An update that omits <code>level</code> keeps the stored level.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Taxonomy and memory</h4>
      <ul>
        <li>Idempotent seed: areas <code>Tecnologia da Informação</code> and <code>Administração</code>.</li>
        <li>Six IT subareas, plus any extra area or subarea the caller creates.</li>
        <li>One <code>search_configs</code> row per profile: <code>FREELANCE</code>, <code>JOB</code>, or <code>BOTH</code>.</li>
        <li>Positive and negative keyword filters, and <code>onboarding_completed</code> (default <code>false</code>).</li>
        <li><code>learned_guidelines</code> stores text and an optional <code>origin</code>. No learning loop runs.</li>
      </ul>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="33%" valign="top">
      <h4>Read contracts</h4>
      <ul>
        <li><code>FullProfileRead</code></li>
        <li><code>ActiveConfigurationRead</code></li>
        <li><code>MemoryStateRead</code></li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h4>Bootstrap</h4>
      <ul>
        <li>JSON logs on stdout</li>
        <li><code>create_all</code></li>
        <li>Taxonomy seed only</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h4>Not in this module</h4>
      <ul>
        <li>No GUI</li>
        <li>No LLM client</li>
        <li>No scraping or sending</li>
      </ul>
    </td>
  </tr>
</table>

<a id="en-stack"></a>

### 🧰 Technology Stack

| Piece | What the repository uses |
| --- | --- |
| Language | Python `>=3.11` (`pyproject.toml`) |
| ORM | SQLAlchemy `>=2.0.0`, `Mapped` / `mapped_column` |
| Validation | Pydantic `>=2.0.0`, including `EmailStr` on profile email |
| Settings | `pydantic-settings` `>=2.0.0`, file `.env` |
| Database | SQLite by default. `DATABASE_URL` is a SQLAlchemy URL. `PRAGMA foreign_keys=ON` on every SQLite connect |
| Tests | pytest `>=7.0.0`, `pythonpath = ["src"]`, `testpaths = ["tests"]` |
| Logging | `JSONFormatter` in `src/freelance_hunter/core/logging.py` writes to stdout |

> [!WARNING]
> `pyproject.toml` sets `build-backend` to `setuptools.build_backend`. A PostgreSQL driver is not declared. Changing `DATABASE_URL` to Postgres requires a driver that is not part of this module. `email-validator` is imported indirectly by `EmailStr` and is not listed in `[project].dependencies`.

<a id="en-architecture"></a>

### 🏗️ Architecture & Flows

```mermaid
flowchart LR
  subgraph callers [Callers]
    Boot[bootstrap]
    Repos[Repositories]
  end
  subgraph package [freelance_hunter]
    Config[Settings]
    Log[JSONFormatter]
    Policy[sensitive_data]
    Schemas[Pydantic schemas]
    ORM[SQLAlchemy models]
  end
  subgraph storage [SQLite]
    DB[(freelance_hunter.db)]
  end
  Boot --> Config
  Boot --> Log
  Boot --> ORM
  Repos --> Schemas
  Repos --> Policy
  Repos --> ORM
  ORM --> DB
```

```mermaid
flowchart TD
  Start[bootstrap] --> Logs[setup_logging]
  Logs --> Engine[get_engine]
  Engine --> Tables[Base.metadata.create_all]
  Tables --> Seed[TaxonomyRepository.seed_initial_taxonomy]
  Seed --> Done[No profile and onboarding_completed stays false]
```

```mermaid
stateDiagram-v2
  [*] --> NoConfig: profile exists, no search_configs row
  NoConfig --> Configured: create_search_config
  Configured --> Onboarded: update onboarding_completed to true
  NoConfig --> NoConfig: bootstrap again
```

<details>
<summary><strong>Directory tree</strong></summary>

```text
freelance_hunter/
├── .env.example
├── .gitignore
├── pyproject.toml
├── src/freelance_hunter/
│   ├── __init__.py
│   ├── bootstrap.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── sensitive_data.py
│   ├── database/
│   │   ├── base.py
│   │   ├── enums.py
│   │   └── session.py
│   ├── domain/
│   │   └── errors.py
│   ├── models/
│   │   ├── memory.py
│   │   ├── profile.py
│   │   └── taxonomy.py
│   ├── repositories/
│   │   ├── memory.py
│   │   ├── profile.py
│   │   └── taxonomy.py
│   └── schemas/
│       ├── memory.py
│       ├── profile.py
│       └── taxonomy.py
└── tests/
    ├── conftest.py
    ├── test_bootstrap.py
    ├── test_memory.py
    ├── test_profile.py
    ├── test_sensitive_data.py
    └── test_taxonomy.py
```

</details>

<details>
<summary><strong>Tables</strong></summary>

| Table | Role |
| --- | --- |
| `profiles` | Local profile. `email` is unique. `country_code` is required. |
| `experiences` | `experience_type` required. Other columns nullable. |
| `educations` | `institution` required. |
| `certifications` | `name` required. |
| `languages` | `name` and `level` required. |
| `competencies` | Unique `(profile_id, name)`. |
| `portfolio_projects` | `name` required. `description` nullable. |
| `portfolio_links` | `url` required. Optional `label`. |
| `commercial_preferences` | One row per profile. `resume_format` nullable, no server default. |
| `commercial_minimums` | Unique `(commercial_preference_id, currency_code)`. |
| `areas` | Unique `name`. |
| `sub_areas` | Unique `(area_id, name)`. |
| `search_configs` | One row per profile. `search_type` has no model default. |
| `search_config_sub_areas` | Association between a config and subareas. |
| `search_filters` | `polarity` is `POSITIVE` or `NEGATIVE`. |
| `learned_guidelines` | `guideline_text` required. `origin` nullable. |

</details>

<a id="en-setup"></a>

### 🚀 Prerequisites, Installation & Configuration

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Prerequisites</h4>
      <ul>
        <li>Python 3.11 or newer</li>
        <li>pip</li>
        <li>A writable directory for the SQLite file</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Local setup</h4>
      <ul>
        <li>Create a virtual environment</li>
        <li>Install the declared runtime and test packages</li>
        <li>Copy <code>.env.example</code> to <code>.env</code> when you want a file-based database</li>
      </ul>
    </td>
  </tr>
</table>

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
```

<details>
<summary><strong>Environment variables</strong></summary>

| Variable | Default in code | Example in `.env.example` | Effect |
| --- | --- | --- | --- |
| `DATABASE_URL` | `sqlite:///freelance_hunter.db` | `sqlite:///freelance_hunter.db` | SQLAlchemy URL passed to `create_engine` |
| `LOG_LEVEL` | `INFO` | `INFO` | Root logger level used by `setup_logging` |

`Settings` reads `.env` and ignores unknown keys. `.gitignore` ignores `.env`, `.venv`, `__pycache__`, `*.pyc`, `*.db`, and `.pytest_cache`.

</details>

<a id="en-usage"></a>

### 💻 Usage, Commands & Examples

`bootstrap()` configures logging, creates tables, and seeds taxonomy. It does not create a profile and it does not mark onboarding complete.

```python
from freelance_hunter.bootstrap import bootstrap
from freelance_hunter.core.config import Settings
from freelance_hunter.database.session import create_session_factory
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.schemas.profile import ProfileCreate, CompetencyCreate
from freelance_hunter.schemas.memory import SearchConfigCreate, SearchFilterCreate, LearnedGuidelineCreate
from freelance_hunter.database.enums import SkillLevel, SearchType, FilterPolarity

bootstrap()

session = create_session_factory(Settings().database_url)()
profiles = ProfileRepository(session)
taxonomy = TaxonomyRepository(session)
memory = MemoryRepository(session)

profile = profiles.create_profile(
    ProfileCreate(
        full_name="Example Person",
        email="person@example.com",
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

area = taxonomy.get_area_by_name("Tecnologia da Informação")
config = memory.create_search_config(
    SearchConfigCreate(
        profile_id=profile.id,
        search_type=SearchType.FREELANCE,
        primary_area_id=area.id,
    )
)
memory.add_filter(
    SearchFilterCreate(
        search_config_id=config.id,
        polarity=FilterPolarity.POSITIVE,
        keyword="python",
    )
)
memory.create_guideline(
    LearnedGuidelineCreate(
        profile_id=profile.id,
        guideline_text="Prefer written briefs.",
    )
)

print(profiles.get_full_profile(profile.id))
print(memory.get_memory_state(profile.id))
session.close()
```

<details>
<summary><strong>Seeded taxonomy</strong></summary>

| Area | Subareas created by `seed_initial_taxonomy` |
| --- | --- |
| Tecnologia da Informação | Ciência/Análise de Dados; Automação Python; Automação de Workflows/Integrações; Web Scraping; IA/NLP; Desenvolvimento de Aplicações/APIs |
| Administração | none |

Running the seed twice does not duplicate those rows. Other areas are added with `TaxonomyRepository.create_area` and `create_sub_area`.

</details>

<details>
<summary><strong>Repository entry points</strong></summary>

| Repository | Operations present in code |
| --- | --- |
| `ProfileRepository` | Profile create, get, partial update, `get_full_profile`. Child create, get, update, and delete for experience, education, certification, language, competency, portfolio project, portfolio link, commercial preference, and commercial minimum. There is no `delete_profile`. |
| `TaxonomyRepository` | `seed_initial_taxonomy`, area and subarea create, get, update, delete, `get_area_by_name`, `list_areas`. |
| `MemoryRepository` | Search config create, get, update, delete. `set_subareas` replaces the association list. `add_filter`, `remove_filter`, filter get and update. Guideline create, list, get, update, delete. `get_active_configuration` and `get_memory_state`. |

`SearchConfigUpdate.sub_area_ids` is excluded inside `update_search_config`. Subarea membership changes go through `set_subareas`.

</details>

<details>
<summary><strong>Enums</strong></summary>

| Enum | Values |
| --- | --- |
| `SkillLevel` | `BASIC_INTRODUCTORY`, `INTERMEDIATE`, `ADVANCED`, `EXPERT` |
| `ExperienceType` | `FORMAL_EMPLOYMENT`, `FREELANCE` |
| `ResumeFormat` | `ONE_PAGE`, `TWO_PAGES`, `AS_NEEDED` |
| `SearchType` | `FREELANCE`, `JOB`, `BOTH` |
| `FilterPolarity` | `POSITIVE`, `NEGATIVE` |

Enums are stored with `native_enum=False`.

</details>

<a id="en-testing"></a>

### 🧪 Testing & Quality

From the repository root, with the virtual environment active:

```bash
pytest
```

`pyproject.toml` points pytest at `tests/` and adds `src` to `pythonpath`. The suite currently defines 24 test functions. The last local run reported `24 passed`. There is no coverage gate and no CI workflow in the repository.

| File | What it exercises |
| --- | --- |
| `tests/test_profile.py` | Create and read, required fields, null company, partial update, competency level kept when omitted, explicit level change, consolidated profile, commercial minimums, null resume format |
| `tests/test_taxonomy.py` | Idempotent seed, subarea foreign key, unique subarea name per area |
| `tests/test_memory.py` | Positive and negative filters, bootstrap leaves onboarding incomplete, memory state round-trip, empty guideline text |
| `tests/test_sensitive_data.py` | Country-specific rejection and a stored postal code for `BR` |
| `tests/test_bootstrap.py` | In-memory `sqlite://` creates tables and the two seed areas |
| `tests/conftest.py` | In-memory engine with `StaticPool` and `PRAGMA foreign_keys=ON` |

<a id="en-security"></a>

### 🛡️ Security & Limitations

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Sensitive contact keys</h4>
      <ul>
        <li><code>forbidden_fields</code> combines a universal set with extras for <code>US</code>, <code>CA</code>, <code>GB</code>, <code>BR</code>, <code>DE</code>, and <code>FR</code>.</li>
        <li><code>create_profile</code> and <code>update_profile</code> raise <code>SensitiveDataError</code> and do not write the forbidden key.</li>
        <li>On update, the stored <code>country_code</code> is used when the payload omits it.</li>
        <li>Unknown keys that are not sensitive raise <code>ValueError</code>.</li>
        <li>Allowed contact columns are the seven fields listed in the features section.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Current limits</h4>
      <ul>
        <li>SQLite file permissions are the local protection. There is no encryption layer in this module.</li>
        <li>In-memory URLs <code>sqlite://</code> and <code>sqlite:///:memory:</code> share one cached engine per process.</li>
        <li><code>learned_guidelines.origin</code> is stored as text. Nothing generates guidelines.</li>
        <li>No screenshots, no CI, no license file, no HTTP API, no scheduler.</li>
      </ul>
    </td>
  </tr>
</table>

> [!IMPORTANT]
> Universal forbidden keys: `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo`. Country extras include `nationality` for US, CA, and GB; `pis`, `titulo_eleitor`, and `reservista` for BR; `konfession` for DE; `social_security_number` for FR.

> [!TIP]
> Partial updates use `model_dump(exclude_unset=True)`. Omitted fields stay as they were. Omitted competency `level` is not promoted.

<a id="en-roadmap"></a>

### 🗺️ Roadmap

These items are the planned product sequence. They are not implemented in the tree described above.

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Done in this repository</h4>
      <ul>
        <li>Module 1: foundation, factual profile, taxonomy, persistent search memory.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Not built yet</h4>
      <ul>
        <li>Module 2: graphical interface and a simple assistant for interview and course correction.</li>
        <li>Module 3: collection, normalization, deduplication, compatibility, and risk.</li>
        <li>Module 4: proposals, ATS resumes, and autonomous sending.</li>
        <li>Module 5: linked send and error logs, learning from those notes, and 24-hour operation.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="en-license"></a>

### 📄 License

This repository has no `LICENSE` file. Do not assume an open-source grant until one is added.

<p align="center">
  <a href="#top">⬆️ Back to top</a>
  &nbsp;·&nbsp;
  <a href="#portugues">🇧🇷 Ir para a versão em Português</a>
</p>

---

<a id="portugues"></a>

## 🇧🇷 Documentação em Português

> **Grave só o que foi declarado. O que faltar continua desconhecido.**

Freelance Hunter é um pacote Python 3.11+. O Módulo 1 é a fundação local: banco SQLite, perfil profissional factual, taxonomia multiárea e configuração de busca persistente para o questionário inicial não precisar ser repetido. Neste repositório ainda não há interface gráfica, coletor de vagas nem gerador de propostas.

<p align="center">
  <a href="#pt-overview"><kbd>Visão geral</kbd></a>&nbsp;
  <a href="#pt-features"><kbd>Funcionalidades</kbd></a>&nbsp;
  <a href="#pt-stack"><kbd>Stack</kbd></a>&nbsp;
  <a href="#pt-architecture"><kbd>Arquitetura</kbd></a>&nbsp;
  <a href="#pt-setup"><kbd>Instalação</kbd></a>&nbsp;
  <a href="#pt-usage"><kbd>Uso</kbd></a>&nbsp;
  <a href="#pt-testing"><kbd>Testes</kbd></a>&nbsp;
  <a href="#pt-security"><kbd>Segurança</kbd></a>&nbsp;
  <a href="#pt-roadmap"><kbd>Roteiro</kbd></a>&nbsp;
  <a href="#pt-license"><kbd>Licença</kbd></a>
</p>

<a id="pt-overview"></a>

### 🎯 Visão Geral

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Problema tratado</h4>
      <ul>
        <li>Um caçador autônomo posterior precisa de uma fonte de verdade durável antes de buscar ou escrever.</li>
        <li>Experiência, datas, empresas e preferências ausentes devem continuar vazias, sem suposição.</li>
        <li>Tipo de busca, área, filtros e estado de onboarding precisam continuar lá depois que o processo reinicia.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Para quem é este módulo</h4>
      <ul>
        <li>Quem for continuar o Freelance Hunter a partir do Módulo 1.</li>
        <li>Um perfil local, não um produto multiusuário.</li>
        <li>Quem chama os repositórios Python diretamente. Não há CLI nem API HTTP.</li>
      </ul>
    </td>
  </tr>
</table>

> [!NOTE]
> A versão do pacote em `pyproject.toml` é `0.1.0`. O escopo implementado é só o Módulo 1.

<a id="pt-features"></a>

### ✨ Principais Funcionalidades

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Perfil factual</h4>
      <ul>
        <li>Contato e localização: <code>full_name</code>, <code>email</code>, <code>phone</code>, <code>city</code>, <code>region</code>, <code>postal_code</code>, <code>country_code</code>.</li>
        <li>Experiências separadas em <code>FORMAL_EMPLOYMENT</code> e <code>FREELANCE</code>. Cargo, empresa, descrição e datas ficam <code>NULL</code> quando omitidos.</li>
        <li>Formação, certificações, idiomas e projetos de portfólio com vários links.</li>
        <li>Preferências comerciais: país da candidatura, idioma, formato de currículo e um valor mínimo por moeda.</li>
        <li>Níveis de competência: <code>BASIC_INTRODUCTORY</code>, <code>INTERMEDIATE</code>, <code>ADVANCED</code>, <code>EXPERT</code>. Atualização que omite <code>level</code> mantém o nível gravado.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Taxonomia e memória</h4>
      <ul>
        <li>Seed idempotente: áreas <code>Tecnologia da Informação</code> e <code>Administração</code>.</li>
        <li>Seis subáreas de TI, além de qualquer área ou subárea criada pelo chamador.</li>
        <li>Uma linha em <code>search_configs</code> por perfil: <code>FREELANCE</code>, <code>JOB</code> ou <code>BOTH</code>.</li>
        <li>Filtros positivos e negativos por palavra-chave, e <code>onboarding_completed</code> (padrão <code>false</code>).</li>
        <li><code>learned_guidelines</code> guarda texto e um <code>origin</code> opcional. Nenhum laço de aprendizado executa.</li>
      </ul>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="33%" valign="top">
      <h4>Contratos de leitura</h4>
      <ul>
        <li><code>FullProfileRead</code></li>
        <li><code>ActiveConfigurationRead</code></li>
        <li><code>MemoryStateRead</code></li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h4>Bootstrap</h4>
      <ul>
        <li>Logs JSON no stdout</li>
        <li><code>create_all</code></li>
        <li>Somente o seed da taxonomia</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h4>Fora deste módulo</h4>
      <ul>
        <li>Sem interface</li>
        <li>Sem cliente de LLM</li>
        <li>Sem coleta nem envio</li>
      </ul>
    </td>
  </tr>
</table>

<a id="pt-stack"></a>

### 🧰 Stack Tecnológica

| Peça | O que o repositório usa |
| --- | --- |
| Linguagem | Python `>=3.11` (`pyproject.toml`) |
| ORM | SQLAlchemy `>=2.0.0`, `Mapped` / `mapped_column` |
| Validação | Pydantic `>=2.0.0`, inclusive `EmailStr` no e-mail do perfil |
| Configuração | `pydantic-settings` `>=2.0.0`, arquivo `.env` |
| Banco | SQLite por padrão. `DATABASE_URL` é uma URL do SQLAlchemy. `PRAGMA foreign_keys=ON` em toda conexão SQLite |
| Testes | pytest `>=7.0.0`, `pythonpath = ["src"]`, `testpaths = ["tests"]` |
| Logging | `JSONFormatter` em `src/freelance_hunter/core/logging.py` escreve no stdout |

> [!WARNING]
> `pyproject.toml` define `build-backend` como `setuptools.build_backend`. Não há driver de PostgreSQL declarado. Trocar `DATABASE_URL` para Postgres exige um driver que não faz parte deste módulo. `email-validator` entra de forma indireta por `EmailStr` e não está em `[project].dependencies`.

<a id="pt-architecture"></a>

### 🏗️ Arquitetura e Fluxos

```mermaid
flowchart LR
  subgraph chamadores [Chamadores]
    Boot[bootstrap]
    Repos[Repositorios]
  end
  subgraph pacote [freelance_hunter]
    Config[Settings]
    Log[JSONFormatter]
    Policy[sensitive_data]
    Schemas[Schemas Pydantic]
    ORM[Modelos SQLAlchemy]
  end
  subgraph armazenamento [SQLite]
    DB[(freelance_hunter.db)]
  end
  Boot --> Config
  Boot --> Log
  Boot --> ORM
  Repos --> Schemas
  Repos --> Policy
  Repos --> ORM
  ORM --> DB
```

```mermaid
flowchart TD
  Start[bootstrap] --> Logs[setup_logging]
  Logs --> Engine[get_engine]
  Engine --> Tables[Base.metadata.create_all]
  Tables --> Seed[TaxonomyRepository.seed_initial_taxonomy]
  Seed --> Done[Sem perfil e onboarding_completed continua false]
```

```mermaid
stateDiagram-v2
  [*] --> SemConfig: perfil existe, sem linha em search_configs
  SemConfig --> Configurado: create_search_config
  Configurado --> Onboarding: update de onboarding_completed para true
  SemConfig --> SemConfig: bootstrap de novo
```

<details>
<summary><strong>Árvore de diretórios</strong></summary>

```text
freelance_hunter/
├── .env.example
├── .gitignore
├── pyproject.toml
├── src/freelance_hunter/
│   ├── __init__.py
│   ├── bootstrap.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── sensitive_data.py
│   ├── database/
│   │   ├── base.py
│   │   ├── enums.py
│   │   └── session.py
│   ├── domain/
│   │   └── errors.py
│   ├── models/
│   │   ├── memory.py
│   │   ├── profile.py
│   │   └── taxonomy.py
│   ├── repositories/
│   │   ├── memory.py
│   │   ├── profile.py
│   │   └── taxonomy.py
│   └── schemas/
│       ├── memory.py
│       ├── profile.py
│       └── taxonomy.py
└── tests/
    ├── conftest.py
    ├── test_bootstrap.py
    ├── test_memory.py
    ├── test_profile.py
    ├── test_sensitive_data.py
    └── test_taxonomy.py
```

</details>

<details>
<summary><strong>Tabelas</strong></summary>

| Tabela | Papel |
| --- | --- |
| `profiles` | Perfil local. `email` é único. `country_code` é obrigatório. |
| `experiences` | `experience_type` obrigatório. As outras colunas aceitam nulo. |
| `educations` | `institution` obrigatório. |
| `certifications` | `name` obrigatório. |
| `languages` | `name` e `level` obrigatórios. |
| `competencies` | Único `(profile_id, name)`. |
| `portfolio_projects` | `name` obrigatório. `description` aceita nulo. |
| `portfolio_links` | `url` obrigatório. `label` opcional. |
| `commercial_preferences` | Uma linha por perfil. `resume_format` aceita nulo, sem default no banco. |
| `commercial_minimums` | Único `(commercial_preference_id, currency_code)`. |
| `areas` | `name` único. |
| `sub_areas` | Único `(area_id, name)`. |
| `search_configs` | Uma linha por perfil. `search_type` não tem default no modelo. |
| `search_config_sub_areas` | Associação entre configuração e subáreas. |
| `search_filters` | `polarity` é `POSITIVE` ou `NEGATIVE`. |
| `learned_guidelines` | `guideline_text` obrigatório. `origin` aceita nulo. |

</details>

<a id="pt-setup"></a>

### 🚀 Pré-requisitos, Instalação e Configuração

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Pré-requisitos</h4>
      <ul>
        <li>Python 3.11 ou mais novo</li>
        <li>pip</li>
        <li>Um diretório com permissão de escrita para o arquivo SQLite</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Preparação local</h4>
      <ul>
        <li>Criar um ambiente virtual</li>
        <li>Instalar os pacotes de execução e de teste declarados</li>
        <li>Copiar <code>.env.example</code> para <code>.env</code> quando quiser um banco em arquivo</li>
      </ul>
    </td>
  </tr>
</table>

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
```

<details>
<summary><strong>Variáveis de ambiente</strong></summary>

| Variável | Default no código | Exemplo em `.env.example` | Efeito |
| --- | --- | --- | --- |
| `DATABASE_URL` | `sqlite:///freelance_hunter.db` | `sqlite:///freelance_hunter.db` | URL do SQLAlchemy passada a `create_engine` |
| `LOG_LEVEL` | `INFO` | `INFO` | Nível do logger raiz usado por `setup_logging` |

`Settings` lê `.env` e ignora chaves desconhecidas. O `.gitignore` ignora `.env`, `.venv`, `__pycache__`, `*.pyc`, `*.db` e `.pytest_cache`.

</details>

<a id="pt-usage"></a>

### 💻 Uso, Comandos e Exemplos

`bootstrap()` configura o log, cria as tabelas e semeia a taxonomia. Ele não cria perfil e não marca o onboarding como concluído.

```python
from freelance_hunter.bootstrap import bootstrap
from freelance_hunter.core.config import Settings
from freelance_hunter.database.session import create_session_factory
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.repositories.memory import MemoryRepository
from freelance_hunter.schemas.profile import ProfileCreate, CompetencyCreate
from freelance_hunter.schemas.memory import SearchConfigCreate, SearchFilterCreate, LearnedGuidelineCreate
from freelance_hunter.database.enums import SkillLevel, SearchType, FilterPolarity

bootstrap()

session = create_session_factory(Settings().database_url)()
profiles = ProfileRepository(session)
taxonomy = TaxonomyRepository(session)
memory = MemoryRepository(session)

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

area = taxonomy.get_area_by_name("Tecnologia da Informação")
config = memory.create_search_config(
    SearchConfigCreate(
        profile_id=profile.id,
        search_type=SearchType.FREELANCE,
        primary_area_id=area.id,
    )
)
memory.add_filter(
    SearchFilterCreate(
        search_config_id=config.id,
        polarity=FilterPolarity.POSITIVE,
        keyword="python",
    )
)
memory.create_guideline(
    LearnedGuidelineCreate(
        profile_id=profile.id,
        guideline_text="Preferir briefings por escrito.",
    )
)

print(profiles.get_full_profile(profile.id))
print(memory.get_memory_state(profile.id))
session.close()
```

<details>
<summary><strong>Taxonomia semeada</strong></summary>

| Área | Subáreas criadas por `seed_initial_taxonomy` |
| --- | --- |
| Tecnologia da Informação | Ciência/Análise de Dados; Automação Python; Automação de Workflows/Integrações; Web Scraping; IA/NLP; Desenvolvimento de Aplicações/APIs |
| Administração | nenhuma |

Rodar o seed duas vezes não duplica essas linhas. Outras áreas entram por `TaxonomyRepository.create_area` e `create_sub_area`.

</details>

<details>
<summary><strong>Pontos de entrada dos repositórios</strong></summary>

| Repositório | Operações presentes no código |
| --- | --- |
| `ProfileRepository` | Criar, obter e atualizar perfil, e `get_full_profile`. Criar, obter, atualizar e apagar experiência, formação, certificação, idioma, competência, projeto, link, preferência comercial e valor mínimo. Não há `delete_profile`. |
| `TaxonomyRepository` | `seed_initial_taxonomy`, criar, obter, atualizar e apagar área e subárea, `get_area_by_name`, `list_areas`. |
| `MemoryRepository` | Criar, obter, atualizar e apagar configuração de busca. `set_subareas` substitui a lista de associação. `add_filter`, `remove_filter`, obter e atualizar filtro. Criar, listar, obter, atualizar e apagar diretriz. `get_active_configuration` e `get_memory_state`. |

`SearchConfigUpdate.sub_area_ids` é excluído dentro de `update_search_config`. A troca de subáreas passa por `set_subareas`.

</details>

<details>
<summary><strong>Enumerações</strong></summary>

| Enumeração | Valores |
| --- | --- |
| `SkillLevel` | `BASIC_INTRODUCTORY`, `INTERMEDIATE`, `ADVANCED`, `EXPERT` |
| `ExperienceType` | `FORMAL_EMPLOYMENT`, `FREELANCE` |
| `ResumeFormat` | `ONE_PAGE`, `TWO_PAGES`, `AS_NEEDED` |
| `SearchType` | `FREELANCE`, `JOB`, `BOTH` |
| `FilterPolarity` | `POSITIVE`, `NEGATIVE` |

As enumerações são gravadas com `native_enum=False`.

</details>

<a id="pt-testing"></a>

### 🧪 Testes e Qualidade

Na raiz do repositório, com o ambiente virtual ativo:

```bash
pytest
```

O `pyproject.toml` aponta o pytest para `tests/` e acrescenta `src` ao `pythonpath`. A suíte define hoje 24 funções de teste. A última execução local registrou `24 passed`. Não há meta de cobertura nem workflow de CI no repositório.

| Arquivo | O que exercita |
| --- | --- |
| `tests/test_profile.py` | Criar e ler, campos obrigatórios, empresa nula, atualização parcial, nível de competência mantido quando omitido, troca explícita de nível, perfil consolidado, valores mínimos, formato de currículo nulo |
| `tests/test_taxonomy.py` | Seed idempotente, chave estrangeira de subárea, nome de subárea único por área |
| `tests/test_memory.py` | Filtros positivo e negativo, bootstrap deixa o onboarding incompleto, ida e volta do estado de memória, texto vazio de diretriz |
| `tests/test_sensitive_data.py` | Recusa conforme o país e CEP gravado para `BR` |
| `tests/test_bootstrap.py` | `sqlite://` em memória cria as tabelas e as duas áreas do seed |
| `tests/conftest.py` | Engine em memória com `StaticPool` e `PRAGMA foreign_keys=ON` |

<a id="pt-security"></a>

### 🛡️ Segurança e Limitações

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Chaves sensíveis de contato</h4>
      <ul>
        <li><code>forbidden_fields</code> junta um conjunto universal com acréscimos para <code>US</code>, <code>CA</code>, <code>GB</code>, <code>BR</code>, <code>DE</code> e <code>FR</code>.</li>
        <li><code>create_profile</code> e <code>update_profile</code> levantam <code>SensitiveDataError</code> e não gravam a chave proibida.</li>
        <li>Na atualização, o <code>country_code</code> já gravado vale quando o payload o omite.</li>
        <li>Chaves desconhecidas que não são sensíveis levantam <code>ValueError</code>.</li>
        <li>As colunas de contato permitidas são os sete campos citados na seção de funcionalidades.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Limites atuais</h4>
      <ul>
        <li>A proteção local é a permissão do arquivo SQLite. Este módulo não tem camada de criptografia.</li>
        <li>As URLs em memória <code>sqlite://</code> e <code>sqlite:///:memory:</code> compartilham um engine em cache por processo.</li>
        <li><code>learned_guidelines.origin</code> é texto gravado. Nada gera diretrizes.</li>
        <li>Sem capturas de tela, sem CI, sem arquivo de licença, sem API HTTP e sem agendador.</li>
      </ul>
    </td>
  </tr>
</table>

> [!IMPORTANT]
> Chaves proibidas em qualquer país: `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo`. Os acréscimos incluem `nationality` para US, CA e GB; `pis`, `titulo_eleitor` e `reservista` para BR; `konfession` para DE; `social_security_number` para FR.

> [!TIP]
> Atualizações parciais usam `model_dump(exclude_unset=True)`. Campos omitidos permanecem como estavam. O `level` omitido de uma competência não é promovido.

<a id="pt-roadmap"></a>

### 🗺️ Roadmap

Estes itens são a sequência planejada do produto. Eles não estão implementados na árvore descrita acima.

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Feito neste repositório</h4>
      <ul>
        <li>Módulo 1: fundação, perfil factual, taxonomia e memória persistente de busca.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Ainda não construído</h4>
      <ul>
        <li>Módulo 2: interface gráfica e assistente simples para entrevista e correção de rota.</li>
        <li>Módulo 3: coleta, normalização, deduplicação, compatibilidade e risco.</li>
        <li>Módulo 4: propostas, currículos ATS e envio autônomo.</li>
        <li>Módulo 5: registro ligado de envios e erros, aprendizado com essas anotações e operação 24h.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="pt-license"></a>

### 📄 Licença

Este repositório não tem arquivo `LICENSE`. Não presuma uma concessão de código aberto enquanto esse arquivo não existir.

<p align="center">
  <a href="#top">⬆️ Voltar ao topo</a>
  &nbsp;·&nbsp;
  <a href="#english">🇺🇸 Switch to English</a>
</p>

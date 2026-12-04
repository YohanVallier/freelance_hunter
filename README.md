<a id="top"></a>
<div align="center">

# 🧭 freelance_hunter
### Local Professional Memory · Memória local de perfil

<p>
  <a href="#english"><kbd>🇺🇸 English Version</kbd></a>
  &nbsp;&nbsp;
  <a href="#portugues"><kbd>🇧🇷 Versão em Português</kbd></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=A855F7&center=true&vCenter=true&width=760&lines=Store+only+declared+profile+data;Reject+sensitive+fields+before+save;Keep+local+state+between+runs;Use+SQLite+and+Python+repos" alt="Project Typing Banner" />

<p>
  <kbd>🐍 Python 3.11+</kbd>&nbsp;
  <kbd>🗄️ SQLite</kbd>&nbsp;
  <kbd>🛡️ Sensitive-data guard</kbd>&nbsp;
  <kbd>📄 No open license</kbd>
</p>

<p>
  <img src="https://skillicons.dev/icons?i=python,sqlalchemy,sqlite,git,github&theme=dark" alt="Tech Stack" />
</p>

</div>

---

<a id="english"></a>
## 🇺🇸 English Documentation

> **A local memory layer that only stores what the user actually declared.**

`freelance_hunter` is a personal tool for keeping professional profile data without inventing experience, dates, or sensitive fields. It persists information in SQLite, preserves omitted values as `NULL`, and rejects protected attributes before they are stored.

<p align="center">
  <a href="#en-overview">Overview</a> ·
  <a href="#en-features">Features</a> ·
  <a href="#en-stack">Stack</a> ·
  <a href="#en-architecture">Architecture</a> ·
  <a href="#en-setup">Setup</a> ·
  <a href="#en-usage">Usage</a> ·
  <a href="#en-testing">Testing</a> ·
  <a href="#en-security">Security</a> ·
  <a href="#en-roadmap">Roadmap</a> ·
  <a href="#en-license">License</a>
</p>

<a id="en-overview"></a>
### 🎯 Overview

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>What it solves</h4>
      <ul>
        <li>Stores profile information only when it is explicitly declared.</li>
        <li>Protects sensitive attributes by refusing them before the database write.</li>
        <li>Keeps taxonomy, competencies, and memory records available between runs.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Who it's for</h4>
      <ul>
        <li>People who want a local profile memory instead of a public service.</li>
        <li>Developers studying safe profile persistence with strict field validation.</li>
        <li>Projects that need a minimal repository layer around SQLite.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="en-features"></a>
### ✨ Key Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Profile storage</h4>
      <ul>
        <li>SQLite-backed profile, competencies, education, certifications, languages, and linked projects.</li>
        <li>Formal and freelance experience types, with optional fields kept as `NULL` when omitted.</li>
        <li>Search configuration supports `FREELANCE`, `JOB`, or `BOTH`.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Guard rails</h4>
      <ul>
        <li>`SensitiveDataError` blocks sensitive values before persistence.</li>
        <li>Taxonomy seeding is idempotent and does not duplicate on repeat runs.</li>
        <li>`learned_guidelines` stores a text and an optional source only.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="en-stack"></a>
### 🧰 Technology Stack

| Area | What is used |
| --- | --- |
| Runtime | Python 3.11+ |
| Data layer | SQLAlchemy, SQLite |
| Validation | pydantic, pydantic-settings |
| Quality | pytest |

<a id="en-architecture"></a>
### 🏗️ Architecture & Flows

```mermaid
flowchart LR
  A[bootstrap] --> B[Settings and session factory]
  B --> C[Repositories]
  C --> D[Profile data]
  C --> E[Taxonomy tree]
  C --> F[Memory records]
  G[Sensitive-data validator] --> C
  D --> H[(SQLite database)]
  E --> H
  F --> H
```

<a id="en-setup"></a>
### 🚀 Prerequisites, Installation & Configuration

> [!NOTE]
> `email-validator` is required by `EmailStr` in the schemas, but it is not listed as a project dependency in `pyproject.toml`. The install command below includes it explicitly.

<details>
<summary><strong>Local setup</strong></summary>

```bash
git clone https://github.com/YohanVallier/freelance_hunter.git
cd freelance_hunter
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
pytest
```

</details>

<details>
<summary><strong>Key configuration values</strong></summary>

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Database URL, with `sqlite:///freelance_hunter.db` as the default. |
| `LOG_LEVEL` | Logging level, with `INFO` as the default. |

</details>

<a id="en-usage"></a>
### 💻 Usage, Commands & Examples

<details>
<summary><strong>Minimal Python example</strong></summary>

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

</details>

The example uses fictional data on purpose and calls the repositories directly.

<a id="en-testing"></a>
### 🧪 Testing & Quality

```bash
pytest
```

The repository ships with pytest coverage in `tests/` and persists state through SQLite during those checks.

<a id="en-security"></a>
### 🛡️ Security & Limitations

> [!WARNING]
> The repository is intentionally strict about personal data. `create_profile` and `update_profile` raise `SensitiveDataError` when a forbidden key is provided.

<details>
<summary><strong>Rejected fields</strong></summary>

| Scope | Rejected fields |
| --- | --- |
| Everywhere | `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo` |
| Country-specific additions | `nationality` for US, CA, and GB; `pis`, `titulo_eleitor`, and `reservista` for BR; `konfession` for DE; `social_security_number` for FR |

</details>

- There is no web UI, CLI, or HTTP API in this repository.
- There is no PostgreSQL driver declared.
- The module does not encrypt data at rest; protection depends on local SQLite file permissions.
- There is no CI workflow committed in the repository.

<a id="en-roadmap"></a>
### 🗺️ Roadmap

The current README already lists the planned modules that are not implemented yet:

- Interview assistant.
- Job triage.
- Proposal and CV generation.
- Submission tracking.

<a id="en-license"></a>
### 📄 License

No open license is published in this repository. The code should not be reused without authorization.

[⬆️ Back to top](#top) · [🇧🇷 Ir para a versão em Português](#portugues)

---

<a id="portugues"></a>
## 🇧🇷 Documentação em Português

> **Uma camada local de memória que só grava o que foi realmente declarado.**

`freelance_hunter` é uma ferramenta pessoal para guardar dados de perfil profissional sem inventar experiência, datas ou campos sensíveis. Ela persiste as informações em SQLite, mantém valores omitidos como `NULL` e recusa atributos protegidos antes do armazenamento.

<p align="center">
  <a href="#pt-visao-geral">Visão Geral</a> ·
  <a href="#pt-funcionalidades">Funcionalidades</a> ·
  <a href="#pt-stack">Stack</a> ·
  <a href="#pt-arquitetura">Arquitetura</a> ·
  <a href="#pt-configuracao">Pré-requisitos e Configuração</a> ·
  <a href="#pt-uso">Uso</a> ·
  <a href="#pt-testes">Testes</a> ·
  <a href="#pt-seguranca">Segurança</a> ·
  <a href="#pt-roadmap">Roadmap</a> ·
  <a href="#pt-licenca">Licença</a>
</p>

<a id="pt-visao-geral"></a>
### 🎯 Visão Geral

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>O que resolve</h4>
      <ul>
        <li>Guarda informações de perfil apenas quando elas são declaradas explicitamente.</li>
        <li>Protege atributos sensíveis recusando os campos antes da gravação no banco.</li>
        <li>Mantém taxonomia, competências e registros de memória entre execuções.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Para quem é</h4>
      <ul>
        <li>Pessoas que querem uma memória local de perfil, não um serviço público.</li>
        <li>Desenvolvedores estudando persistência segura com validação estrita de campos.</li>
        <li>Projetos que precisam de uma camada mínima de repositórios sobre SQLite.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="pt-funcionalidades"></a>
### ✨ Principais Funcionalidades

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Armazenamento de perfil</h4>
      <ul>
        <li>Perfil, competências, formação, certificações, idiomas e projetos vinculados em SQLite.</li>
        <li>Tipos de experiência formal e freelance, com campos opcionais preservados como `NULL` quando omitidos.</li>
        <li>A configuração de busca suporta `FREELANCE`, `JOB` ou `BOTH`.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Barreiras de proteção</h4>
      <ul>
        <li>`SensitiveDataError` bloqueia valores sensíveis antes da persistência.</li>
        <li>O seed de taxonomia é idempotente e não duplica em novas execuções.</li>
        <li>`learned_guidelines` armazena apenas texto e uma origem opcional.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="pt-stack"></a>
### 🧰 Stack Tecnológica

| Área | O que é usado |
| --- | --- |
| Runtime | Python 3.11+ |
| Camada de dados | SQLAlchemy, SQLite |
| Validação | pydantic, pydantic-settings |
| Qualidade | pytest |

<a id="pt-arquitetura"></a>
### 🏗️ Arquitetura e Fluxos

```mermaid
flowchart LR
  A[bootstrap] --> B[Settings e factory de sessão]
  B --> C[Repositórios]
  C --> D[Dados de perfil]
  C --> E[Árvore de taxonomia]
  C --> F[Registros de memória]
  G[Validador de dados sensíveis] --> C
  D --> H[(Banco SQLite)]
  E --> H
  F --> H
```

<a id="pt-configuracao"></a>
### 🚀 Pré-requisitos, Instalação & Configuração

> [!NOTE]
> `email-validator` é exigido por `EmailStr` nos schemas, mas não está listado como dependência do projeto em `pyproject.toml`. O comando abaixo o inclui explicitamente.

<details>
<summary><strong>Configuração local</strong></summary>

```bash
git clone https://github.com/YohanVallier/freelance_hunter.git
cd freelance_hunter
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
pytest
```

</details>

<details>
<summary><strong>Valores principais de configuração</strong></summary>

| Variável | Finalidade |
| --- | --- |
| `DATABASE_URL` | URL do banco, com `sqlite:///freelance_hunter.db` como padrão. |
| `LOG_LEVEL` | Nível de log, com `INFO` como padrão. |

</details>

<a id="pt-uso"></a>
### 💻 Uso, Comandos & Exemplos

<details>
<summary><strong>Exemplo mínimo em Python</strong></summary>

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

</details>

O exemplo usa dados fictícios de propósito e chama os repositórios diretamente.

<a id="pt-testes"></a>
### 🧪 Testes e Qualidade

```bash
pytest
```

O repositório traz cobertura com pytest em `tests/` e persiste o estado via SQLite durante essas verificações.

<a id="pt-seguranca"></a>
### 🛡️ Segurança & Limitações

> [!WARNING]
> O repositório é intencionalmente rígido com dados pessoais. `create_profile` e `update_profile` levantam `SensitiveDataError` quando uma chave proibida é informada.

<details>
<summary><strong>Campos recusados</strong></summary>

| Escopo | Campos recusados |
| --- | --- |
| Em qualquer lugar | `national_id`, `tax_id`, `ssn`, `cpf`, `rg`, `date_of_birth`, `birth_date`, `age`, `marital_status`, `gender`, `sex`, `ethnicity`, `race`, `religion`, `health`, `disability`, `biometric`, `sexual_orientation`, `political_opinion`, `photo` |
| Acréscimos por país | `nationality` para US, CA e GB; `pis`, `titulo_eleitor` e `reservista` para BR; `konfession` para DE; `social_security_number` para FR |

</details>

- Não existe interface web, CLI ou API HTTP neste repositório.
- Não há driver de PostgreSQL declarado.
- O módulo não criptografa dados em repouso; a proteção depende das permissões do arquivo SQLite local.
- Não há workflow de CI commitado no repositório.

<a id="pt-roadmap"></a>
### 🗺️ Roadmap

O README atual já lista os módulos planejados que ainda não foram implementados:

- Assistente de entrevista.
- Triagem de vaga.
- Geração de proposta e currículo.
- Registro de envio.

<a id="pt-licenca"></a>
### 📄 Licença

Nenhuma licença aberta está publicada neste repositório. O código não deve ser reutilizado sem autorização.

[⬆️ Voltar ao topo](#top) · [🇺🇸 Switch to English](#english)

<a id="top"></a>

<div align="center">

# 🎯 freelance_hunter

### Local profile memory with sensitive-data guard · Memória local de perfil com trava de dado sensível

<p>
  <a href="#english"><kbd>🇺🇸 English Version</kbd></a>
  &nbsp;&nbsp;
  <a href="#portugues"><kbd>🇧🇷 Versão em Português</kbd></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=A855F7&center=true&vCenter=true&width=760&lines=Guarda+s%C3%B3+o+que+voc%C3%AA+informar;Campo+sens%C3%ADvel+%C3%A9+recusado;Perfil+e+busca+persistem+em+SQLite;Sem+tela%2C+sem+coletor%2C+sem+envio" alt="Project Typing Banner" />

<p>
  <kbd>🧪 Módulo 1 · projeto demonstrável em desenvolvimento</kbd>&nbsp;<kbd>🐍 Python 3.11+</kbd>&nbsp;<kbd>🗄️ SQLite</kbd>&nbsp;<kbd>🔒 Sem licença de código aberto</kbd>
</p>

<p>
  <img src="https://skillicons.dev/icons?i=py,sqlite,git&theme=dark" alt="Tech Stack" />
</p>

</div>

---

<a id="english"></a>

## 🇺🇸 English Documentation

> **A local place that never invents a fact about you.**

freelance_hunter stores a professional profile, a skill taxonomy and search preferences in a local SQLite database. It only keeps what the caller explicitly provides: missing dates, companies or levels stay `NULL`. Fields considered sensitive — national ID, date of birth, religion, photo and others — are rejected before reaching the database.

> [!NOTE]
> A **demonstrable project still in development** — Module 1 of a personal tool, with no real client so far and no business metric.

<p align="center">
  <kbd><a href="#en-overview">🎯 Overview</a></kbd>
  <kbd><a href="#en-features">✨ Features</a></kbd>
  <kbd><a href="#en-architecture">🏗️ Architecture</a></kbd>
  <kbd><a href="#en-install">🚀 Install</a></kbd>
  <kbd><a href="#en-usage">💻 Usage</a></kbd>
  <kbd><a href="#en-security">🛡️ Security</a></kbd>
  <kbd><a href="#en-license">📄 License</a></kbd>
</p>

<a id="en-overview"></a>
### 🎯 Overview

<table>
<tr>
<td width="50%" valign="top">
<h4>Problem</h4>
<ul>
<li>Profile tools fill in facts nobody confirmed.</li>
<li>Sensitive personal data leaks into places it should not.</li>
<li>Search preferences get lost between sessions.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Who it is for</h4>
<ul>
<li>Developers building a profile or matching tool that needs honest data.</li>
<li>Anyone who wants a small, auditable profile store without a server.</li>
<li>People who need a reference implementation of a sensitive-field guard.</li>
</ul>
</td>
</tr>
</table>

<a id="en-key-features"></a>
### ✨ Key Features

<table>
<tr>
<td width="50%" valign="top">
<h4>Profile storage</h4>
<ul>
<li>Contact fields: <code>full_name</code>, <code>email</code>, <code>phone</code>, <code>city</code>, <code>region</code>, <code>postal_code</code>, <code>country_code</code>.</li>
<li>Experience (<code>FORMAL_EMPLOYMENT</code> or <code>FREELANCE</code>), education, certification, language, competency and project with links.</li>
<li>Competency levels: <code>BASIC_INTRODUCTORY</code>, <code>INTERMEDIATE</code>, <code>ADVANCED</code>, <code>EXPERT</code>.</li>
<li>Omitted fields stay <code>NULL</code>; omitted level keeps the previous value.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Search & memory</h4>
<ul>
<li>One search configuration per profile: <code>FREELANCE</code>, <code>JOB</code> or <code>BOTH</code>, with <code>POSITIVE</code> and <code>NEGATIVE</code> filters.</li>
<li><code>onboarding_completed</code> starts as <code>false</code>; <code>bootstrap()</code> never creates a profile.</li>
<li><code>learned_guidelines</code> stores a text and an optional origin, never auto-filled.</li>
<li>Seed taxonomy for “Tecnologia da Informação” and “Administração”, idempotent on re-run.</li>
</ul>
</td>
</tr>
</table>

<a id="en-technology-stack"></a>
### 🧰 Technology Stack

| Layer | Technology |
| --- | --- |
| Runtime | Python 3.11+ |
| Database | SQLite via SQLAlchemy 2 |
| Validation | pydantic 2, pydantic-settings |
| Email validation | email-validator |
| Tests | pytest (24 tests) |

<a id="en-architecture-flows"></a>
### 🏗️ Architecture & Flows

```mermaid
flowchart LR
    U[Caller code] --> S[Pydantic schemas]
    S --> G{Sensitive field?}
    G -->|yes| E[SensitiveDataError]
    G -->|no| R[Repositories]
    R --> M[SQLAlchemy models]
    M --> DB[(SQLite database)]
    T[Taxonomy seed] --> R
```

```mermaid
flowchart TD
    B[bootstrap] --> DB[(SQLite)]
    DB --> SG[Seed taxonomy]
    SG --> P[ProfileRepository]
    P --> C[create_profile]
    C --> V[Validate sensitive keys]
    V --> OK[Persist profile]
    V --> ERR[Raise SensitiveDataError]
```

<a id="en-prerequisites-installation-configuration"></a>
### 🚀 Prerequisites, Installation & Configuration

<details>
<summary><strong>Installation</strong></summary>

```bash
git clone https://github.com/YohanVallier/freelance_hunter.git
cd freelance_hunter
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
```
</details>

<details>
<summary><strong>Configuration</strong></summary>

| Variable | Default |
| --- | --- |
| `DATABASE_URL` | `sqlite:///freelance_hunter.db` |
| `LOG_LEVEL` | `INFO` |

`email-validator` is required by `EmailStr` and is installed explicitly above.
</details>

<a id="en-usage-commands-examples"></a>
### 💻 Usage, Commands & Examples

<details>
<summary><strong>Minimal example (fictional data)</strong></summary>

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

<details>
<summary><strong>Tests</strong></summary>

```bash
pytest
```

24 tests across `tests/`. There is no CI workflow in this repository.
</details>

<a id="en-security-limitations"></a>
### 🛡️ Security & Limitations

<table>
<tr>
<td width="50%" valign="top">
<h4>Security</h4>
<ul>
<li>Rejected keys include <code>national_id</code>, <code>tax_id</code>, <code>ssn</code>, <code>cpf</code>, <code>rg</code>, <code>date_of_birth</code>, <code>marital_status</code>, <code>gender</code>, <code>ethnicity</code>, <code>religion</code>, <code>health</code>, <code>disability</code>, <code>biometric</code>, <code>sexual_orientation</code>, <code>political_opinion</code> and <code>photo</code>.</li>
<li>Country-specific additions such as <code>nationality</code>, <code>pis</code>, <code>titulo_eleitor</code>, <code>reservista</code>, <code>konfession</code> and <code>social_security_number</code>.</li>
<li>Everything stays on the local machine.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Limitations</h4>
<ul>
<li>No UI, CLI or HTTP API — callers use the Python repositories.</li>
<li>No encryption: protection is the SQLite file permission.</li>
<li>No job collector, proposal writer or submission module yet.</li>
<li>No PostgreSQL driver declared.</li>
</ul>
</td>
</tr>
</table>

> [!WARNING]
> Demonstrable project in development, no real client so far, no business metric.

> [!IMPORTANT]
> There is no `LICENSE` file in this repository. The code is not distributed under an open-source license.

<a id="en-roadmap"></a>
### 🗺️ Roadmap

<table>
<tr>
<td width="33%" valign="top"><h4>Next</h4><ul><li>Module 2: UI and interview assistant</li></ul></td>
<td width="33%" valign="top"><h4>Later</h4><ul><li>Module 3: job collection and triage</li><li>Module 4: proposal and résumé</li></ul></td>
<td width="33%" valign="top"><h4>Open</h4><ul><li>Module 5: submission log</li><li>Encryption option</li></ul></td>
</tr>
</table>

<a id="en-license"></a>
### 📄 License

No `LICENSE` file — all rights reserved by default.

<p align="center">
  <a href="mailto:yohanvallier01@gmail.com">✉️ yohanvallier01@gmail.com</a> ·
  <a href="https://www.linkedin.com/in/yohan-vallier-895a342b7">💼 LinkedIn</a> ·
  <a href="https://yohanvallier.github.io/VALLIERFLUX/">🌐 Site</a>
</p>

<p align="center">[⬆️ Back to top](#top) · [🇧🇷 Ir para a versão em Português](#portugues)</p>

---

<a id="portugues"></a>

## 🇧🇷 Documentação em Português

> **Um lugar local que nunca inventa um fato sobre você.**

O freelance_hunter guarda um perfil profissional, uma taxonomia de competências e as preferências de busca em um banco SQLite local. Ele mantém só o que quem chama informa: data, empresa ou nível ausente continua `NULL`. Campo considerado sensível — documento, data de nascimento, religião, foto e outros — é recusado antes de chegar ao banco.

> [!NOTE]
> **Projeto demonstrável em desenvolvimento** — Módulo 1 de uma ferramenta pessoal, sem cliente real até o momento e sem métrica de negócio.

<p align="center">
  <kbd><a href="#pt-overview">🎯 Visão Geral</a></kbd>
  <kbd><a href="#pt-features">✨ Funcionalidades</a></kbd>
  <kbd><a href="#pt-architecture">🏗️ Arquitetura</a></kbd>
  <kbd><a href="#pt-install">🚀 Instalação</a></kbd>
  <kbd><a href="#pt-usage">💻 Uso</a></kbd>
  <kbd><a href="#pt-security">🛡️ Segurança</a></kbd>
  <kbd><a href="#pt-license">📄 Licença</a></kbd>
</p>

<a id="pt-visão-geral"></a>
### 🎯 Visão Geral

<table>
<tr>
<td width="50%" valign="top">
<h4>Problema</h4>
<ul>
<li>Ferramenta de perfil preenche fato que ninguém confirmou.</li>
<li>Dado pessoal sensível vaza para onde não deveria.</li>
<li>Preferência de busca se perde entre uma sessão e outra.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Para quem é</h4>
<ul>
<li>Quem desenvolve uma ferramenta de perfil ou de matching que precisa de dado honesto.</li>
<li>Quem quer um repositório de perfil pequeno e auditável, sem servidor.</li>
<li>Quem precisa de uma implementação de referência para travar campo sensível.</li>
</ul>
</td>
</tr>
</table>

<a id="pt-principais-funcionalidades"></a>
### ✨ Principais Funcionalidades

<table>
<tr>
<td width="50%" valign="top">
<h4>Armazenamento do perfil</h4>
<ul>
<li>Campos de contato: <code>full_name</code>, <code>email</code>, <code>phone</code>, <code>city</code>, <code>region</code>, <code>postal_code</code>, <code>country_code</code>.</li>
<li>Experiência (<code>FORMAL_EMPLOYMENT</code> ou <code>FREELANCE</code>), formação, certificação, idioma, competência e projeto com links.</li>
<li>Nível de competência: <code>BASIC_INTRODUCTORY</code>, <code>INTERMEDIATE</code>, <code>ADVANCED</code>, <code>EXPERT</code>.</li>
<li>Campo omitido fica <code>NULL</code>; nível omitido mantém o valor anterior.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Busca e memória</h4>
<ul>
<li>Uma configuração de busca por perfil: <code>FREELANCE</code>, <code>JOB</code> ou <code>BOTH</code>, com filtro <code>POSITIVE</code> e <code>NEGATIVE</code>.</li>
<li><code>onboarding_completed</code> começa <code>false</code>; o <code>bootstrap()</code> nunca cria perfil.</li>
<li><code>learned_guidelines</code> guarda um texto e uma origem opcional, nunca preenchido sozinho.</li>
<li>Taxonomia inicial de “Tecnologia da Informação” e “Administração”, sem duplicar ao rodar de novo.</li>
</ul>
</td>
</tr>
</table>

<a id="pt-stack-tecnológica"></a>
### 🧰 Stack Tecnológica

| Camada | Tecnologia |
| --- | --- |
| Runtime | Python 3.11+ |
| Banco | SQLite via SQLAlchemy 2 |
| Validação | pydantic 2, pydantic-settings |
| Validação de e-mail | email-validator |
| Testes | pytest (24 testes) |

<a id="pt-arquitetura-e-fluxos"></a>
### 🏗️ Arquitetura e Fluxos

```mermaid
flowchart LR
    U[Código chamador] --> S[Schemas pydantic]
    S --> G{Campo sensível?}
    G -->|sim| E[SensitiveDataError]
    G -->|não| R[Repositórios]
    R --> M[Modelos SQLAlchemy]
    M --> DB[(Banco SQLite)]
    T[Seed de taxonomia] --> R
```

```mermaid
flowchart TD
    B[bootstrap] --> DB[(SQLite)]
    DB --> SG[Seed da taxonomia]
    SG --> P[ProfileRepository]
    P --> C[create_profile]
    C --> V[Valida chave sensível]
    V --> OK[Persiste perfil]
    V --> ERR[Levanta SensitiveDataError]
```

<a id="pt-pré-requisitos-instalação-e-configuração"></a>
### 🚀 Pré-requisitos, Instalação e Configuração

<details>
<summary><strong>Instalação</strong></summary>

```bash
git clone https://github.com/YohanVallier/freelance_hunter.git
cd freelance_hunter
python3 -m venv .venv
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic>=2.0.0" "pydantic-settings>=2.0.0" "pytest>=7.0.0" "email-validator"
cp .env.example .env
```
</details>

<details>
<summary><strong>Configuração</strong></summary>

| Variável | Padrão |
| --- | --- |
| `DATABASE_URL` | `sqlite:///freelance_hunter.db` |
| `LOG_LEVEL` | `INFO` |

`email-validator` é exigido pelo `EmailStr` e é instalado explicitamente acima.
</details>

<a id="pt-uso-comandos-e-exemplos"></a>
### 💻 Uso, Comandos e Exemplos

<details>
<summary><strong>Exemplo mínimo (dados fictícios)</strong></summary>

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

<details>
<summary><strong>Testes</strong></summary>

```bash
pytest
```

24 testes em `tests/`. Não há workflow de CI neste repositório.
</details>

<a id="pt-segurança-e-limitações"></a>
### 🛡️ Segurança e Limitações

<table>
<tr>
<td width="50%" valign="top">
<h4>Segurança</h4>
<ul>
<li>Chaves recusadas incluem <code>national_id</code>, <code>tax_id</code>, <code>ssn</code>, <code>cpf</code>, <code>rg</code>, <code>date_of_birth</code>, <code>marital_status</code>, <code>gender</code>, <code>ethnicity</code>, <code>religion</code>, <code>health</code>, <code>disability</code>, <code>biometric</code>, <code>sexual_orientation</code>, <code>political_opinion</code> e <code>photo</code>.</li>
<li>Acréscimos por país como <code>nationality</code>, <code>pis</code>, <code>titulo_eleitor</code>, <code>reservista</code>, <code>konfession</code> e <code>social_security_number</code>.</li>
<li>Tudo fica na máquina local.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Limitações</h4>
<ul>
<li>Sem tela, CLI ou API HTTP — quem usa chama os repositórios Python.</li>
<li>Sem criptografia: a proteção é a permissão do arquivo SQLite.</li>
<li>Ainda sem coletor de vaga, gerador de proposta ou módulo de envio.</li>
<li>Sem driver de PostgreSQL declarado.</li>
</ul>
</td>
</tr>
</table>

> [!WARNING]
> Projeto demonstrável em desenvolvimento, sem cliente real até o momento, sem métrica de negócio.

> [!IMPORTANT]
> Este repositório não tem arquivo `LICENSE`. O código não é distribuído sob licença aberta.

<a id="pt-roadmap"></a>
### 🗺️ Roadmap

<table>
<tr>
<td width="33%" valign="top"><h4>A seguir</h4><ul><li>Módulo 2: tela e assistente de entrevista</li></ul></td>
<td width="33%" valign="top"><h4>Depois</h4><ul><li>Módulo 3: coleta e triagem de vaga</li><li>Módulo 4: proposta e currículo</li></ul></td>
<td width="33%" valign="top"><h4>Aberto</h4><ul><li>Módulo 5: registro de envio</li><li>Opção de criptografia</li></ul></td>
</tr>
</table>

<a id="pt-licença"></a>
### 📄 Licença

Sem arquivo `LICENSE` — todos os direitos reservados por padrão.

<p align="center">
  <a href="mailto:yohanvallier01@gmail.com">✉️ yohanvallier01@gmail.com</a> ·
  <a href="https://www.linkedin.com/in/yohan-vallier-895a342b7">💼 LinkedIn</a> ·
  <a href="https://yohanvallier.github.io/VALLIERFLUX/">🌐 Site</a>
</p>

<p align="center">[⬆️ Voltar ao topo](#top) · [🇺🇸 Switch to English](#english)</p>

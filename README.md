# Internal ERP System (OSS)

**OSS (One Solution System)** is an internal ERP desktop application — Tkinter client + FastAPI backend — covering HR, approval workflows, finance reporting, and day-to-day operations.

> **Portfolio preview.** This public repository is a curated preview for recruiters and collaborators. Full source is available on request. It does **not** include production data, credentials, private configs, or employer-confidential exports.
>
> **Sample only; production modules omitted.** The `client/` and `backend/` trees here are thin stubs that show structure, not the full product.

---

## My role

I am the **primary builder and system owner** of this codebase: design, implementation, and ongoing evolution of the desktop client, API layer, workflow rules, reporting pipelines, and menu/navigation registry.

Focus areas I owned end-to-end include:

- Multi-step approval workflows and role-based access grants
- **Grant-only menu visibility** — desktop menus appear only from explicit per-user grants (no role fallback)
- Finance / bookkeeping reporting and operational edit flows
- Collections / asset-recovery operational modules
- PDF and Excel document generation for business memos and reports
- Central menu registry and desktop navigation structure

I ship features across the full stack — UI forms, FastAPI services, SQL migrations, and document generators — and keep the system coherent as modules grow.

---

## Architecture

```mermaid
flowchart LR
    U[Internal User] --> C[Desktop Client - Tkinter]
    C --> A[FastAPI Backend]
    A --> P[(PostgreSQL)]
    A --> M[(MySQL Ledger / Ops Source)]
```

Typical flow:

1. An internal user works in the desktop client (Tkinter).
2. The client calls authenticated FastAPI endpoints.
3. Domain state and workflow history live primarily in **PostgreSQL**.
4. Selected finance / ops reads use a **MySQL** ledger or operational source.

Approvals are request-driven: submit → multi-role review → approve/reject, with history and side effects (notifications, documents, status updates) handled on the backend.

---

## Tech stack

- **Client:** Python, Tkinter (desktop ERP shell, forms, inbox)
- **Backend:** Python, FastAPI (REST API, services, auth context)
- **Data:** PostgreSQL (primary application DB), MySQL (ledger / operational sources)
- **Documents:** PDF and Excel generation for memos, reports, and exports
- **Access control:** Per-user menu grants (grant-only; no role fallback) plus workflow-driven approvals
- **Delivery:** SQL migrations, scheduled jobs, audit-oriented logging patterns

---

## Sample layout (this repo)

```text
client/windows/sample_shell.py           # 1 Tkinter window stub
client/utils/menu_access.py              # grant-only client gate (no role fallback)
backend/app/main.py                      # minimal FastAPI app
backend/app/routers/health.py            # liveness stub
backend/app/routers/menus.py             # grant-only /menus demo
backend/app/services/menu_grants.py      # visibility rules (grant-only)
backend/tests/test_menu_grants.py        # unit tests for the pattern
backend/database/migrations/             # sanitized sample migrations
requirements.txt                         # public packages only
.env.example                             # fake values only
```

### Vertical slice: grant-only menu visibility

Menus are resolved from explicit per-user grant rows only. Passing a role name does **not** unlock menus. Try:

```bash
uvicorn backend.app.main:app --reload
# GET /menus/mine?user_id=EMP001
# GET /menus/mine?user_id=EMP001&role=direksi   # role is ignored
pytest backend/tests/test_menu_grants.py -q
```

Copy `.env.example` → `.env` for local experiments. Do not expect production behavior from these stubs.

---

## Module highlights

Business outcomes (not an API catalog):

1. **HR self-service** — profiles, attendance, leave, overtime, and related employee requests
2. **Approval workflows** — multi-role submit → review → approve/reject with durable history
3. **Administrative correspondence** — internal letters and assignment documents with PDF output
4. **Finance reporting** — scheduled Excel/PDF exports for ratios, targets, and period summaries
5. **Collections & recovery ops** — operational forms, memos, and status tracking for field teams
6. **Incentives & marketing ops** — calculation traces and approval-backed incentive submissions
7. **Receipts & handoffs** — finance notifications and document handoff flows after approvals
8. **Menu & access control** — role-aware desktop menus driven by a central registry

---

## Screenshots

UI previews only. Table rows and notification bodies are redacted — no NIK, accounts, amounts, or customer data.

![Login dialog](docs/screenshots/01-login.png)

*Login dialog for the desktop OSS client.*

![Notification inbox](docs/screenshots/02-notification-inbox.png)

*My Notifications inbox with a redacted notification detail dialog.*

![Leave request form](docs/screenshots/03-request-form.png)

*Leave request form with date picker over the notifications workspace.*

![Menu grants](docs/screenshots/04-menu-grants.png)

*User menu allocation — pick a user, check menus, allocate access.*

---

## What is omitted on purpose

This preview intentionally excludes:

- Secrets, `.env`, private config, certificates, and local credentials
- Production databases, uploads, logs, and virtualenvs
- Full internal onboarding / LLM recap documentation
- Exhaustive API or menu inventories
- Real business Excel/PDF samples with identifiable data
- Employer-specific branding assets that are not needed to demonstrate the work
- Full routers, services, menu lists, and desktop windows from production

Ask if you need a private walkthrough, architecture deep-dive, or selected source modules under NDA.

---

## Contact / collaboration

Interested in the full codebase, a demo, or collaboration?

- **GitHub:** [Alfredo2212](https://github.com/Alfredo2212)
- **Email:** alfredo.dezbree22@gmail.com
- **LinkedIn:** [linkedin.com/in/alfredo2212](https://www.linkedin.com/in/alfredo2212/)

Open to recruiter conversations and technical discussions about desktop ERP architecture, FastAPI backends, and workflow-heavy internal tools.

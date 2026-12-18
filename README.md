# Internal ERP System (OSS)

**OSS (One Solution System)** is a production internal ERP: a **Tkinter desktop client** and **FastAPI** backend for a multi-unit finance organization. I am the **sole builder** — UI, API, workflow rules, reporting, document pipelines, and access control.

Scale: **~110 desktop windows**, **~50 FastAPI routers**, grant-only menus across self-service, unit-kerja operations, finance, credit, and admin.

> **Portfolio preview.** Curated for recruiters. Full source on request. No production data, credentials, or confidential exports. The `client/` and `backend/` trees here are **thin stubs**; production modules are omitted.

## Architecture

```mermaid
flowchart LR
    U[Internal user] --> C[Tkinter desktop]
    C --> A[FastAPI]
    A --> P[(PostgreSQL app + workflow)]
    A --> M[(MySQL ledger)]
    A --> D[PDF / Excel]
```

Authenticated desktop calls FastAPI. **PostgreSQL** holds app state, grants, and workflow history. **MySQL** is the ledger/ops source for selected finance reads. Approvals are request-driven: submit → multi-step review → inbox → history, with documents generated on the backend.

**Stack:** Python, Tkinter, FastAPI, PostgreSQL, MySQL, PDF/Excel, SQL migrations, client↔server version lock, 32-bit Win7 packaging.

## What the product covers

| Area | What it does |
| --- | --- |
| HR / HRD | Profile, attendance, leave, permits, overtime, duty travel, training, coaching, field attendance |
| Workflow | Multi-step request → notification inbox → history; in-flight edit; unit-kerja queues |
| Access | Central menu registry; **grant-only** (no role fallback); Security Admin–only users |
| Bookkeeping | Period reports, ratios, targets, P&L / balance-style exports; Postgres app + MySQL ledger |
| Recovery | Asset repair, write-off, STNK/tax, recap PDFs; edits do not overwrite the approval row |
| Credit / collections | Credit admin, analyst tools, collectors, incentive calc + approval |
| Ops | Internal DO/souvenir, budgeting, letters (assignment / SKPK), board rules, minutes |
| Platform | Version lock, 32-bit packaging, SQL admin, web/KYC APIs |

## Case studies

**1 — Grant-only shell.** Menus resolve from per-user grant rows only. A role name does not unlock items. Users with only Security Admin grants see that cascade plus Exit. Sample in this repo: `GET /menus/mine` ignores `role`. Run `uvicorn backend.app.main:app --reload` then `pytest backend/tests/test_menu_grants.py -q`.

**2 — Request → inbox → unit queue.** Operational work is one workflow: steps, notifications, approve/reject history. Approvers use **My Notifications**; unit-kerja menus are filtered queues of the same records. In-flight requests can be corrected without a shadow process. Same pattern for HR, DO, budgeting, incentives, and recovery.

**3 — Dual-database finance, non-destructive edits.** Workflow and edits live in Postgres. Ledger figures stay in MySQL. Report/PDF readers use an explicit fallback (bookkeeping edit vs original approval) **without updating the approval row**. Migrations stay a read contract (verify `SELECT`), not silent rewrites.

## Screenshots

Redacted UI only — no NIK, accounts, amounts, or customer data. A fourth **ops** shot (bookkeeping, recovery, or credit) will be added when available.

![Desktop shell](docs/screenshots/Dashboard.png)

*Main shell: grant-driven menubar, menu search, dashboard calendar.*

![Menu grants](docs/screenshots/04-menu-grants.png)

*Security Admin — per-user menu allocation (grant-only; no role fallback).*

![Notification inbox](docs/screenshots/02-notification-inbox.png)

*My Notifications inbox with a redacted approval-detail dialog.*

## Omitted on purpose

Secrets and `.env`; production DB/uploads/logs; full API and menu-code catalogs; identifiable Excel/PDF; production windows/routers/services. Walkthrough or selected modules under NDA on request.

Copy `.env.example` → `.env` for the stub only — it is not the product.

## Contact

- **GitHub:** [Alfredo2212](https://github.com/Alfredo2212)
- **Email:** alfredo.dezbree22@gmail.com
- **LinkedIn:** [linkedin.com/in/alfredo2212](https://www.linkedin.com/in/alfredo2212/)

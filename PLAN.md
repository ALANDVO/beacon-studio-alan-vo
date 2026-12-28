# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

skill-audit-engine

## Roadmap

### project-skeleton — Project Skeleton with FastAPI + React + Vite

Status: done

Acceptance:
- Backend FastAPI app runs and serves health endpoint
- Frontend React + TypeScript + Vite builds successfully
- Docker Compose brings up backend, frontend, Keycloak, PostgreSQL
- CI workflow runs backend tests and frontend build/test

Implementation: `backend/app/main.py`, `backend/requirements.txt`, `backend/Dockerfile`, `frontend/package.json`, `frontend/Dockerfile`, `compose.yaml`, `.github/workflows/ci.yml`, `.gitignore`, `.env.example`, `portfolio.json`, `pyproject.toml`, `README.md`, `LICENSE`, `CHANGELOG.md`

Tests: `backend/tests/test_health.py`, `frontend/src/__tests__/App.test.tsx`

### auth-oidc — OIDC Authentication with Keycloak (SPA PKCE)

Status: done

Acceptance:
- Login redirects to Keycloak with PKCE
- Callback exchanges code for tokens
- Access token used for authorized API calls
- Logout clears session

Implementation: `backend/app/services/auth.py`, `backend/app/api/v1/auth.py`, `backend/app/api/deps.py`, `backend/app/api/v1/router.py`, `backend/app/core/security.py`

Tests: `backend/tests/test_auth.py`

### marketplace-core — Plugin Marketplace Core Domain Engine

Status: done

Acceptance:
- CRUD for plugins (harness, category, install command)
- Search/filter by harness, category, tags
- Plugin detail view with install instructions
- Export/import plugin collections

Implementation: `backend/app/models/plugin.py`, `backend/app/api/v1/plugins.py`, `backend/tests/test_marketplace.py`

Tests: `backend/tests/test_marketplace.py::test_plugin_crud`, `backend/tests/test_marketplace.py::test_plugin_search`, `backend/tests/test_marketplace.py::test_plugin_filter_by_harness`, `backend/tests/test_marketplace.py::test_plugin_filter_by_category`, `backend/tests/test_marketplace.py::test_plugin_export`, `backend/tests/test_marketplace.py::test_plugin_import`

### skill-audit-engine — Skill Audit Engine (Static Analysis)

Status: done

Acceptance:
- Parses SKILL.md frontmatter and body
- Detects overlapping/vague descriptions
- Reports context cost estimates
- Flags missing files referenced in skill

Implementation: `backend/app/services/audit.py - parse_skill_frontmatter, estimate_context_cost, check_missing_files, _detect_overlapping_descriptions, audit_skill`

Tests: `backend/tests/test_skill_audit.py`

### company-context-pack — Company Context Pack Generator

Status: in_progress

Acceptance:
- Interactive interview flow via /api/v1/context-pack/generate endpoint
- Generates context/ folder with agent-readable markdown files
- Marks unknowns and unsourced results explicitly with ⚠️ prefix and is_unknown flag

Implementation: `backend/app/services/context.py - ContextSection, ContextPack, generate_context_pack, DEFAULT_QUESTIONS, to_files`, `backend/app/api/v1/context_pack.py - generate_context_pack_endpoint`, `backend/app/api/v1/router.py - include context_pack router`

Tests: `backend/tests/test_context_pack.py - test_generate_context_pack_full, test_generate_context_pack_missing_required, test_generate_context_pack_unknown_fields`

### gtm-scorers — GTM Scorers: Offer Stack & Proof Assets

Status: planned

Acceptance:
- Offer stack scorer rejects lines with no pain point
- Proof assets scorer rejects claims without source/permission
- Deterministic scoring algorithms

### pick-gtm-tools — Pick GTM Tools with MCP Integration

Status: planned

Acceptance:
- Searches GTM Directory MCP server
- Returns cited tool shortlists
- No API key required

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)

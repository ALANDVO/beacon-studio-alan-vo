# Changelog

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint



## [Unreleased]

### Added
- Company Context Pack Generator: interactive interview flow via API endpoint
  - POST /api/v1/context-pack/generate accepts company_name, description, target_market, value_prop, and optional fields (pricing, competitors, differentiators, go_to_market, team, metrics)
  - Generates company_context.md and per-section markdown files in output directory
  - Marks unknown/unsourced required fields with ⚠️ prefix and [UNKNOWN - Required field not provided] content
  - Uses existing ContextSection, ContextPack, generate_context_pack, and DEFAULT_QUESTIONS from backend/app/services/context.py

### Changed
- Updated PLAN.md to mark company-context-pack as in_progress
- Updated feature-plan.json company-context-pack status to in_progress

### Fixed
- Fixed router.py double-prefix issue with context_pack endpoint
- Fixed context_pack.py API router to remove redundant /context-pack prefix

Known issues: STATUS.md.



Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

## 1.7.0 — work-in-progress checkpoint

### Added
- Plugin Marketplace Core Domain Engine: CRUD operations for plugins with harness, category, and install command
- Search and filter plugins by harness, category, and tags
- Plugin detail view with install instructions
- Export/import plugin collections via API endpoints

### Changed
- Refactored plugin API routes to use POST method for export/import (avoids FastAPI route matching conflicts with {plugin_id} parameter)
- Updated plugin model with proper tags JSON serialization

### Fixed
- Resolved FastAPI route matching issue where GET paths under /api/v1/plugins/ were being matched to {plugin_id} parameter route

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

### Fixed
- Backend auth callback endpoint: removed buggy state check (`request.state != request.state` always false)
- Backend auth callback endpoint: added OIDC nonce validation from ID token

### Added
- Backend OIDC PKCE authentication flow implementation
  - `/api/v1/auth/login` — initiates PKCE flow with Keycloak
  - `/api/v1/auth/callback` — exchanges code for tokens, validates state and nonce
  - `/api/v1/auth/logout` — performs OIDC logout
  - `/api/v1/auth/me` — returns current user info (demo mode supported)
- JWKS client with 1-hour caching for token validation
- Token exchanger for authorization code exchange with PKCE
- Role-based access control dependencies (viewer/operator/admin)
- Demo mode for development (explicit opt-in via DEMO_MODE=true)

### Security
- PKCE (S256) for authorization code flow
- State and nonce generation/validation for OIDC
- Constant-time state comparison
- Access tokens validated via JWKS from Keycloak
- In-memory PKCE store (Redis recommended for production)

 Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-10-21

### Added
- Initial project skeleton with FastAPI backend and React + TypeScript + Vite frontend
- Docker Compose configuration with backend, frontend, Keycloak, and PostgreSQL
- CI workflow for backend tests, frontend build/test, and Docker builds
- Portfolio configuration and project metadata
- Project structure per owned-app contract
- **Backend (16 modules)**: FastAPI app, config, database, security, API routes (health, plugins, audit, context, GTM), SQLAlchemy models (Plugin, AuditRun, AuditFinding, ContextPack, ContextSection, GTMOfferStack, GTMOfferLine, GTMProofAsset, GTMProofClaim), services (audit, context, GTM scorers)
- **Frontend (6 modules)**: React app with typed API client, Layout, PluginCard, Dashboard, Vite config
- Plugin marketplace API with pagination, filtering, search
- Skill audit engine with static analysis of SKILL.md frontmatter/body
- Company context pack generator with interview questions
- GTM scorers for offer stack (pain-point validation) and proof assets (source/permission validation)
- MCP tool picker stub for GTM Directory integration
- Role-based access control (viewer/operator/admin)
- Demo mode with explicit opt-in

### Security
- OIDC PKCE authentication flow designed with Keycloak realm export
- SQLite persistent storage with parameterized queries
- Non-root Docker users configured
- CORS restricted to configured frontend URL
- No hardcoded secrets; all via environment variables

## [Unreleased]

### Planned
- OIDC authentication with Keycloak (SPA PKCE flow)
- Plugin marketplace CRUD and search (UI integration)
- Skill audit engine for static analysis (UI integration)
- Company context pack generator (UI integration)
- GTM scorers (offer stack, proof assets) (UI integration)
- Pick GTM tools with MCP integration (UI integration)

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)

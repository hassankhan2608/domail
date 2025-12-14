# Development Roadmap

## Overview

Phased development plan for building Domail from initial setup to production deployment.

## Requirements

### Requirement: Phase 1 - Project Setup

The project SHALL be initialized with proper tooling and configuration.

#### Scenario: Monorepo initialization
- **GIVEN** a new project directory
- **WHEN** Phase 1 is complete
- **THEN** pnpm workspaces are configured
- **AND** apps/web and apps/smtp directories exist
- **AND** packages/database directory exists

#### Scenario: Next.js setup
- **GIVEN** apps/web directory
- **WHEN** Phase 1 is complete
- **THEN** Next.js 15 is installed with TypeScript
- **AND** Tailwind CSS is configured
- **AND** shadcn/ui is initialized
- **AND** ESLint and Prettier are configured

#### Scenario: Docker setup
- **GIVEN** project root
- **WHEN** Phase 1 is complete
- **THEN** docker-compose.dev.yml exists
- **AND** PostgreSQL container is configured
- **AND** `docker compose up` starts the database

### Requirement: Phase 2 - Database and Auth

The system SHALL have working database and authentication.

#### Scenario: Prisma setup
- **GIVEN** Phase 1 is complete
- **WHEN** Phase 2 is complete
- **THEN** Prisma schema is defined
- **AND** migrations run successfully
- **AND** Prisma Client is generated

#### Scenario: NextAuth setup
- **GIVEN** Prisma is configured
- **WHEN** Phase 2 is complete
- **THEN** NextAuth.js with Credentials provider works
- **AND** registration endpoint exists
- **AND** login/logout functions correctly
- **AND** sessions persist across page reloads

### Requirement: Phase 3 - Core API

The system SHALL have complete REST API for addresses and emails.

#### Scenario: Address API
- **GIVEN** Phase 2 is complete
- **WHEN** Phase 3 is complete
- **THEN** CRUD endpoints for addresses work
- **AND** addresses are linked to authenticated user
- **AND** random and custom address creation works

#### Scenario: Email API
- **GIVEN** addresses API exists
- **WHEN** Phase 3 is complete
- **THEN** email listing endpoint works
- **AND** single email retrieval works
- **AND** email deletion works
- **AND** read status toggle works

### Requirement: Phase 4 - SMTP Server

The system SHALL receive and store emails via SMTP.

#### Scenario: SMTP server running
- **GIVEN** Phase 3 is complete
- **WHEN** Phase 4 is complete
- **THEN** Python SMTP server starts on port 25
- **AND** accepts incoming email connections
- **AND** parses email content correctly

#### Scenario: Email storage
- **GIVEN** SMTP server receives an email
- **WHEN** the recipient exists in database
- **THEN** email is stored with correct data
- **AND** attachments are saved to filesystem
- **AND** email appears in user's inbox via API

### Requirement: Phase 5 - Frontend Landing

The system SHALL have an attractive landing page.

#### Scenario: Landing page complete
- **GIVEN** Phase 4 is complete
- **WHEN** Phase 5 is complete
- **THEN** hero section displays value proposition
- **AND** features section highlights key benefits
- **AND** navigation links to auth pages
- **AND** page is fully responsive

### Requirement: Phase 6 - Frontend Auth UI

The system SHALL have functional auth pages.

#### Scenario: Auth pages complete
- **GIVEN** Phase 5 is complete
- **WHEN** Phase 6 is complete
- **THEN** login page with form validation exists
- **AND** registration page with form validation exists
- **AND** error messages display correctly
- **AND** successful auth redirects to dashboard

### Requirement: Phase 7 - Frontend Dashboard

The system SHALL have a complete dashboard experience.

#### Scenario: Dashboard complete
- **GIVEN** Phase 6 is complete
- **WHEN** Phase 7 is complete
- **THEN** address list displays with unread counts
- **AND** new address creation works
- **AND** inbox view shows emails
- **AND** email viewer renders content safely
- **AND** real-time polling updates inbox
- **AND** all actions have loading states

### Requirement: Phase 8 - Polish and Deploy

The system SHALL be production-ready.

#### Scenario: Production ready
- **GIVEN** Phase 7 is complete
- **WHEN** Phase 8 is complete
- **THEN** error boundaries handle failures gracefully
- **AND** loading skeletons appear for all data fetching
- **AND** Docker production images are optimized
- **AND** environment variables are documented
- **AND** README with setup instructions exists

## Timeline Estimates

| Phase | Duration | Dependencies |
|-------|----------|--------------|
| Phase 1 | 1 day | None |
| Phase 2 | 1-2 days | Phase 1 |
| Phase 3 | 1-2 days | Phase 2 |
| Phase 4 | 2-3 days | Phase 3 |
| Phase 5 | 1 day | Phase 1 |
| Phase 6 | 1 day | Phase 2, Phase 5 |
| Phase 7 | 2-3 days | Phase 3, Phase 6 |
| Phase 8 | 1-2 days | Phase 7 |

**Total Estimated Duration**: 10-15 days

## Milestones

1. **M1: Foundation** - Phases 1-2 complete (project setup, auth working)
2. **M2: Backend Complete** - Phases 3-4 complete (API + SMTP functional)
3. **M3: MVP** - Phases 5-7 complete (full user experience)
4. **M4: Production** - Phase 8 complete (deployment ready)

## Technical Notes

- Phases 5-6 can run in parallel with Phases 3-4
- Each phase should end with a working, testable increment
- Commit after each major task within a phase
- Run tests before moving to next phase

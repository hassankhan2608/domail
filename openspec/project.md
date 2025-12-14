# Project Context

## Purpose

**Domail** is a self-hosted disposable email service that allows users to create temporary email addresses for privacy protection. Unlike pure temporary mail services, Domail provides user accounts with authentication, enabling users to manage multiple temporary addresses and access their inboxes across sessions.

### Goals
- Provide instant, disposable email addresses for privacy protection
- Enable user registration/login for persistent access to temp addresses
- Deliver a modern, responsive, and intuitive user interface
- Self-hosted solution with no dependency on third-party email APIs
- Support real-time email reception via custom SMTP server

### Target Users
- Privacy-conscious individuals avoiding spam
- Developers testing email functionality
- Users signing up for services without exposing real email
- Anyone needing temporary email addresses with account persistence

## Tech Stack

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript 5** - Type-safe JavaScript
- **Tailwind CSS 4** - Utility-first CSS framework
- **shadcn/ui** - Accessible, customizable UI components (Radix UI primitives)
- **Lucide React** - Icon library
- **Sonner** - Toast notifications
- **React Hook Form + Zod** - Form handling and validation
- **Framer Motion** - Animations (optional polish)

### Backend
- **Next.js API Routes** - REST API endpoints
- **NextAuth.js v5** - Authentication with Credentials provider
- **Prisma ORM** - Database access and migrations
- **bcrypt** - Password hashing
- **PostgreSQL 16** - Primary database

### SMTP Server
- **Python 3.11+** - Runtime
- **aiosmtpd** - Async SMTP server for receiving emails
- **asyncpg** - Async PostgreSQL driver
- **python-dotenv** - Environment configuration

### DevOps & Tooling
- **Bun** - Fast JavaScript runtime and package manager with workspace support
- **Docker + Docker Compose** - Containerization
- **ESLint** - Linting (Next.js + Prettier plugin)
- **Prettier** - Code formatting
- **Biome** - Fast linter and formatter (alternative to ESLint+Prettier)

## Project Conventions

### Code Style
- **TypeScript**: Strict mode enabled, no `any` types
- **Naming**: 
  - Components: PascalCase (`EmailList.tsx`)
  - Utilities: camelCase (`formatDate.ts`)
  - Constants: SCREAMING_SNAKE_CASE
  - Files: kebab-case for routes, PascalCase for components
- **Imports**: Absolute imports using `@/` alias
- **Components**: Prefer composition over inheritance
- **Server/Client**: Explicit `"use client"` directive only when needed

### Architecture Patterns
- **Monorepo Structure**: 
  - `apps/web` - Next.js frontend and API
  - `apps/smtp` - Python SMTP server
  - `packages/database` - Shared Prisma schema
- **API Design**: RESTful endpoints under `/api/`
- **State Management**: React Server Components + client hooks where needed
- **Database**: Prisma ORM with PostgreSQL, migrations for schema changes
- **Authentication**: JWT sessions via NextAuth.js Credentials provider

### Testing Strategy
- **Unit Tests**: Vitest for utility functions and hooks
- **Integration Tests**: API route testing
- **E2E Tests**: Playwright for critical user flows (optional)
- **Coverage**: Focus on business logic and auth flows

### Git Workflow
- **Branching**: Feature branches from `main`
- **Commits**: Conventional commits (`feat:`, `fix:`, `chore:`, `docs:`)
- **PRs**: Required for all changes, squash merge preferred
- **CI**: Lint and type-check on all PRs

## Domain Context

### Email Terminology
- **Temp Address**: A disposable email address (e.g., `abc123@domail.com`)
- **Inbox**: Collection of emails received at a temp address
- **Domain**: The email domain used for temp addresses (configurable)
- **SMTP**: Protocol for receiving emails (port 25)

### User Roles
- **Guest**: Can view landing page, must register to use service
- **Authenticated User**: Can create temp addresses, view inbox, manage emails

### Email Lifecycle
1. External sender sends email to temp address
2. SMTP server receives and parses email
3. Email stored in PostgreSQL linked to temp address
4. User views email via web dashboard
5. User can delete emails or entire temp addresses

## Important Constraints

### Technical Constraints
- SMTP server requires root/privileged access for port 25
- Single domain per deployment (configurable via env)
- No outbound email sending (receive-only)
- Emails stored indefinitely until user deletes or address expires

### Security Requirements
- Passwords hashed with bcrypt (min 10 rounds)
- Session tokens as HTTP-only cookies
- CSRF protection enabled
- HTML emails rendered in sandboxed iframe
- Rate limiting on auth endpoints

### Performance Goals
- Page load < 3 seconds on 3G
- Email list polling: 10-30 second intervals
- Support 1000+ concurrent users per instance

## External Dependencies

### Required Services
- **PostgreSQL**: Primary database (self-hosted or managed)
- **DNS/MX Records**: Domain must have MX record pointing to SMTP server

### Optional Integrations
- **Docker Registry**: For container image storage
- **Reverse Proxy**: nginx/Caddy for SSL termination
- **Monitoring**: Prometheus/Grafana (optional)

## Project Structure

```
domail/
├── apps/
│   ├── web/                    # Next.js 15 Application
│   │   ├── src/
│   │   │   ├── app/            # App Router pages
│   │   │   ├── components/     # React components
│   │   │   ├── lib/            # Utilities and helpers
│   │   │   └── types/          # TypeScript types
│   │   ├── prisma/             # Prisma schema (symlink)
│   │   └── package.json
│   └── smtp/                   # Python SMTP Server
│       ├── src/
│       │   ├── server.py       # SMTP server entry
│       │   ├── handlers.py     # Email handlers
│       │   └── database.py     # DB connection
│       ├── requirements.txt
│       └── Dockerfile
├── packages/
│   └── database/               # Shared Prisma schema
│       ├── prisma/
│       │   └── schema.prisma
│       └── package.json
├── docker-compose.yml
├── .env.example
└── package.json
```

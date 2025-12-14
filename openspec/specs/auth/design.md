# Architecture Design

## Context

Domail is a self-hosted disposable email service requiring:
1. Web frontend for user interaction
2. API backend for data management
3. SMTP server for receiving emails
4. Shared database for persistence

## Goals / Non-Goals

### Goals
- Clean separation between web app and SMTP server
- Shared database schema across services
- Easy local development with Docker Compose
- Production-ready containerization
- Type-safe database access

### Non-Goals
- Microservices architecture (overkill for this scale)
- Message queues between services (direct DB writes sufficient)
- Multi-region deployment
- Horizontal scaling (single instance per service initially)

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Internet                                 │
└─────────────────────────────────────────────────────────────────┘
                    │                           │
                    │ HTTP (443)                │ SMTP (25)
                    ▼                           ▼
┌─────────────────────────────┐   ┌─────────────────────────────┐
│      Reverse Proxy          │   │                             │
│    (nginx/Caddy/Traefik)    │   │                             │
└─────────────────────────────┘   │                             │
                    │              │                             │
                    │ HTTP (3000)  │                             │
                    ▼              │                             │
┌─────────────────────────────┐   │   ┌─────────────────────────┐
│                             │   │   │                         │
│     Next.js App (web)       │   │   │   Python SMTP Server    │
│                             │   │   │        (smtp)           │
│  ┌───────────────────────┐  │   │   │                         │
│  │   React Frontend      │  │   │   │  ┌───────────────────┐  │
│  │   (App Router)        │  │   │   │  │   aiosmtpd        │  │
│  └───────────────────────┘  │   │   │  │   Handler         │  │
│  ┌───────────────────────┐  │   │   │  └───────────────────┘  │
│  │   API Routes          │  │   │   │  ┌───────────────────┐  │
│  │   (/api/*)            │  │   │   │  │   Email Parser    │  │
│  └───────────────────────┘  │   │   │  └───────────────────┘  │
│  ┌───────────────────────┐  │   │   │  ┌───────────────────┐  │
│  │   NextAuth.js         │  │   │   │  │   DB Writer       │  │
│  │   (Authentication)    │  │   │   │  └───────────────────┘  │
│  └───────────────────────┘  │   │   │                         │
│  ┌───────────────────────┐  │   │   └─────────────────────────┘
│  │   Prisma Client       │  │   │               │
│  └───────────────────────┘  │   │               │
│                             │   │               │
└─────────────────────────────┘   │               │
                    │              │               │
                    │              │               │
                    ▼              ▼               ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│                      PostgreSQL Database                         │
│                                                                  │
│  ┌──────────┐ ┌─────────────┐ ┌───────┐ ┌────────────┐ ┌──────┐│
│  │  users   │ │ tempaddress │ │emails │ │attachments │ │domain││
│  └──────────┘ └─────────────┘ └───────┘ └────────────┘ └──────┘│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Directory Structure

```
domail/
├── apps/
│   ├── web/                        # Next.js 15 Application
│   │   ├── src/
│   │   │   ├── app/                # App Router
│   │   │   │   ├── (auth)/         # Auth route group
│   │   │   │   │   ├── login/
│   │   │   │   │   └── register/
│   │   │   │   ├── dashboard/      # Protected routes
│   │   │   │   │   ├── inbox/[addressId]/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── api/            # API routes
│   │   │   │   │   ├── auth/
│   │   │   │   │   ├── addresses/
│   │   │   │   │   ├── emails/
│   │   │   │   │   └── domains/
│   │   │   │   ├── layout.tsx
│   │   │   │   ├── page.tsx        # Landing page
│   │   │   │   └── globals.css
│   │   │   ├── components/
│   │   │   │   ├── ui/             # shadcn/ui components
│   │   │   │   ├── layout/         # Navbar, Footer, Sidebar
│   │   │   │   ├── auth/           # Login/Register forms
│   │   │   │   ├── email/          # Email list, viewer
│   │   │   │   ├── address/        # Address cards, forms
│   │   │   │   └── landing/        # Hero, Features
│   │   │   ├── lib/
│   │   │   │   ├── auth.ts         # NextAuth config
│   │   │   │   ├── prisma.ts       # Prisma client
│   │   │   │   ├── utils.ts        # Utilities
│   │   │   │   └── validations.ts  # Zod schemas
│   │   │   └── types/
│   │   │       └── index.ts
│   │   ├── prisma/
│   │   │   └── schema.prisma       # Symlink to packages/database
│   │   ├── public/
│   │   ├── next.config.js
│   │   ├── tailwind.config.ts
│   │   ├── tsconfig.json
│   │   └── package.json
│   │
│   └── smtp/                       # Python SMTP Server
│       ├── src/
│       │   ├── __init__.py
│       │   ├── server.py           # Entry point
│       │   ├── handler.py          # SMTP handlers
│       │   ├── parser.py           # Email parsing
│       │   ├── database.py         # PostgreSQL connection
│       │   └── config.py           # Configuration
│       ├── tests/
│       ├── requirements.txt
│       ├── Dockerfile
│       └── pyproject.toml
│
├── packages/
│   └── database/                   # Shared database schema
│       ├── prisma/
│       │   ├── schema.prisma
│       │   └── migrations/
│       └── package.json
│
├── docker/
│   ├── web.Dockerfile
│   ├── smtp.Dockerfile
│   └── postgres/
│       └── init.sql
│
├── docker-compose.yml
├── docker-compose.dev.yml
├── pnpm-workspace.yaml
├── package.json
├── .env.example
├── .gitignore
├── .eslintrc.js
├── .prettierrc
└── README.md
```

## Technology Decisions

### Decision: Monorepo with pnpm Workspaces
- **Rationale**: Shared database schema, atomic commits, simpler dependency management
- **Alternatives**: Separate repos (rejected - coordination overhead), npm workspaces (pnpm is faster)

### Decision: Next.js 15 with App Router
- **Rationale**: Latest stable, RSC support, API routes colocated, excellent DX
- **Alternatives**: Pages Router (older pattern), separate frontend/backend (more complexity)

### Decision: Prisma ORM
- **Rationale**: Type-safe, excellent migrations, works with both Node.js and can generate types for reference
- **Alternatives**: Drizzle (newer, less ecosystem), raw SQL (no type safety)

### Decision: Python for SMTP Server
- **Rationale**: aiosmtpd is mature and well-documented, async support
- **Alternatives**: Node.js smtp-server (less mature), Go (team familiarity)

### Decision: PostgreSQL
- **Rationale**: Robust, reliable, excellent Prisma support, handles attachments well
- **Alternatives**: SQLite (scaling limitations), MySQL (less feature-rich)

## Risks / Trade-offs

### Risk: Two language runtime (Node.js + Python)
- **Mitigation**: Docker Compose ensures consistent environments
- **Trade-off**: Slightly more complex CI/CD, but worth it for best-in-class SMTP library

### Risk: Direct database writes from SMTP server
- **Mitigation**: Use transactions, implement retry logic
- **Trade-off**: Simpler than message queue, but tighter coupling

### Risk: Session-based auth with JWT
- **Mitigation**: HTTP-only cookies, short expiry, CSRF protection
- **Trade-off**: Stateless but requires cookie support

## Open Questions

- [ ] Should we implement attachment storage in filesystem or cloud (S3)?
- [ ] Rate limiting strategy for SMTP and API endpoints?
- [ ] Email retention policy (auto-delete after X days)?

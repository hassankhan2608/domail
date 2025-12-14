# Domail

A self-hosted disposable email service with user authentication. Receive emails at temporary addresses, manage multiple inboxes, and keep your real email private.

## Features

- **User Authentication** - Register and login with email/password
- **Temporary Email Addresses** - Create disposable addresses on your own domain
- **Real-time Email Reception** - Receive emails via built-in SMTP server
- **Multiple Addresses** - Manage multiple temporary addresses per account
- **Dark Theme UI** - Modern, clean interface built with shadcn/ui
- **Self-Hosted** - Full control over your data and privacy

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 15 (App Router), TypeScript, Tailwind CSS v4, shadcn/ui |
| Backend | Next.js API Routes, NextAuth.js v5 (Credentials Provider) |
| Database | PostgreSQL 16, Prisma ORM |
| SMTP Server | Python 3.11+, aiosmtpd, asyncpg |
| Package Manager | Bun (with workspaces) |
| Containerization | Docker + Docker Compose |

## Project Structure

```
domail/
├── apps/
│   ├── web/                    # Next.js frontend + API
│   │   ├── src/
│   │   │   ├── app/            # App Router pages & API routes
│   │   │   ├── components/     # React components (shadcn/ui)
│   │   │   ├── lib/            # Utilities (auth, etc.)
│   │   │   └── types/          # TypeScript type definitions
│   │   └── ...
│   └── smtp/                   # Python SMTP server
│       ├── src/
│       │   ├── config.py       # Environment configuration
│       │   ├── database.py     # Async PostgreSQL connection
│       │   ├── handler.py      # Email receiving & parsing
│       │   └── server.py       # SMTP server entry point
│       ├── Dockerfile
│       └── requirements.txt
├── packages/
│   └── database/               # Shared Prisma client
│       ├── prisma/
│       │   └── schema.prisma   # Database schema
│       └── src/
│           └── index.ts        # Prisma client export
├── openspec/                   # Project specifications
│   ├── project.md              # Project context
│   └── specs/                  # Feature specifications
├── docker-compose.yml          # Production compose
├── docker-compose.dev.yml      # Development compose (PostgreSQL)
└── package.json                # Root workspace config
```

## Prerequisites

- [Bun](https://bun.sh/) v1.0+
- [Docker](https://www.docker.com/) & Docker Compose
- Python 3.11+ (for SMTP server, or use Docker)

## Getting Started

### 1. Clone and Install Dependencies

```bash
git clone <repository-url>
cd domail
bun install
```

### 2. Environment Setup

Copy the example environment file and configure:

```bash
cp .env.example .env
```

Required environment variables:

```env
# Database
DATABASE_URL="postgresql://domail:domail@localhost:5432/domail"

# NextAuth.js
AUTH_SECRET="your-secret-key-here"  # Generate with: openssl rand -base64 32
AUTH_URL="http://localhost:3000"

# SMTP Server
SMTP_HOST="0.0.0.0"
SMTP_PORT="25"

# Domains (comma-separated list of domains to accept mail for)
MAIL_DOMAINS="example.com,mail.example.com"

# Attachments storage path
ATTACHMENTS_PATH="./attachments"
```

### 3. Start Development Database

```bash
docker compose -f docker-compose.dev.yml up -d
```

### 4. Initialize Database

```bash
# Generate Prisma client
bun run db:generate

# Push schema to database
bun run db:push
```

### 5. Run Development Servers

**Web Application:**

```bash
bun run dev:web
# or
cd apps/web && bun dev
```

The web app will be available at http://localhost:3000

**SMTP Server (requires root for port 25):**

```bash
cd apps/smtp
pip install -r requirements.txt
sudo python -m src.server
```

Or use a higher port (e.g., 2525) for development without root.

## Database Schema

The application uses the following data models:

- **User** - Authenticated users with email/password
- **TempAddress** - Temporary email addresses owned by users
- **Email** - Received emails linked to temp addresses
- **Attachment** - Email attachments with file storage
- **Domain** - Configured domains for receiving mail

## Available Scripts

```bash
# Development
bun run dev           # Run all apps in dev mode
bun run dev:web       # Run web app only
bun run dev:smtp      # Run SMTP server only

# Build
bun run build         # Build all apps

# Database
bun run db:generate   # Generate Prisma client
bun run db:push       # Push schema to database
bun run db:migrate    # Run migrations
bun run db:studio     # Open Prisma Studio

# Code Quality
bun run lint          # Lint all apps
bun run format        # Format code with Prettier
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/callback/credentials` | Login with credentials |
| GET | `/api/auth/session` | Get current session |
| POST | `/api/auth/signout` | Sign out |

### Addresses (Coming Soon)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/addresses` | List user's temp addresses |
| POST | `/api/addresses` | Create new temp address |
| DELETE | `/api/addresses/:id` | Delete temp address |

### Emails (Coming Soon)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/emails` | List emails for an address |
| GET | `/api/emails/:id` | Get email details |
| DELETE | `/api/emails/:id` | Delete email |
| GET | `/api/emails/:id/attachments/:attachmentId` | Download attachment |

## Docker Deployment

Build and run with Docker Compose:

```bash
# Build images
docker compose build

# Start services
docker compose up -d
```

This will start:
- PostgreSQL database
- Next.js web application
- Python SMTP server

## Development Roadmap

- [x] Phase 1: Project Setup & Configuration
- [x] Phase 2: Database Schema & Auth System
- [ ] Phase 3: Core API (Addresses, Emails)
- [ ] Phase 4: SMTP Server Integration
- [ ] Phase 5: Landing Page
- [ ] Phase 6: Auth UI (Login/Register)
- [ ] Phase 7: Dashboard & Email Viewer
- [ ] Phase 8: Polish & Production Deploy

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by [LaughMail](https://github.com/AshGw/laughmail) for UI/UX design
- SMTP implementation based on [aiosmtpd](https://aiosmtpd.readthedocs.io/)

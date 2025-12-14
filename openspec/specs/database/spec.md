# Database Schema

## Overview

PostgreSQL database schema managed by Prisma ORM for storing users, temporary addresses, emails, and attachments.

## Requirements

### Requirement: User Model

The system SHALL store user account information securely.

#### Scenario: User data storage
- **GIVEN** a user registers
- **WHEN** their account is created
- **THEN** the following are stored:
  - Unique ID (cuid)
  - Email address (unique)
  - Hashed password
  - Created/updated timestamps

### Requirement: TempAddress Model

The system SHALL store temporary email addresses linked to users.

#### Scenario: Address data storage
- **GIVEN** a user creates a temp address
- **WHEN** the address is stored
- **THEN** the following are recorded:
  - Unique ID (cuid)
  - Full address (unique, e.g., `test@domail.com`)
  - User ID (foreign key)
  - Created timestamp
  - Optional expiration timestamp

#### Scenario: Cascade delete
- **GIVEN** a user deletes their account
- **WHEN** the deletion is processed
- **THEN** all their temp addresses are deleted
- **AND** all associated emails are deleted

### Requirement: Email Model

The system SHALL store received emails with full content.

#### Scenario: Email data storage
- **GIVEN** an email is received
- **WHEN** it is stored
- **THEN** the following are recorded:
  - Unique ID (cuid)
  - Temp address ID (foreign key)
  - Sender address
  - Sender name (optional)
  - Subject
  - Plain text body (optional)
  - HTML body (optional)
  - Read status (boolean)
  - Received timestamp

### Requirement: Attachment Model

The system SHALL store email attachment metadata.

#### Scenario: Attachment data storage
- **GIVEN** an email with attachments
- **WHEN** stored
- **THEN** each attachment records:
  - Unique ID (cuid)
  - Email ID (foreign key)
  - Filename
  - MIME type
  - File size in bytes
  - Storage path

### Requirement: Domain Model

The system SHALL store available email domains.

#### Scenario: Domain configuration
- **GIVEN** the system is configured
- **WHEN** domains are set up
- **THEN** each domain stores:
  - Unique ID (cuid)
  - Domain name (unique)
  - Active status
  - Created timestamp

## Schema Definition

```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

model User {
  id            String        @id @default(cuid())
  email         String        @unique
  password      String
  createdAt     DateTime      @default(now())
  updatedAt     DateTime      @updatedAt
  tempAddresses TempAddress[]
}

model TempAddress {
  id        String    @id @default(cuid())
  address   String    @unique
  userId    String
  user      User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  createdAt DateTime  @default(now())
  expiresAt DateTime?
  emails    Email[]

  @@index([userId])
}

model Email {
  id            String       @id @default(cuid())
  tempAddressId String
  tempAddress   TempAddress  @relation(fields: [tempAddressId], references: [id], onDelete: Cascade)
  fromAddress   String
  fromName      String?
  subject       String       @default("(No Subject)")
  bodyText      String?
  bodyHtml      String?
  isRead        Boolean      @default(false)
  receivedAt    DateTime     @default(now())
  attachments   Attachment[]

  @@index([tempAddressId])
  @@index([receivedAt])
}

model Attachment {
  id       String @id @default(cuid())
  emailId  String
  email    Email  @relation(fields: [emailId], references: [id], onDelete: Cascade)
  filename String
  mimeType String
  size     Int
  path     String

  @@index([emailId])
}

model Domain {
  id        String   @id @default(cuid())
  domain    String   @unique
  isActive  Boolean  @default(true)
  createdAt DateTime @default(now())
}
```

## Technical Notes

- Primary keys: cuid for URL-safe, globally unique IDs
- Cascade deletes: User -> TempAddress -> Email -> Attachment
- Indexes: On foreign keys and frequently queried fields
- Password storage: bcrypt hash (handled in application layer)
- Timestamps: Managed by Prisma (`@default(now())`, `@updatedAt`)

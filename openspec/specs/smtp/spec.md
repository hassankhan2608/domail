# SMTP Server

## Overview

Python-based SMTP server that receives incoming emails and stores them in the database.

## Requirements

### Requirement: Receive Emails

The system SHALL accept incoming emails via SMTP protocol on port 25.

#### Scenario: Receive valid email
- **GIVEN** an external mail server sends an email
- **WHEN** the recipient is a valid temp address (e.g., `test@domail.com`)
- **THEN** the email is accepted (250 OK)
- **AND** parsed and stored in the database

#### Scenario: Reject invalid recipient domain
- **GIVEN** an incoming email
- **WHEN** the recipient domain doesn't match the configured domain
- **THEN** the email is rejected (550 error)

#### Scenario: Reject non-existent address
- **GIVEN** an incoming email
- **WHEN** the recipient address doesn't exist in the database
- **THEN** the email is rejected (550 User not found)
- **OR** optionally accepted and discarded (configurable)

### Requirement: Parse Email Content

The system SHALL parse email headers and body content.

#### Scenario: Parse standard email
- **GIVEN** a received email
- **WHEN** it is processed
- **THEN** the following are extracted:
  - From address and name
  - To address
  - Subject line
  - Received timestamp
  - Plain text body
  - HTML body (if present)

#### Scenario: Parse email with attachments
- **GIVEN** an email with MIME attachments
- **WHEN** it is processed
- **THEN** attachments are extracted
- **AND** saved to storage
- **AND** metadata recorded in database

#### Scenario: Handle missing subject
- **GIVEN** an email without a Subject header
- **WHEN** it is parsed
- **THEN** subject defaults to "(No Subject)"

### Requirement: Store Emails

The system SHALL persist received emails in PostgreSQL.

#### Scenario: Store email successfully
- **GIVEN** a parsed email
- **WHEN** storage is attempted
- **THEN** the email is inserted into the emails table
- **AND** linked to the correct temp address

#### Scenario: Handle database connection failure
- **GIVEN** the database is unreachable
- **WHEN** an email is received
- **THEN** the SMTP server returns a temporary failure (451)
- **AND** the sending server will retry

### Requirement: Server Lifecycle

The system SHALL manage server startup and shutdown gracefully.

#### Scenario: Server startup
- **GIVEN** the SMTP server is started
- **WHEN** initialization completes
- **THEN** it listens on the configured host and port
- **AND** logs "SMTP server started on {host}:{port}"

#### Scenario: Graceful shutdown
- **GIVEN** the server receives SIGTERM
- **WHEN** shutdown is initiated
- **THEN** active connections are completed
- **AND** the server stops accepting new connections
- **AND** logs "SMTP server stopped"

### Requirement: Connection Limits

The system SHALL enforce connection and message limits.

#### Scenario: Max message size
- **GIVEN** an incoming email
- **WHEN** the message exceeds 25MB
- **THEN** the message is rejected (552 Message size exceeded)

#### Scenario: Rate limiting
- **GIVEN** a single IP sending many emails
- **WHEN** the rate exceeds 100 emails/minute
- **THEN** subsequent emails are temporarily rejected (421)

## Technical Notes

- Library: aiosmtpd (async SMTP server)
- Database driver: asyncpg for async PostgreSQL
- Port: 25 (requires root/privileged access)
- TLS: Optional STARTTLS support
- Logging: Structured logging with timestamps

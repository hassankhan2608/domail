# API Endpoints

## Overview

RESTful API endpoints implemented as Next.js API routes for managing authentication, addresses, and emails.

## Requirements

### Requirement: Authentication Endpoints

The system SHALL provide endpoints for user authentication.

#### Scenario: POST /api/auth/register
- **GIVEN** a valid registration request
- **WHEN** `POST /api/auth/register` with `{ email, password }`
- **THEN** returns `201` with user data (excluding password)
- **AND** sets session cookie

#### Scenario: Registration validation error
- **GIVEN** an invalid registration request
- **WHEN** email is invalid or password too short
- **THEN** returns `400` with validation errors

#### Scenario: NextAuth endpoints
- **GIVEN** NextAuth.js is configured
- **WHEN** requests hit `/api/auth/[...nextauth]`
- **THEN** login, logout, session, and CSRF are handled

### Requirement: Address Endpoints

The system SHALL provide endpoints for managing temporary addresses.

#### Scenario: GET /api/addresses
- **GIVEN** an authenticated user
- **WHEN** `GET /api/addresses`
- **THEN** returns `200` with array of user's addresses
- **AND** each includes unread email count

#### Scenario: Unauthorized address access
- **GIVEN** an unauthenticated request
- **WHEN** `GET /api/addresses`
- **THEN** returns `401 Unauthorized`

#### Scenario: POST /api/addresses
- **GIVEN** an authenticated user
- **WHEN** `POST /api/addresses` with optional `{ prefix }`
- **THEN** returns `201` with new address data

#### Scenario: POST /api/addresses with custom prefix
- **GIVEN** an authenticated user
- **WHEN** `POST /api/addresses` with `{ prefix: "mymail" }`
- **THEN** returns `201` with `mymail@domail.com`

#### Scenario: DELETE /api/addresses/[id]
- **GIVEN** an authenticated user owning the address
- **WHEN** `DELETE /api/addresses/{id}`
- **THEN** returns `204 No Content`
- **AND** address and all emails are deleted

#### Scenario: Delete non-owned address
- **GIVEN** an authenticated user
- **WHEN** attempting to delete another user's address
- **THEN** returns `403 Forbidden`

### Requirement: Email Endpoints

The system SHALL provide endpoints for managing emails.

#### Scenario: GET /api/addresses/[id]/emails
- **GIVEN** an authenticated user owning the address
- **WHEN** `GET /api/addresses/{id}/emails`
- **THEN** returns `200` with array of emails
- **AND** sorted by receivedAt descending

#### Scenario: GET /api/emails/[id]
- **GIVEN** an authenticated user owning the email's address
- **WHEN** `GET /api/emails/{id}`
- **THEN** returns `200` with full email content
- **AND** marks the email as read

#### Scenario: PATCH /api/emails/[id]
- **GIVEN** an authenticated user owning the email
- **WHEN** `PATCH /api/emails/{id}` with `{ isRead: false }`
- **THEN** returns `200` with updated email
- **AND** read status is toggled

#### Scenario: DELETE /api/emails/[id]
- **GIVEN** an authenticated user owning the email
- **WHEN** `DELETE /api/emails/{id}`
- **THEN** returns `204 No Content`
- **AND** email and attachments are deleted

### Requirement: Domain Endpoints

The system SHALL provide endpoints for listing available domains.

#### Scenario: GET /api/domains
- **GIVEN** any request
- **WHEN** `GET /api/domains`
- **THEN** returns `200` with array of active domains

### Requirement: Attachment Endpoints

The system SHALL provide endpoints for downloading attachments.

#### Scenario: GET /api/attachments/[id]/download
- **GIVEN** an authenticated user owning the email
- **WHEN** `GET /api/attachments/{id}/download`
- **THEN** returns the file with appropriate Content-Type
- **AND** Content-Disposition header for download

## API Response Formats

### Success Response
```json
{
  "data": { ... },
  "message": "Success"
}
```

### Error Response
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid email format",
    "details": [...]
  }
}
```

### Pagination (for list endpoints)
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 45,
    "hasMore": true
  }
}
```

## Technical Notes

- Authentication: NextAuth.js session validation on protected routes
- Validation: Zod schemas for request body validation
- Error handling: Consistent error response format
- Rate limiting: Consider implementing on auth endpoints
- CORS: Configured for same-origin by default

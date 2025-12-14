# Authentication

## Overview

User authentication system enabling registration, login, logout, and session management for the Domail application.

## Requirements

### Requirement: User Registration

The system SHALL allow users to create new accounts with email and password.

#### Scenario: Successful registration
- **GIVEN** a user is on the registration page
- **WHEN** they submit a valid email and password (min 8 characters)
- **THEN** a new user account is created
- **AND** the user is automatically logged in
- **AND** redirected to the dashboard

#### Scenario: Registration with existing email
- **GIVEN** a user attempts to register
- **WHEN** they submit an email that already exists
- **THEN** an error message is displayed: "Email already registered"
- **AND** no new account is created

#### Scenario: Registration with invalid password
- **GIVEN** a user attempts to register
- **WHEN** they submit a password shorter than 8 characters
- **THEN** an error message is displayed: "Password must be at least 8 characters"
- **AND** no account is created

### Requirement: User Login

The system SHALL allow registered users to authenticate with email and password.

#### Scenario: Successful login
- **GIVEN** a registered user is on the login page
- **WHEN** they submit valid credentials
- **THEN** a session is created
- **AND** the user is redirected to the dashboard

#### Scenario: Login with invalid credentials
- **GIVEN** a user attempts to login
- **WHEN** they submit incorrect email or password
- **THEN** an error message is displayed: "Invalid email or password"
- **AND** no session is created

#### Scenario: Login with unregistered email
- **GIVEN** a user attempts to login
- **WHEN** they submit an email that doesn't exist
- **THEN** an error message is displayed: "Invalid email or password"
- **AND** no session is created

### Requirement: User Logout

The system SHALL allow authenticated users to end their session.

#### Scenario: Successful logout
- **GIVEN** an authenticated user
- **WHEN** they click the logout button
- **THEN** their session is invalidated
- **AND** they are redirected to the landing page

### Requirement: Session Management

The system SHALL maintain user sessions using JWT tokens stored in HTTP-only cookies.

#### Scenario: Session persistence
- **GIVEN** an authenticated user
- **WHEN** they close and reopen the browser within session validity
- **THEN** they remain logged in

#### Scenario: Session expiry
- **GIVEN** an authenticated user with an expired session
- **WHEN** they attempt to access a protected route
- **THEN** they are redirected to the login page

### Requirement: Route Protection

The system SHALL protect authenticated routes from unauthorized access.

#### Scenario: Unauthenticated access to dashboard
- **GIVEN** an unauthenticated user
- **WHEN** they attempt to access `/dashboard`
- **THEN** they are redirected to `/login`
- **AND** the original URL is preserved for post-login redirect

#### Scenario: Authenticated access to dashboard
- **GIVEN** an authenticated user
- **WHEN** they access `/dashboard`
- **THEN** the page loads successfully

## Technical Notes

- Password hashing: bcrypt with minimum 10 rounds
- Session strategy: JWT with 7-day expiry
- Auth provider: NextAuth.js Credentials provider
- Validation: Zod schemas for input validation

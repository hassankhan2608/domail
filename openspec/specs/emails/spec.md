# Email Management

## Overview

Viewing, managing, and interacting with emails received at temporary addresses.

## Requirements

### Requirement: List Emails

The system SHALL display all emails received at a selected temporary address.

#### Scenario: View inbox with emails
- **GIVEN** an address with 5 emails
- **WHEN** the user selects that address
- **THEN** all 5 emails are listed
- **AND** each shows sender, subject, and received time
- **AND** unread emails are visually distinguished

#### Scenario: Empty inbox
- **GIVEN** an address with no emails
- **WHEN** the user views the inbox
- **THEN** an empty state message is displayed
- **AND** explains that emails will appear when received

### Requirement: View Email Content

The system SHALL allow users to view the full content of an email.

#### Scenario: View plain text email
- **GIVEN** an email with plain text content
- **WHEN** the user clicks on the email
- **THEN** the full text content is displayed
- **AND** the email is marked as read

#### Scenario: View HTML email
- **GIVEN** an email with HTML content
- **WHEN** the user views the email
- **THEN** the HTML is rendered in a sandboxed iframe
- **AND** external resources are blocked for security

#### Scenario: View email metadata
- **GIVEN** a user viewing an email
- **THEN** they can see: sender address, sender name, subject, received timestamp

### Requirement: Mark Email as Read/Unread

The system SHALL track and allow toggling of read status.

#### Scenario: Auto-mark as read
- **GIVEN** an unread email
- **WHEN** the user opens/views it
- **THEN** it is automatically marked as read

#### Scenario: Toggle read status
- **GIVEN** a read email
- **WHEN** the user clicks "Mark as unread"
- **THEN** the email status changes to unread

### Requirement: Delete Email

The system SHALL allow users to delete individual emails.

#### Scenario: Delete single email
- **GIVEN** an email in the inbox
- **WHEN** the user clicks delete
- **THEN** the email is permanently removed
- **AND** a success toast is displayed

#### Scenario: Bulk delete emails
- **GIVEN** multiple emails selected
- **WHEN** the user clicks "Delete Selected"
- **THEN** all selected emails are deleted

### Requirement: Real-time Email Updates

The system SHALL poll for new emails and update the inbox automatically.

#### Scenario: New email arrives
- **GIVEN** a user viewing their inbox
- **WHEN** a new email is received
- **THEN** the inbox updates within 10-30 seconds
- **AND** an unread count badge is updated
- **AND** optionally a toast notification is shown

#### Scenario: Polling indicator
- **GIVEN** a user viewing the inbox
- **THEN** a visual indicator shows the polling status/countdown

### Requirement: Download Attachments

The system SHALL allow users to download email attachments.

#### Scenario: Download attachment
- **GIVEN** an email with attachments
- **WHEN** the user clicks on an attachment
- **THEN** the file is downloaded to their device

#### Scenario: View attachment metadata
- **GIVEN** an email with attachments
- **WHEN** viewing the email
- **THEN** attachment filename, type, and size are displayed

## Technical Notes

- Polling interval: Configurable, default 15 seconds
- HTML rendering: sandboxed iframe with `sandbox="allow-same-origin"`
- Attachment storage: Local filesystem or cloud storage
- Max attachment size: 10MB per file

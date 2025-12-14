# Temporary Addresses

## Overview

Management of temporary email addresses that users can create to receive emails.

## Requirements

### Requirement: Create Random Address

The system SHALL allow authenticated users to generate random temporary email addresses.

#### Scenario: Generate random address
- **GIVEN** an authenticated user on the dashboard
- **WHEN** they click "Generate New Address"
- **THEN** a new random address is created (e.g., `x7k2m9@domail.com`)
- **AND** it appears in their address list
- **AND** it is immediately ready to receive emails

#### Scenario: Random address uniqueness
- **GIVEN** the system generates a random address
- **WHEN** the generated string already exists
- **THEN** the system generates a new unique string
- **AND** ensures no duplicate addresses exist

### Requirement: Create Custom Address

The system SHALL allow authenticated users to create addresses with custom prefixes.

#### Scenario: Create custom address successfully
- **GIVEN** an authenticated user
- **WHEN** they submit a custom prefix "mytest"
- **THEN** an address `mytest@domail.com` is created
- **AND** it appears in their address list

#### Scenario: Custom address already taken
- **GIVEN** a user attempts to create a custom address
- **WHEN** the prefix is already in use
- **THEN** an error message is displayed: "Address already taken"
- **AND** no address is created

#### Scenario: Invalid custom prefix
- **GIVEN** a user attempts to create a custom address
- **WHEN** the prefix contains invalid characters (non-alphanumeric)
- **THEN** an error message is displayed: "Only letters, numbers, and hyphens allowed"

### Requirement: List User Addresses

The system SHALL display all temporary addresses belonging to the authenticated user.

#### Scenario: View address list
- **GIVEN** an authenticated user with 3 temp addresses
- **WHEN** they view the dashboard
- **THEN** all 3 addresses are displayed
- **AND** each shows unread email count

#### Scenario: Empty address list
- **GIVEN** a new user with no addresses
- **WHEN** they view the dashboard
- **THEN** a prompt to create their first address is shown

### Requirement: Delete Address

The system SHALL allow users to delete their temporary addresses.

#### Scenario: Delete address with confirmation
- **GIVEN** a user with a temp address
- **WHEN** they click delete and confirm
- **THEN** the address is permanently removed
- **AND** all associated emails are deleted

#### Scenario: Cancel address deletion
- **GIVEN** a user clicks delete on an address
- **WHEN** they cancel the confirmation dialog
- **THEN** the address is not deleted

### Requirement: Copy Address to Clipboard

The system SHALL allow users to copy an address to clipboard with one click.

#### Scenario: Copy address
- **GIVEN** a user viewing an address
- **WHEN** they click the copy button
- **THEN** the address is copied to clipboard
- **AND** a success toast is displayed

## Technical Notes

- Address format: `[prefix]@[domain]`
- Prefix constraints: 3-20 alphanumeric characters plus hyphens
- Random prefix: 6 alphanumeric characters
- Domain: Configurable via `DOMAIL_DOMAIN` environment variable

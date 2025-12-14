# UI Design Guidelines

## Overview

Dark-themed, modern, and responsive design inspired by contemporary SaaS applications. Focus on simplicity, accessibility, and a clean developer-oriented aesthetic.

## Design System

### Color Palette

```css
:root {
  /* Background */
  --background: 0 0% 3.9%;           /* Near black */
  --background-secondary: 0 0% 7%;    /* Slightly lighter */
  
  /* Foreground */
  --foreground: 0 0% 98%;             /* Off-white */
  --foreground-muted: 0 0% 63.9%;     /* Gray text */
  
  /* Primary */
  --primary: 0 0% 98%;                /* White buttons */
  --primary-foreground: 0 0% 9%;      /* Dark text on primary */
  
  /* Accent */
  --accent: 210 100% 50%;             /* Blue accent */
  --accent-foreground: 0 0% 98%;
  
  /* Destructive */
  --destructive: 0 84.2% 60.2%;       /* Red for errors/delete */
  
  /* Border */
  --border: 0 0% 14.9%;               /* Subtle borders */
  
  /* Card */
  --card: 0 0% 6%;                    /* Card backgrounds */
  --card-foreground: 0 0% 98%;
  
  /* Muted */
  --muted: 0 0% 14.9%;
  --muted-foreground: 0 0% 63.9%;
}
```

### Typography

- **Primary Font**: `Inter` (system fallback: sans-serif)
- **Monospace Font**: `JetBrains Mono` or `Fira Code` (for email addresses)
- **Heading Sizes**:
  - H1: 3rem (48px) - Landing hero
  - H2: 2rem (32px) - Section headings
  - H3: 1.5rem (24px) - Card titles
  - Body: 1rem (16px)
  - Small: 0.875rem (14px)

### Spacing Scale

```
4px, 8px, 12px, 16px, 24px, 32px, 48px, 64px, 96px
```

### Border Radius

- Small: 4px (buttons, inputs)
- Medium: 8px (cards)
- Large: 12px (modals)
- Full: 9999px (pills, avatars)

## Component Guidelines

### Buttons

```
Primary:   bg-white text-black hover:bg-gray-200
Secondary: bg-transparent border border-gray-700 hover:bg-gray-800
Ghost:     bg-transparent hover:bg-gray-800
Danger:    bg-red-600 hover:bg-red-700
```

**States**: Loading spinner replaces text, disabled at 50% opacity

### Cards

- Background: `var(--card)`
- Border: 1px solid `var(--border)`
- Padding: 24px
- Hover: Slight border color change or shadow

### Forms

- Input height: 40px
- Border: 1px solid `var(--border)`
- Focus: Ring with accent color
- Error: Red border + error message below
- Labels: Above input, muted color

### Navigation

- Desktop: Horizontal navbar, sticky top
- Mobile: Hamburger menu with slide-out drawer
- Active state: Underline or background highlight

### Toast Notifications

- Position: Bottom-right
- Duration: Success 3s, Error 5s
- Style: Card with colored left border

## Page Layouts

### Landing Page

```
┌──────────────────────────────────────────────────────┐
│  [Logo]                      [Login] [Get Started]   │  <- Navbar
├──────────────────────────────────────────────────────┤
│                                                      │
│          Disposable Email,                           │
│          Without the Hassle                          │  <- Hero
│                                                      │
│     [Get Started Free]    [Learn More]               │
│                                                      │
├──────────────────────────────────────────────────────┤
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐     │
│  │ Icon   │  │ Icon   │  │ Icon   │  │ Icon   │     │  <- Features
│  │Feature1│  │Feature2│  │Feature3│  │Feature4│     │
│  └────────┘  └────────┘  └────────┘  └────────┘     │
├──────────────────────────────────────────────────────┤
│                       Footer                         │
└──────────────────────────────────────────────────────┘
```

### Dashboard

```
┌──────────────────────────────────────────────────────┐
│  [Logo]        [Dashboard]         [Account Menu ▼]  │  <- Navbar
├────────────────┬─────────────────────────────────────┤
│                │                                     │
│  Addresses     │         Inbox                       │
│  ───────────   │  ─────────────────────────────────  │
│  + New Address │                                     │
│                │  ┌─────────────────────────────────┐│
│  ┌───────────┐ │  │ From: sender@example.com       ││
│  │ abc@...   │◄│  │ Subject: Welcome!              ││  <- Email List
│  │ 3 unread  │ │  │ 10:30 AM                       ││
│  └───────────┘ │  └─────────────────────────────────┘│
│  ┌───────────┐ │  ┌─────────────────────────────────┐│
│  │ xyz@...   │ │  │ From: noreply@service.com      ││
│  │ 0 unread  │ │  │ Subject: Verify your email     ││
│  └───────────┘ │  │ 9:45 AM                        ││
│                │  └─────────────────────────────────┘│
│                │                                     │
└────────────────┴─────────────────────────────────────┘
```

### Email Viewer

```
┌──────────────────────────────────────────────────────┐
│  [← Back to Inbox]                        [Delete]   │
├──────────────────────────────────────────────────────┤
│                                                      │
│  Subject: Welcome to Our Service!                    │
│  ─────────────────────────────────────────────────── │
│  From: noreply@service.com                           │
│  To: abc123@domail.com                               │
│  Date: Dec 14, 2025 at 10:30 AM                      │
│                                                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│  ┌────────────────────────────────────────────────┐  │
│  │                                                │  │
│  │         (Email Content - HTML/Text)            │  │  <- Sandboxed
│  │                                                │  │
│  │                                                │  │
│  └────────────────────────────────────────────────┘  │
│                                                      │
├──────────────────────────────────────────────────────┤
│  Attachments:                                        │
│  📎 document.pdf (245 KB) [Download]                 │
└──────────────────────────────────────────────────────┘
```

## Responsive Breakpoints

| Breakpoint | Width    | Layout Changes |
|------------|----------|----------------|
| Mobile     | < 640px  | Single column, bottom nav option |
| Tablet     | 640-1024px | Two columns, collapsible sidebar |
| Desktop    | > 1024px | Full multi-column layout |

## Animation Guidelines

- **Duration**: 150-300ms for micro-interactions
- **Easing**: `ease-out` for enters, `ease-in` for exits
- **Reduced Motion**: Respect `prefers-reduced-motion`
- **Loading**: Skeleton screens preferred over spinners for content

## Accessibility

- **Contrast**: Minimum 4.5:1 for normal text, 3:1 for large text
- **Focus Rings**: Visible focus indicators on all interactive elements
- **Touch Targets**: Minimum 44x44px on mobile
- **Screen Readers**: Proper ARIA labels, semantic HTML
- **Keyboard Nav**: Full keyboard accessibility

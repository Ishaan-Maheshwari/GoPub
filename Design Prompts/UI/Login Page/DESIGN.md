

# 1️⃣ LOGIN / ROLE GATE PAGE DESIGN

**Purpose:** Secure access for administrators, curriculum teams, reviewers  
**Tone:** Formal, structured, trustworthy  
**Viewport:** Desktop-first (1440px)  
**Accessibility:** WCAG AA compliant

---

## Overall Layout Structure (1440px)

**Background:**

- Full viewport height

- Soft neutral gray: `#F3F4F6`

- No gradients

- No patterns

- No illustrations

Use a centered container aligned to the 12-column grid.

---

## Centered Login Card

**Card Width:** 420–480px  
**Surface:** White `#FFFFFF`  
**Border:** 1px solid `#E5E7EB`  
**Radius:** 4px (subtle, not rounded playful)  
**Shadow:** Very soft elevation  
`0 1px 2px rgba(0,0,0,0.05)`

Feels like a document panel, not a product card.

---

## Top Section: Institutional Identity

Inside the card, top-aligned, centered.

### Logo

- Monochrome or muted institutional logo

- 32–40px height

- No color splashes

### Organization Name

Typography:

- Inter / Source Sans / Noto Sans

- 18px

- 600 weight

- Color: `#111827`

Example:

> Springfield School District  
> Curriculum Publishing Platform

---

## Divider

Thin line:  
`1px solid #E5E7EB`  
Spacing: 24px vertical padding above and below

---

## Login Form Section

### Field Labels

- 14px

- 500 weight

- Color: `#374151`

- Positioned above input fields (never placeholder-only)

---

### Email Field

Input style:

- Height: 40px

- Border: 1px solid `#D1D5DB`

- Radius: 4px

- Padding: 0 12px

- Background: `#FFFFFF`

- Font size: 14px

- Text color: `#111827`

Focus state:

- Border: `#2563EB`

- 2px focus ring (accessible outline)

Error state:

- Border: `#DC2626`

- Error text below in 13px red `#B91C1C`

---

### Password Field

Same styling as email.

Include:

- Right-aligned subtle “Show” toggle (text button style)

- 13px

- Color: `#6B7280`

---

## Role-Aware Messaging Block

Below password, above submit.

This is subtle but important for institutional context.

Small informational block:

- Background: `#F9FAFB`

- Border: 1px solid `#E5E7EB`

- Padding: 12px

- Font: 13px

- Color: `#4B5563`

Example dynamic copy:

**If Admin:**

> You are signing in as an Administrator. You will have access to organizational settings and user management.

**If Content Creator:**

> You are signing in as a Content Creator. You can create and edit curriculum content.

**If Reviewer:**

> You are signing in as a Reviewer. You can review and approve submitted content.

No icons. No illustrations. Pure text clarity.

Role detection can be:

- Auto-detected by email domain

- Or shown after email entry

- Or based on subdomain (admin.school.edu)

---

## Primary Button

**Label:** “Sign In”

Style:

- Height: 40px

- Full width

- Background: `#1F2937` (dark neutral)

- Text: White

- 14px, 600 weight

- Radius: 4px

Hover:

- Slight darkening (`#111827`)

- No animation

Disabled:

- Background: `#E5E7EB`

- Text: `#9CA3AF`

---

## Secondary Links

Below button, centered:

- “Forgot password?”

- 13px

- Color: `#374151`

- Underline on hover only

No “Sign up” (this is institutional software, not open registration).

---

## Security / Data Notice (Subtle Footer Text)

Outside the card, bottom center of viewport:

- 12px

- Color: `#6B7280`

- Center aligned

Example:

> All data is stored within institutional infrastructure and governed by district policies.

This reinforces trust and compliance.  
No cloud marketing tone. No buzzwords.

---

## Spacing System

Use 8px baseline grid.

Inside card:

- 32px padding on all sides

- 24px vertical spacing between sections

- 16px between fields

- 8px between field and error text

Generous whitespace = seriousness.

---

## Accessibility Notes (WCAG AA)

- Contrast ratios > 4.5:1

- Clear focus outlines (never remove)

- Labels always visible

- Error messages programmatically associated

- Button accessible via Enter key

- Tab order logical

- ARIA role="alert" for error messages

---

## Visual Summary (Mental Picture)

You open the page:

Soft gray background.  
Centered white panel.  
Logo.  
Clear institutional title.  
Two clean form fields.  
A calm, text-only role explanation.  
A strong neutral “Sign In” button.  
Quiet compliance message at bottom.

It feels like:

- A government portal

- A district LMS

- Something serious and policy-bound

Not:

- A startup

- A creative SaaS

- A playful edtech app

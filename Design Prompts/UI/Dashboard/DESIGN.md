# 2️⃣ DASHBOARD PAGE DESIGN

**Purpose:**  
High-level overview of curriculum content across hierarchy  
Operational visibility (status, workload, review queue)  
Quick navigation into structured content tree

**Tone:** Institutional. Structured. Calm.

Desktop-first: 1440px  
12-column grid

---

# Global Layout (Persistent Shell)

### 1. Fixed Top Bar (64px height)

Background: White  
Bottom border: `1px solid #E5E7EB`  
No shadow

### Left:

Platform name (small, not branding-heavy)

> Curriculum Publishing Platform  
> 14px / 500 weight / `#374151`

### Center:

Context breadcrumb (important)

Example:

> Organization / Academic Year 2026–27

13px / `#6B7280`

### Right:

- Search field (global search across content)

- Notifications (text-only bell icon, muted)

- User dropdown (Name + Role)

Example:

> Ishaan Kumar  
> Administrator

(14px name / 12px role in muted gray)

---

### 2. Persistent Left Sidebar (280px width)

Background: `#F9FAFB`  
Right border: `1px solid #E5E7EB`

All text-based. No decorative icons required.

Navigation items (14px, 500 weight):

- Dashboard

- Curriculum Structure

- Content Library

- Review Queue

- Published Content

- Users

- Reports

- Settings

Active state:

- Background: `#E5E7EB`

- Left border: 3px solid `#111827`

Hover:

- Slight gray background

- No animations

This sidebar remains consistent across entire app.

---

# Main Dashboard Content Area

Width: 1440px minus sidebar  
Padding: 32px

Grid: 12 columns

We divide dashboard into 3 vertical zones:

---

# SECTION 1: Page Header

Top-left of main content.

Title:

> Dashboard  
> 24px / 600 weight / `#111827`

Below it:

> Overview of curriculum content and publishing activity  
> 14px / `#6B7280`

Spacing: 24px below header.

---

# SECTION 2: Status Overview (Row of Metrics Cards)

12-column grid split into 4 equal cards (3 columns each).

These are operational metrics. Not decorative KPI blocks.

### Card Structure

White surface  
1px border `#E5E7EB`  
Padding: 20px  
No heavy shadows

Inside:

Label (13px, uppercase optional):

> Draft Content

Count:  
Large number  
28px / 600 weight  
Color based on status:

- Draft → `#6B7280` (gray)

- In Review → `#D97706` (amber)

- Published → `#15803D` (green)

- Errors / Rejected → `#B91C1C` (red)

Under number:  
Small descriptor:

> Across all grades

Cards:

1. Draft

2. In Review

3. Published

4. Errors / Revisions Required

No charts here. Just counts. Clarity > visual noise.

---

# SECTION 3: Curriculum Structure Snapshot

Title:

> Curriculum Structure

Below that: structured table (most important piece)

This is not a card grid.  
This is a **structured data table.**

---

## Hierarchy Table (Core Element)

Full width (12 columns)

Table header:  
Background: `#F3F4F6`  
Text: 13px / 600 / `#374151`

Columns:

| Medium | Course | Grade | Modules | Lessons | Draft | Review | Published |

Rows represent top-level grouping (e.g., Medium + Course + Grade)

Example row:

| English | CBSE | Grade 5 | 12 | 84 | 10 | 4 | 70 |

Status columns use subtle status badges.

---

### Status Badge Design

Small pill  
Height: 22px  
Padding: 0 8px  
Font: 12px / 500

Draft:

- Background: `#F3F4F6`

- Text: `#6B7280`

Review:

- Background: `#FEF3C7`

- Text: `#92400E`

Published:

- Background: `#DCFCE7`

- Text: `#166534`

Error:

- Background: `#FEE2E2`

- Text: `#991B1B`

No bright saturation.

---

# SECTION 4: Review Queue Preview

Below structure table.

Title:

> Pending Review

Right-aligned link:

> View All

Table (simplified):

| Lesson Title | Grade | Submitted By | Date | Status |

Status = amber badge.

Clicking row → opens detail page.

---

# SECTION 5: Activity Log (Optional Lower Section)

Minimal audit log.

| Timestamp | Action | User | Entity |

Small font, 13px.  
Monospace optional for timestamps.

---

# Interaction Design Principles

No animated counters  
No hover cards  
No floating buttons  
No gamified stats  
No celebration banners

This is institutional software.

---

# Spacing & Rhythm

- 32px outer padding

- 24px between major sections

- 16px between internal blocks

- 8px between labels and elements

White space communicates clarity.

---

# Accessibility Notes

- Tables must be keyboard navigable

- Sortable columns with aria-sort

- Status badges not color-only (include text)

- Clear focus states for rows

- Minimum 44px row height for accessibility

---

# Visual Feeling

When someone logs in:

They see:

- Status counts

- Structured table

- Pending work

- No distractions

It feels:

- Governed

- Organized

- Controlled

- Policy-compliant

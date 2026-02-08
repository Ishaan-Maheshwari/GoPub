# 4️⃣ LESSON EDITOR PAGE DESIGN

**Purpose:**  
Create and manage structured lesson content composed of Cards.

**Audience:**  
Content Creators, Reviewers, Administrators

**Design Principles:**

- Explicit save

- Structured content blocks (not freeform chaos)

- Clear status and version visibility

- Validation-first authoring

- Accessibility-first interface

Desktop: 1440px  
Persistent top bar + sidebar remain.

---

# OVERALL PAGE LAYOUT

We divide into:

1. Lesson Header Bar

2. Main Authoring Area (8 columns)

3. Context & Validation Panel (4 columns)

Grid: 12 columns  
Padding: 32px

---

# 1️⃣ LESSON HEADER BAR (Critical Area)

White surface  
1px border bottom  
Padding: 16px 32px

This is the control layer.

---

## Left Section

### Lesson Title (Editable Inline)

Font:  
20px / 600 / `#111827`

Below:  
Breadcrumb (non-clickable in edit mode)

Medium / Course / Grade / Module / Topic / SubTopic / Lesson  
13px / `#6B7280`

---

## Center Section

Status Badge

Draft / In Review / Published / Error

Large badge (28px height)

Example:

Draft:  
Background `#F3F4F6`  
Text `#6B7280`

---

## Right Section (Action Controls)

Buttons aligned right:

Secondary:

> Preview

Primary:

> Save Changes

If Draft:

> Submit for Review (Primary)

If Reviewer:

> Approve  
> Request Revisions

If Admin:

> Publish

Destructive:

> Archive Lesson

Buttons 40px height  
No rounded pills  
No icons required

Explicit confirmation modal required for:

- Publish

- Archive

---

# 2️⃣ MAIN AUTHORING AREA (8 Columns)

White surface  
1px border  
Padding: 24px

This is where Cards are created.

---

# SECTION A: Lesson Metadata (Collapsible)

Title:

> Lesson Information  
> 16px / 600

Fields:

- Lesson Code

- Estimated Duration

- Learning Objectives (textarea)

- Prerequisites

- Assessment Type (dropdown)

Two-column form layout.

Validation rules:

- Objectives required

- Duration must be numeric

- Code unique within SubTopic

Error:  
Red border + inline message

No auto-save.

---

# SECTION B: Cards Builder

Title:

> Lesson Cards  
> 16px / 600

Subtext:

> Each lesson is composed of structured instructional cards.

---

## Card List Structure

Each card displayed as a structured block:

White background  
Border `#E5E7EB`  
Padding: 16px  
Spacing: 16px between cards

No draggable animations.  
Reorder via explicit “Move Up / Move Down” controls.

---

## Card Header Row

Left:  
Card Type (dropdown)

Options:

- Explanation

- Example

- Activity

- Question

- Summary

- Assessment

Right:

- Move Up

- Move Down

- Duplicate

- Delete (red text)

Small utility text style.

---

## Card Content Area

Structured, not fully freeform.

If Explanation:

- Rich text area (basic formatting only)
  
  - Bold
  
  - Italic
  
  - Bullet list
  
  - Numbered list

- No colors

- No font size changes

- No embedded styling freedom

If Question:  
Fields:

- Question text

- Answer type (MCQ / Short / Descriptive)

- Marks

- Difficulty level

If MCQ:  
Structured options table:

| Option | Correct | Explanation |

Checkbox for correct answer.

No inline chaos.

---

## Add New Card Button

Below cards:

Secondary button:

> Add Card

Opens structured modal:

Select card type first → then insert.

---

# CARD VALIDATION STATES

Each card shows validation strip at top if error exists:

Red border highlight  
Message:

> This card contains incomplete required fields.

Lesson cannot move to Review unless all cards valid.

---

# 3️⃣ CONTEXT & VALIDATION PANEL (Right – 4 Columns)

Background: `#F9FAFB`  
Border: 1px solid `#E5E7EB`  
Padding: 20px

This panel remains visible while scrolling (sticky).

---

# A. Lesson Health Summary

Title:

> Validation Status

Checklist style:

✔ Objectives completed  
✔ At least 1 Explanation card  
✔ At least 1 Assessment card  
✖ Missing estimated duration

Green text for valid  
Red for missing

This creates structured discipline.

---

# B. Version History Snapshot

Latest version:

Version 1.4  
Last updated: Date  
Updated by: Name

Button:

> View Full History

---

# C. Publishing Requirements

If Draft:

Message:

> This lesson must pass review before publishing.

If Reviewer:

Checklist:

- Content completeness

- Alignment with curriculum

- Assessment validity

Structured approval.

---

# D. Accessibility Checklist

Auto-detected flags:

- Images missing alt text

- Tables missing headers

- Low contrast text (if editor allows formatting)

Accessibility is not optional. It is system enforced.

---

# PREVIEW MODE

When clicking Preview:

Switch to read-only layout that resembles student-facing device output.

No editing UI.  
No sidebar.  
Clean formatted lesson display.

This is critical for institutional trust.

---

# MODALS

Use simple white modals.

Width: 480–640px  
1px border  
No blur-heavy overlays

For:

- Confirm Publish

- Confirm Archive

- Add Card

- Delete Card

---

# SAVE BEHAVIOR

No auto-save.

If user attempts to leave:

Modal:

> You have unsaved changes.  
> Save before leaving?

Buttons:

- Save and Continue

- Discard

- Cancel

---

# KEY UX DISCIPLINE

No drag-and-drop  
No animated reordering  
No floating toolbars  
No emoji feedback  
No success confetti

Just:

- Structured workflow

- Controlled publishing

- Clear versioning

- Explicit validation

---

# ACCESSIBILITY REQUIREMENTS

- Keyboard navigable editor

- Proper form labeling

- Focus states visible

- Error messages ARIA linked

- Tab sequence logical

- Buttons minimum 44px clickable area

---

# VISUAL IMPRESSION

When an educator uses this:

They feel:

- Guided

- Structured

- Academically safe

- Supported by policy

- Clear about publishing readiness

Not:

- Overwhelmed

- Creative-tool chaotic

- Like they’re blogging

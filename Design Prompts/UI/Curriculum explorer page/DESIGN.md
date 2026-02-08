

# 3️⃣ CURRICULUM STRUCTURE PAGE DESIGN

**Purpose:**  
Manage and navigate the full academic hierarchy:

> Medium → Course → Grade → Module → Topic → SubTopic → Lesson → Card

This is not a file explorer.  
This is an institutional content registry.

Desktop-first: 1440px  
Persistent top bar + sidebar remain.

---

# PAGE LAYOUT OVERVIEW

We divide the page into three primary regions:

1. Page Header + Context Controls

2. Hierarchical Navigation Panel (Left Content Pane)

3. Detail & Editor Panel (Right Content Pane)

Use the 12-column grid:

- Left Pane: 4 columns

- Right Pane: 8 columns

Spacing: 32px page padding.

---

# 1️⃣ PAGE HEADER

Top of main content area.

### Title

> Curriculum Structure  
> 24px / 600 / `#111827`

Subtext:

> Manage hierarchical academic content across mediums and grades  
> 14px / `#6B7280`

Spacing below: 24px

---

## Context Filters Row (Critical)

Full width horizontal row.

White surface  
1px border  
Padding: 16px

Contains dropdown selectors:

- Academic Year

- Medium

- Course

- Grade

Each dropdown:

Label:  
12px / 500 / `#6B7280`

Field:  
40px height  
White background  
1px border `#D1D5DB`

This filter row scopes the entire tree.

No animated transitions.  
Reloading state shows subtle loading bar under header.

---

# 2️⃣ HIERARCHICAL NAVIGATION PANEL (LEFT – 4 Columns)

This is the structural tree.

Background: White  
Border: 1px solid `#E5E7EB`  
Height: Full available vertical space  
Scrollable

Title at top:

> Structure Tree  
> 14px / 600

Divider line below.

---

## Tree Design Philosophy

Not playful.  
Not collapsible arrows with fancy animations.

Use structured indentation.

Each level:

- 14px font

- 40px row height

- Clear indentation (16px per level)

- Expand/collapse chevron (minimal)

Hierarchy visual example:

Medium  
Course  
Grade  
Module  
Topic  
SubTopic  
Lesson  
Card

Indent guide:  
Use faint vertical connector lines (`#E5E7EB`) to visually show nesting.

---

## Node Row Structure

Each row contains:

Left:

- Chevron (if expandable)

- Name

Right:

- Status badge (if applicable)

- 3-dot menu (context actions)

Hover state:

- Background: `#F3F4F6`

Selected state:

- Background: `#E5E7EB`

- Left border: 3px solid `#111827`

---

## Node Status Indicators

Lessons and Cards display status:

Draft  
Review  
Published  
Error

Badges as defined previously.

---

## Context Menu (3-dot)

Opens minimal vertical menu:

- Add Child

- Rename

- Duplicate

- Archive

- Delete (Destructive, red text)

No icons required.

---

# 3️⃣ DETAIL PANEL (RIGHT – 8 Columns)

This area updates when a node is selected.

White surface  
1px border  
Padding: 24px

---

# A. HEADER AREA (Inside Detail Panel)

Top row:

Left:  
Node Title  
20px / 600

Below:  
Hierarchy breadcrumb:

Medium / Course / Grade / Module / Topic / SubTopic / Lesson  
13px / `#6B7280`

Right side actions:

Primary Button:

> Add Sub-Level

Secondary:

> Edit

Destructive (if allowed):

> Archive

Buttons:  
40px height  
4px radius  
Primary: Dark neutral background  
Secondary: White with border  
Destructive: Red text on white, red border

---

# B. METADATA SECTION

Structured two-column layout.

Section Title:

> Metadata  
> 16px / 600

Divider line.

Fields:

| Field        | Type      |
| ------------ | --------- |
| Code         | Text      |
| Description  | Textarea  |
| Created By   | Read-only |
| Last Updated | Read-only |
| Status       | Dropdown  |
| Version      | Read-only |

Label:  
13px / 500 / `#374151`

Field spacing:  
16px vertical.

Validation states:

- Error: red border + inline message

- Success: subtle green outline

- Required fields clearly marked

---

# C. CHILD ENTITIES TABLE

If viewing Module → show Topics  
If viewing Topic → show SubTopics  
If viewing Lesson → show Cards

Title:

> SubTopics (12)

Table:

Columns:

| Name | Code | Lessons | Draft | Review | Published | Last Updated | Actions |

Header background: `#F3F4F6`

Row height: 48px

Sorting:  
Clickable headers  
Clear sort indicators

Row click:  
Opens deeper level in same panel.

---

# D. BULK OPERATIONS (Important for Institutions)

Above table:

Checkbox column for rows.

Bulk actions appear when rows selected:

- Bulk Publish

- Bulk Move

- Bulk Archive

- Export CSV

Bulk bar:  
Light gray background  
Appears above table  
No floating overlays.

---

# E. VERSION HISTORY PANEL (Expandable Section)

Below child table.

Collapsed by default.

Title:

> Version History

When expanded:  
Table:

| Version | Date | Author | Change Summary | Status |

Allows:

- Restore previous version (Admin only)

No timeline graphics. Just structured log.

---

# PERMISSIONS MODEL VISUALLY

If user role = Reviewer:

- Cannot edit metadata

- Cannot delete

- Can change status only

If Content Creator:

- Can edit draft

- Cannot publish directly

If Admin:

- Full control

UI reflects disabled states clearly:  
Disabled button:  
Background `#F3F4F6`  
Text `#9CA3AF`  
Cursor not-allowed

---

# SEARCH & FILTER (Inside Tree Panel)

At top of tree:

Search field:  
"Search structure..."

Filters nodes dynamically.

No fuzzy animation. Immediate filter.

---

# KEY UX PRINCIPLES HERE

- No drag-and-drop (too consumer-like)

- Explicit Add buttons instead

- Clear versioning

- Explicit status control

- No auto-save (explicit Save button)

This is institutional software.  
Users expect control and confirmation.

---

# EMPTY STATES

If no Modules exist:

Centered inside panel:

Title:

> No Modules Created

Text:

> Begin by adding a module to structure this grade’s curriculum.

Button:

> Add Module

No illustrations.

---

# ERROR STATES

If hierarchy inconsistency detected:

Red bordered alert at top of detail panel:

> Structural Conflict Detected  
> This lesson is not linked to an active topic.

Clear corrective action button.

---

# PERFORMANCE CONSIDERATIONS

- Lazy load deeper levels

- Avoid loading entire 8-level tree at once

- Maintain expand state on refresh

---

# VISUAL IMPRESSION

When an academic coordinator uses this:

They feel:

- In control

- Aware of content health

- Structured

- Confident about publishing governance

Not overwhelmed.  
Not entertained.  
Not distracted.

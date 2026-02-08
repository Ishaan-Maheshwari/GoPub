# 5️⃣ REVIEW & APPROVAL WORKFLOW PAGE DESIGN

**Purpose:**  
Provide structured oversight of submitted lessons before publication.

**Primary Users:**  
Reviewers  
Administrators

**Tone:**  
Governance-first. Calm. Procedural.

Desktop 1440px  
Persistent sidebar + top bar remain.

---

# PAGE LAYOUT STRUCTURE

Main Content Area:  
12-column grid  
32px padding

Sections:

1. Page Header

2. Workflow Filters

3. Review Queue Table (Primary Section)

4. Review Detail Panel (Split View when opened)

5. Audit Log

---

# 1️⃣ PAGE HEADER

Title:

> Review & Approval  
> 24px / 600 / `#111827`

Subtext:

> Review submitted lessons and manage publishing decisions  
> 14px / `#6B7280`

Right-aligned summary metrics:

- Pending Reviews

- Revisions Requested

- Approved Today

Small neutral text blocks, not KPI cards.

---

# 2️⃣ WORKFLOW FILTER BAR

White surface  
1px border  
Padding: 16px

Contains:

- Academic Year (dropdown)

- Medium

- Grade

- Subject / Course

- Status filter (Draft / In Review / Revision Requested)

- Date Range

- Search (Lesson title or code)

Clear filters button on right.

No advanced animations.

---

# 3️⃣ REVIEW QUEUE TABLE (Primary Area)

Full width (12 columns)

White surface  
1px border  
Header background: `#F3F4F6`

Columns:

| Lesson Title | Code | Grade | Submitted By | Submitted On | Version | Status | Priority | Actions |

Row height: 52px

Status badges:

Draft – Gray  
In Review – Amber  
Revision Requested – Red  
Approved – Green

Priority column:  
Text only:  
High / Standard / Low

High = subtle red text (not bright)

---

## Row Behavior

Clicking a row opens **split-view review panel** (no page navigation).

Selected row background: `#E5E7EB`

---

# 4️⃣ SPLIT VIEW REVIEW PANEL

When a lesson is selected:

Screen becomes 2-pane:

Left (7 columns): Lesson Preview  
Right (5 columns): Review Controls & Commentary

No modal. This is a working workspace.

---

# LEFT SIDE: READ-ONLY LESSON PREVIEW

Structured display exactly as students would see it.

Sections:

- Lesson Info

- Cards displayed in order

- Assessment details

No editing controls visible.

Sticky top mini header inside preview:

Lesson Title  
Version  
Author

---

# RIGHT SIDE: REVIEW CONTROL PANEL

White surface  
Left border: 1px solid `#E5E7EB`  
Padding: 24px

---

## A. Review Summary

Title:

> Review Checklist  
> 16px / 600

Checklist (manual review):

☐ Learning objectives clearly defined  
☐ Content aligns with grade standards  
☐ Assessment valid and complete  
☐ No structural errors  
☐ Accessibility compliant

Reviewer must check all to enable approval.

---

## B. Structured Feedback Section

Title:

> Reviewer Comments

Textarea:  
Minimum 6 lines  
Required if requesting revisions

Below:  
Feedback Category dropdown:

- Content Accuracy

- Pedagogical Clarity

- Structural Issue

- Accessibility

- Assessment Quality

This forces structured review.

---

## C. Inline Card Comments (Optional Advanced Feature)

Reviewer can select a card and attach comment:

Small indicator appears on card header in preview.

This creates academic traceability.

---

## D. Decision Controls (Bottom Section)

Primary Decision Buttons:

If Reviewer:

Secondary:

> Request Revisions (red border)

Primary:

> Approve (green border)

If Admin:

Primary:

> Publish Lesson

All actions open confirmation modal.

---

# DECISION CONFIRMATION MODAL

Example for approval:

Title:

> Confirm Approval

Body:  
You are approving Version 1.4 of this lesson.  
This action will mark it as approved and make it eligible for publishing.

Checkbox:  
☐ I confirm that this lesson meets curriculum standards.

Buttons:  
Approve (Primary)  
Cancel

No animations. Clear responsibility.

---

# 5️⃣ AUDIT TRAIL PANEL (Below Table)

Expandable section:

Title:

> Review Activity Log

Table:

| Date | User | Action | Version | Notes |

Example entries:

- 08 Feb 2026 | Reviewer | Requested Revisions | v1.3 | Assessment incomplete

- 09 Feb 2026 | Author | Resubmitted | v1.4 | Updated MCQs

Monospace for timestamps optional.

Immutable log. Cannot edit.

---

# STATUS FLOW MODEL (System Logic Reflected in UI)

Draft  
→ Submitted for Review  
→ In Review  
→ Revision Requested (back to Draft state)  
→ Approved  
→ Published

UI must visually reflect state clearly in header.

When In Review:  
Yellow top strip inside preview:

> This lesson is currently under review.

When Revision Requested:  
Red strip:

> Revisions required before approval.

---

# PERMISSION BEHAVIOR

Content Creator:

- Can see review feedback

- Cannot edit when In Review unless revisions requested

Reviewer:

- Cannot edit content

- Can comment + approve

Admin:

- Override capability

- Can publish directly

- Can reopen approved lesson

Disabled states clearly visible.

---

# BULK APPROVAL (Optional Institutional Feature)

Checkboxes in table  
Bulk actions:

- Approve Selected

- Assign Reviewer

- Set Priority

Bulk approval requires confirmation.

---

# PERFORMANCE + ENTERPRISE NOTES

- Version comparison feature (side-by-side diff)

- Comment history preserved per version

- Approval digitally signed with user ID

---

# ACCESSIBILITY COMPLIANCE

- Table keyboard navigable

- Review checklist accessible

- Comment textareas labeled

- Color not sole indicator of status

- Confirmation modals keyboard accessible

---

# VISUAL FEELING

When a district academic reviewer uses this:

They feel:

- Accountable

- Supported by structured review

- Clear on what must be approved

- Confident that audit trail is preserved

It should feel like:

An academic publishing review system  
Not a startup task board  
Not a creative collaboration tool

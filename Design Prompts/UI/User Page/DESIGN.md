

# 8️⃣ USER & ROLE MANAGEMENT PAGE DESIGN

**Purpose:**  
Manage institutional users, assign roles, enforce permissions, and maintain audit traceability.

**Primary Users:**  
Administrators  
Super Administrators

Desktop-first  
Persistent top bar + sidebar remain.

---

# PAGE STRUCTURE

12-column grid  
32px padding

Sections:

1. Page Header

2. Role Overview Panel

3. Users Table

4. User Detail Drawer

5. Access Audit Log

---

# 1️⃣ PAGE HEADER

Title:

> User & Role Management  
> 24px / 600 / `#111827`

Subtext:

> Manage access permissions and institutional roles  
> 14px / `#6B7280`

Right-aligned buttons:

Primary:

> Add User

Secondary:

> Export User List

---

# 2️⃣ ROLE OVERVIEW PANEL

White surface  
1px border  
Padding: 20px  
Margin-bottom: 24px

Title:

> Role Definitions

Structured table:

| Role | Description | Core Permissions | Users Assigned |

---

Default Roles:

### Super Administrator

- Full system access

- Override validation

- Manage roles

- Access deployment console

### Administrator

- Manage users

- Approve & publish

- Export packages

- View audit logs

### Reviewer

- Review lessons

- Approve or request revisions

- Comment only (no editing)

### Content Creator

- Create & edit lessons

- Submit for review

- View own revisions

---

No custom role builder (unless explicitly needed).  
Institutional systems favor defined roles over ad-hoc roles.

---

# 3️⃣ USERS TABLE (Primary Section)

White surface  
1px border

Header background: `#F3F4F6`

Columns:

| Name | Email | Role | Department | Status | Last Active | MFA | Actions |

Row height: 52px

Status values:

Active  
Inactive  
Suspended

Status badge styling:

Active – Neutral dark text  
Inactive – Gray  
Suspended – Red

MFA column:  
Enabled / Disabled

---

## Filtering & Search

Above table:

- Search by Name or Email

- Filter by Role

- Filter by Status

- Filter by Department

Clear Filters button.

---

## Bulk Actions

Checkbox column.

When selected:

Bulk action bar appears:

- Activate

- Deactivate

- Assign Role

- Require Password Reset

- Delete (if allowed)

Bulk delete requires confirmation modal.

---

# 4️⃣ USER DETAIL DRAWER (Right Slide-In Panel)

When clicking a user row:

Right-side drawer (40% width).

White surface  
Left border: 1px solid `#E5E7EB`  
Scrollable

---

## A. Basic Information

Fields:

- Full Name

- Email (readonly)

- Employee ID (optional)

- Department

- Role (dropdown)

- Status (dropdown)

Role change triggers confirmation modal.

---

## B. Access Permissions Summary

Auto-generated section:

> This user can:

- Create and edit lessons

- Submit for review

- View audit history

Or:

> This user has full administrative privileges.

No manual granular permission toggles unless system supports RBAC at finer level.

---

## C. Security Controls

Fields:

- Force Password Reset (button)

- Require MFA (toggle)

- Reset MFA (button)

- Account Lock Status

If account locked:

Red warning strip:

> This account is temporarily locked due to multiple failed login attempts.

Unlock button visible (Admin only).

---

## D. Activity Snapshot

Small table:

| Date | Action | Entity |

Example:

07 Feb 2026 | Submitted Lesson | Grade 5 – Fractions  
06 Feb 2026 | Requested Revisions | Grade 6 – Algebra

---

# 5️⃣ ADD USER MODAL

Width: 480–640px

Title:

> Add New User

Fields:

- Full Name

- Institutional Email (required)

- Department

- Role (dropdown)

- Temporary Password (auto-generated or manual)

- Require Password Reset on First Login (checkbox)

No public registration.

After creation:

Confirmation message:

> User account created. Credentials must be shared securely.

---

# 6️⃣ ROLE CHANGE CONFIRMATION MODAL

If upgrading to Administrator:

Title:

> Confirm Role Change

Body:  
You are granting administrative privileges to this user.  
This includes access to publishing and deployment functions.

Checkbox required:  
☐ I confirm this assignment.

---

# 7️⃣ ACCESS AUDIT LOG (Bottom Section)

Expandable panel:

Title:

> Access Control Activity

Table:

| Date | Administrator | Action | Target User | Details |

Example:

08 Feb 2026 | Admin A | Changed Role | John Smith | Reviewer → Administrator  
07 Feb 2026 | Super Admin | Suspended Account | Jane Doe | Policy Violation

Immutable.

Export log option.

---

# PERMISSION ENFORCEMENT UI BEHAVIOR

Content Creator:  
Cannot see Add User button.

Reviewer:  
Cannot see this page in sidebar.

Administrator:  
Can manage users but cannot modify Super Admin accounts.

Super Admin:  
Can manage all roles.

Restricted controls visually disabled, not hidden where appropriate.

---

# SECURITY PRINCIPLES REFLECTED IN UI

- Explicit confirmations

- Role clarity

- MFA visibility

- Account lock indicators

- No silent permission changes

- Audit trail visible

---

# ACCESSIBILITY REQUIREMENTS

- Table accessible by keyboard

- Modals screen-reader labeled

- Focus trap inside drawers

- High contrast status indicators

- Clear error feedback

---

# VISUAL FEELING

When a school IT coordinator opens this page:

They feel:

- Structured authority

- Clear access boundaries

- Confidence in role assignment

- Traceability of actions

- Policy compliance

It feels closer to:

A university ERP  
A district LMS control panel  
A government access console

Not:

A team collaboration app  
A startup admin screen  
A social workspace

Below is a **clean, one-to-one mapping** of  
**Use Cases → UI Pages → UI Components**  


---

# 1. Master UI Pages (final list)

We will **not** explode pages unnecessarily.  
Everything maps cleanly into **8 pages**.

```
P1. Login & Role Gate
P2. Dashboard
P3. Curriculum Explorer
P4. Lesson Builder
P5. Card & Audio Editor
P6. Review & Publish
P7. Device / SD Manager
P8. User Management
```

---

# 2. Use Case → Page Mapping (authoritative)

## 🔐 P1. Login & Role Gate

| Use Case              | Notes               |
| --------------------- | ------------------- |
| UC-27 Create User     | Admin only          |
| UC-28 Assign Roles    | Role-aware redirect |
| UC-29 Restrict Access | Enforced here       |

**UI elements**

- Email / Password

- Role badge

- Redirect logic (Creator ≠ Operator)

---

## 📊 P2. Dashboard

| Use Case                       | Purpose            |
| ------------------------------ | ------------------ |
| UC-14 Submit Lesson for Review | Visibility         |
| UC-17 Approve Lesson           | Reviewer shortcuts |
| UC-18 Create Publish Package   | Publisher overview |
| UC-23 Detect Device            | Operator alert     |
| UC-26 Track Deployment         | Admin visibility   |

**UI elements**

- Status tiles (Draft / Review / Published)

- Recent activity table

- Warnings panel

📌 *Dashboard never edits content.*

---

## 🌳 P3. Curriculum Explorer (MOST IMPORTANT)

| Use Case                       | Handled |
| ------------------------------ | ------- |
| UC-01 Create Medium            |         |
| UC-02 Create Course            |         |
| UC-03 Create Grade             |         |
| UC-04 Create Module            |         |
| UC-05 Create Topic/Subtopic    |         |
| UC-06 Create Lesson            |         |
| UC-09 Reuse Card               |         |
| UC-31 Export Curriculum Report |         |

**UI elements**

- Left tree: Medium → Lesson

- Right pane: Context actions

- Inline status badges

📌 This page **never touches audio**.

---

## 📘 P4. Lesson Builder

| Use Case                   | Handled |
| -------------------------- | ------- |
| UC-06 Create Lesson        |         |
| UC-07 Edit Lesson Metadata |         |
| UC-08 Assign Cards         |         |
| UC-14 Submit for Review    |         |
| UC-16 Reject & Rework      |         |

**UI elements**

- Tabs: Overview / Cards / Outcomes / Notes

- Lesson status bar

- Validation hints

📌 Lessons are *editable only in Draft*.

---

## 🃏 P5. Card & Audio Editor

| Use Case                  | Handled |
| ------------------------- | ------- |
| UC-10 Upload Audio Asset  |         |
| UC-11 Map Audio to Button |         |
| UC-12 Replace Audio       |         |
| UC-13 Preview Audio       |         |
| UC-32 Trace Audio Usage   |         |

**UI elements**

- Fixed 4-button slots

- Drag & drop upload

- Waveform preview

- Validation panel

⚠️ Button count is **locked** here.

---

## ✅ P6. Review & Publish

| Use Case                     | Handled |
| ---------------------------- | ------- |
| UC-15 Review Lesson          |         |
| UC-16 Reject Lesson          |         |
| UC-17 Approve Lesson         |         |
| UC-18 Create Publish Package |         |
| UC-19 Validate Package       |         |
| UC-20 Generate Package       |         |
| UC-21 Release Package        |         |
| UC-22 Deprecate Package      |         |

**UI elements**

- Review queue

- Issue tracker

- Publish wizard

- Version selector

📌 This page is **permission-heavy**.

---

## 💾 P7. Device / SD Card Manager

| Use Case                 | Handled |
| ------------------------ | ------- |
| UC-23 Detect Device / SD |         |
| UC-24 Flash Package      |         |
| UC-25 Verify Integrity   |         |
| UC-26 Track Deployment   |         |

**UI elements**

- Device info panel

- Package list

- Flash / Verify buttons

- Logs view

📌 Zero curriculum editing allowed here.

---

## 👤 P8. User Management

| Use Case           | Handled |
| ------------------ | ------- |
| UC-27 Create User  |         |
| UC-28 Assign Roles |         |
| UC-29 Scope Access |         |

**UI elements**

- User table

- Role dropdowns

- Scope selectors (Grade / Course)

---

# 3. Cross-cutting UI behaviors (important)

These apply to **all pages**:

### Status-based UI locking

| Status    | Editable? |
| --------- | --------- |
| Draft     | ✅ Yes     |
| Review    | ❌ No      |
| Approved  | ❌ No      |
| Published | ❌ No      |

---

### Role-based visibility

| Role      | Pages Visible |
| --------- | ------------- |
| Creator   | P2–P5         |
| Reviewer  | P2, P6        |
| Publisher | P2, P6        |
| Operator  | P2, P7        |
| Admin     | All           |

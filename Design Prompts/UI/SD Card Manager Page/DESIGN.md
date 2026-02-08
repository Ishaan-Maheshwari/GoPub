



# 7️⃣ DEVICE EXPORT / RFID PACKAGING INTERFACE DESIGN

**Purpose:**  
Compile approved lessons/cards into device-compatible packages and encode them to RFID-linked lesson cards.

**Primary Users:**  
Administrators  
Deployment Officers  
Technical Coordinators

**Tone:**  
Operational. Controlled. Technical. Reliable.

No marketing language.  
No playful metaphors.

---

# OVERALL LAYOUT

12-column grid  
32px page padding

Page divided into:

1. Header & Environment Context

2. Content Selection Panel

3. Package Configuration Panel

4. Validation & Compatibility Summary

5. Export & Encoding Console

6. Deployment History Log

---

# 1️⃣ PAGE HEADER

Title:

> Device Export & RFID Packaging  
> 24px / 600 / `#111827`

Subtext:

> Compile approved curriculum content for device deployment  
> 14px / `#6B7280`

Right-aligned environment indicator:

Environment: Production  
or  
Environment: Staging

Small neutral badge. No color drama.

---

# 2️⃣ CONTENT SELECTION PANEL

White surface  
1px border  
Padding: 24px

Title:

> Select Approved Content

Important system rule displayed:

> Only approved and published lessons are eligible for packaging.

---

## Hierarchical Selector

Structured selection tree (similar to Curriculum Page but read-only).

Checkbox-based selection:

Medium  
Course  
Grade  
Module  
Lesson (Approved Only)

Unapproved lessons:  
Disabled + gray text  
Tooltip:

> Lesson not approved for export

Top-right:  
Select All (within filter scope)

---

## Filter Row Above Tree

- Academic Year

- Medium

- Grade

- Publish Date Range

- Device Version Compatibility

Clear filters option.

---

# 3️⃣ PACKAGE CONFIGURATION PANEL

Below selection.

White surface  
1px border  
Padding: 24px

Title:

> Package Configuration

Two-column layout.

---

## A. Package Metadata

Fields:

- Package Name (required)

- Package Code (auto-generated)

- Device Model (dropdown)

- Firmware Version (dropdown)

- Language

- Target Deployment Batch (optional)

Validation:  
Device Model must match lesson compatibility.

---

## B. Encoding Parameters

Structured, technical.

Fields:

- Audio Compression Format (readonly if fixed)

- Bitrate (readonly or numeric)

- Max File Size per Card (displayed)

- Encoding Profile (Standard / Extended)

These fields reflect backend constraints.

No creative input allowed.

---

# 4️⃣ VALIDATION & COMPATIBILITY SUMMARY

Critical system-controlled section.

Gray panel with structured checklist.

Title:

> Compatibility & Integrity Validation

System-generated results:

✔ All selected lessons are approved  
✔ Audio format compatible  
✔ File sizes within device limit  
✔ No missing transcripts  
✖ 2 cards exceed audio duration limit

If any red items exist:  
Export disabled.

Error details expandable:

Card Code | Issue | Recommended Fix

This creates deployment discipline.

---

# 5️⃣ EXPORT & ENCODING CONSOLE

This section feels technical and controlled.

White surface  
1px border  
Padding: 24px

Title:

> Encoding & Deployment

---

## A. Compilation Summary

Table:

| Total Lessons | Total Cards | Total Audio Duration | Estimated Package Size |

Values auto-calculated.

---

## B. Generate Package

Primary button:

> Compile Package

Button disabled if validation fails.

When clicked:

Progress bar (neutral gray)  
Text log below:

Initializing compilation...  
Validating audio streams...  
Encoding lesson structure...  
Generating device manifest...  
Package ready.

No animations beyond progress indicator.

---

## C. Download or Encode to RFID

After successful compilation:

Two options:

Secondary:

> Download Package File (.eduPackage)

Primary:

> Encode to RFID Cards

---

# RFID ENCODING INTERFACE

When Encode selected:

Modal or dedicated sub-panel appears.

Title:

> RFID Encoding Session

Fields:

- RFID Writer Device (dropdown detect)

- Encoding Mode:
  
  - Sequential (auto assign next lesson)
  
  - Manual Selection

Display:

Current Lesson →  
Current Card →

Button:

> Write to Card

Status indicator:

Waiting for RFID tag...  
Tag detected.  
Writing...  
Encoding complete.

Each write action logged below:

Timestamp | Card Code | RFID UID | Status

Errors clearly displayed:

> Write Failed: Tag not writable  
> Write Failed: Data size exceeds tag capacity

Retry option visible.

---

# 6️⃣ DEPLOYMENT HISTORY LOG

Below encoding section.

Title:

> Deployment History

Table:

| Package Code | Date | Device Model | Lessons | Encoded By | Status |

Clickable to view package details.

Immutable log.

Export log option (CSV).

---

# PERMISSIONS MODEL

Content Creator:  
Cannot access this page.

Reviewer:  
Read-only view of export history.

Admin:  
Full compile + encode rights.

Super Admin:  
Can override validation (with warning modal).

Override modal requires confirmation:

> You are overriding system validation.  
> This may cause device incompatibility.

Checkbox required:  
☐ I understand the risk.

---

# SAFETY & INTEGRITY CONTROLS

- Checksum generated for each package

- Digital signature stored

- Package version locked after export

- Cannot modify compiled package

---

# ACCESSIBILITY REQUIREMENTS

- Progress status readable by screen readers

- Logs accessible via keyboard

- Clear button states

- Color not sole indicator of success/failure

---

# VISUAL FEELING

When a deployment officer uses this:

They feel:

- In control

- Confident content is validated

- Technically supported

- Protected from mistakes

- Working in a formal academic infrastructure

It should feel like:

A firmware deployment console  
Not a download screen  
Not a file manager  
Not a SaaS export dialog

# Design Philosophy

I’ll walk you through **UI philosophy → page structure → each page in detail → presentation style**, all grounded in how *real curriculum teams* work.

No fluff. No toy vibes.

---

# 1. UI philosophy (non-negotiable)

### 🎯 Target users

- Curriculum designers

- Content creators (audio + pedagogy)

- Reviewers / school admins

- Operators (SD card flashing)

They are **not technical**, but they *are* structured thinkers.

---

### Core UI principles

1. **Hierarchy-first navigation**
   
   - Education people think top-down

2. **Zero cognitive load**
   
   - No “creative” layouts

3. **Draft → Review → Publish is visible everywhere**

4. **Content is the hero, not UI chrome**

5. **Offline-friendly mindset**

Visually:

> *Not Canva, not Figma — closer to Google Classroom + GitHub releases.*

---

# 2. Overall page map (clean & minimal)

You only need **7 core pages**.

```
1. Login / Role Gate
2. Dashboard
3. Curriculum Explorer
4. Lesson Builder
5. Card & Audio Editor
6. Review & Publish
7. Device / SD Card Manager
```

That’s it. Everything else is a modal or side panel.

---

# 3. Global layout (persistent)

### Layout skeleton

```
┌───────────────────────────────┐
│ Top Bar (Org | User | Status) │
├───────────┬───────────────────┤
│ Sidebar   │ Main Content Area │
│           │                   │
│           │                   │
└───────────┴───────────────────┘
```

---

### Sidebar (always visible)

```text
Dashboard
Curriculum
Lessons
Review & Publish
Devices
Users (Admin only)
```

**No icons-only sidebar. Always text.**  
This is institutional software.

---

# 4. Page 1 – Dashboard (overview, not analytics-heavy)

### Purpose

Answer:

> “What’s happening with our content today?”

### Layout

**Top section (cards):**

- Draft Lessons

- Pending Reviews

- Published Packages

- Devices Synced

**Middle section:**

- Recently edited lessons

- Recent publishes

**Bottom section:**

- Warnings
  
  - Missing audio
  
  - Invalid mappings
  
  - Firmware mismatch

📌 *No graphs unless necessary.*

---

# 5. Page 2 – Curriculum Explorer (most important page)

This is the **heart** of your system.

### Layout: Tree + Workspace

```
Medium
 └── Course
     └── Grade
         └── Module
             └── Topic
                 └── SubTopic
                     └── Lesson
```

### UI behavior

- Left pane: **Collapsible tree**

- Right pane: **Context view**

When user clicks:

- Grade → show modules

- Lesson → show cards grid

---

### Lesson row shows:

- Lesson name

- Status: Draft / In Review / Published

- Last edited by

- Version

✅ This instantly communicates maturity.

---

# 6. Page 3 – Lesson Builder

This page is **structural**, not content-heavy.

### Top bar

- Lesson title

- Grade / Module breadcrumbs

- Status badge

### Main content (tabs)

```
[ Overview ] [ Cards ] [ Learning Outcomes ] [ Notes ]
```

---

### Overview tab

- Learning objectives

- Duration

- Prerequisites

- Teacher notes (optional)

---

### Cards tab (most used)

Grid view:

```
┌───────┐ ┌───────┐ ┌───────┐
│ Card A│ │ Card B│ │ Card C│
│ RFID  │ │ RFID  │ │ RFID  │
└───────┘ └───────┘ └───────┘
```

Click → opens **Card Editor**

---

# 7. Page 4 – Card & Audio Editor (precision UI)

This page must feel **rock solid**.

### Layout

```
Card Metadata (Left)
Audio Mapping (Center)
Preview / Validation (Right)
```

---

### Audio mapping UI (4 fixed slots)

```
Button 1 – Phonetic        [ Upload / Replace ]
Button 2 – Spelling       [ Upload / Replace ]
Button 3 – Sentence       [ Upload / Replace ]
Button 4 – Paragraph      [ Upload / Replace ]
```

Features:

- Drag & drop

- Audio waveform preview

- Duration display

- Auto-format validation

⚠️ If audio missing → red badge  
✅ All present → green ready badge

---

# 8. Page 5 – Review & Publish (governance page)

This is where your system **earns trust**.

### Review queue

- Lesson name

- Reviewer

- Issues

- Approve / Reject

---

### Publish flow (wizard)

```
1. Select Lessons
2. Choose Language
3. Version Number
4. Validation Check
5. Generate Package
```

Validation checks:

- All cards mapped

- Audio format OK

- RFID uniqueness

- Button count correct

---

# 9. Page 6 – Device / SD Card Manager

Simple, industrial UI.

### Layout

- Connected device / SD detected

- Firmware version

- Available packages

Buttons:

- Flash

- Verify

- Eject safely

Logs panel at bottom.

---

# 10. Page 7 – User Management (Admin)

Minimal CRUD:

- Name

- Role

- Access scope (Grade / Course)

No profile customization fluff.

---

# 11. Visual language & presentation

### Color

- Neutral base (gray/white)

- Status colors only:
  
  - Draft → gray
  
  - Review → amber
  
  - Published → green
  
  - Error → red

### Typography

- Humanist sans-serif

- High x-height

- No playful fonts

### Components

- Tables > Cards > Charts

- Modals over new pages

- Tooltips for pedagogy hints

---

# 12. What NOT to do (important)

❌ No gamification  
❌ No animations  
❌ No icon-only navigation  
❌ No infinite scroll  
❌ No hidden actions

Schools hate surprises.

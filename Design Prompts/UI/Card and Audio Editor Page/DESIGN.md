# 6️⃣ CARD & AUDIO EDITOR PAGE DESIGN

**Purpose:**  
Create and validate an individual instructional Card, including structured text, audio, and delivery metadata.

**Primary Users:**  
Content Creators  
Reviewers (read-only with comment mode)

Desktop-first  
Persistent top bar + sidebar remain.

---

# OVERALL PAGE STRUCTURE

12-column grid  
32px padding

Split layout:

- Left: Content Editor (7 columns)

- Right: Audio & Delivery Panel (5 columns)

This separation reinforces structure:  
Pedagogy on left.  
Delivery system on right.

---

# 1️⃣ HEADER BAR (Within Page)

White surface  
1px bottom border  
Padding: 16px 32px

Left:

Card Title (editable inline)  
18px / 600

Below:  
Lesson / SubTopic / Topic breadcrumb  
13px / `#6B7280`

Center:  
Card Type Badge  
Explanation / Activity / Question / Assessment

Right:

- Save

- Validate

- Preview

- Delete (Destructive)

Status badge visible:  
Draft / Validated / Review Required / Approved

---

# LEFT PANEL: CONTENT AUTHORING (7 Columns)

White surface  
1px border  
Padding: 24px

---

## SECTION A: Card Metadata

Title:

> Card Information  
> 16px / 600

Fields:

- Card Code (unique)

- Sequence Order (read-only)

- Learning Objective Mapping (multi-select)

- Difficulty Level (dropdown)

- Estimated Duration (seconds)

Structured 2-column layout.

Validation:  
Card cannot be approved without objective mapping.

---

## SECTION B: Instructional Content

This depends on Card Type.

---

### If Explanation Card:

Structured Rich Text Editor:

Allowed formatting:

- Bold

- Italic

- Bullet list

- Numbered list

- Simple table

Not allowed:

- Font changes

- Color styling

- Embedded styling

- GIFs

- Emojis

Images allowed:  
Upload section below text:

Image block:

- Upload

- Alt Text (required)

- Caption

Validation:  
Image must have alt text.

---

### If Question Card:

Fields:

- Question Prompt (textarea)

- Answer Type:
  
  - MCQ
  
  - True/False
  
  - Short Answer
  
  - Spoken Response (if device supports)

If MCQ:

Structured options table:

| Option Text | Correct | Audio Required | Explanation |

Each option may require audio mapping.

---

### If Activity Card:

Fields:

- Instruction Text

- Required Materials (text)

- Assessment Criteria (textarea)

---

# CONTENT VALIDATION STRIP

Top of content area shows real-time validation messages:

✔ Required fields completed  
✖ Missing audio mapping  
✖ No objective linked

Color-coded text, but also text indicators.

---

# RIGHT PANEL: AUDIO & DELIVERY CONFIGURATION (5 Columns)

Background: `#F9FAFB`  
Left border: 1px solid `#E5E7EB`  
Padding: 24px  
Sticky while scrolling.

This is where the system becomes device-aware.

---

# SECTION A: Primary Audio

Title:

> Primary Audio Track

Options:

Radio selection:

( ) Upload Recorded Audio  
( ) Generate TTS  
( ) No Audio (Text Only)

---

## Upload Audio

Upload area:

- Drag and drop

- Supported formats listed

- Max duration shown

- File size limit displayed

Below:

- Duration (auto-detected)

- Playback preview

- Replace button

Validation:  
Duration must match estimated duration ± tolerance.

---

## TTS Generation (Institutional Mode)

Fields:

- Language

- Voice Type (Neutral only, no expressive cartoon voices)

- Speech Rate (numeric input)

- Pronunciation Overrides (optional table)

Button:

> Generate Audio

Generated file becomes primary track.

---

# SECTION B: Pronunciation Mapping (For Early Education Use)

Optional structured table:

| Word | Phonetic Override | Slow Mode Audio |

Used for phonics cards.

---

# SECTION C: Device Behavior Settings

Title:

> Device Delivery Configuration

Fields:

- Auto Play (toggle)

- Allow Replay (toggle)

- Require Response Before Proceed (checkbox)

- Response Time Limit (seconds)

- Feedback Audio (upload optional)

These fields ensure this is not just content, but behavior logic.

---

# SECTION D: Audio Validation

Checklist:

✔ Audio file present  
✔ Duration within limits  
✔ Format compatible  
✔ Bitrate compliant

Red text if incompatible.

This ensures deployment-ready content.

---

# PREVIEW MODE (Important)

Preview splits into:

Left: Simulated Device Display  
Right: Simulated Audio Output Panel

Play button  
Response simulation

This gives confidence before publishing.

---

# ACCESSIBILITY ENFORCEMENT

- Alt text mandatory

- Audio transcripts required

- Visual content must have text equivalent

- All fields keyboard accessible

---

# REVIEW MODE

If opened by Reviewer:

- Content is read-only

- Audio playable

- Comments allowed on:
  
  - Content block
  
  - Audio block
  
  - Device configuration

Small comment indicator markers.

---

# SAVE & VERSIONING

Every save increments version:

v1.2  
v1.3

Version comparison available (text diff + audio version change indicator).

No auto-save.

Explicit Save button only.

---

# ERROR STATES

If audio missing for required card type:

Top red alert:

> Audio mapping required for this card type.

If file corrupted:

> Uploaded audio file is not compatible with device playback requirements.

---

# VISUAL IMPRESSION

When an educator opens this page:

They feel:

- Structured

- Technically supported

- Guided

- Aware of device constraints

- Confident their content will function in classrooms

Not:

- Overwhelmed

- Experimenting

- Guessing

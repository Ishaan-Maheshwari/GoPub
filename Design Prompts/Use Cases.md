
A **clear, explicit Use Case List** is what will let you:

- justify this as **educational infrastructure** (not a gadget),

- drive UI decisions,

- drive API design,

- drive testing and acceptance criteria.

I’ll structure this like a **proper system use-case document**, not app notes.

---

# 1. Actors (who uses the system)

Before use cases, actors must be clear.

### Primary Actors

1. **Content Creator**

2. **Curriculum Designer**

3. **Reviewer / Academic Approver**

4. **Publisher**

5. **Device Operator**

6. **System Administrator**

### Secondary Actors

- **Learning Device (Hardware)**

- **SD Card / Storage Medium**

---

# 2. Use Case Groups (big picture)

We group use cases into **functional domains**:

1. Curriculum Management

2. Lesson & Card Authoring

3. Audio Asset Management

4. Review & Approval

5. Publishing & Versioning

6. Device & SD Card Operations

7. User & Access Control

8. Audit & Compliance

---

# 3. Detailed Use Case List

## 1️⃣ Curriculum Management

### UC-01: Create Medium

**Actor:** Admin / Curriculum Designer  
**Description:** Define teaching medium (language + board).  
**Precondition:** User has admin rights.  
**Outcome:** Medium available for course creation.

---

### UC-02: Create Course

**Actor:** Curriculum Designer  
**Description:** Add a subject under a medium (e.g., English).  
**Outcome:** Course linked to medium.

---

### UC-03: Create Grade

**Actor:** Curriculum Designer  
**Description:** Define grade level for a course.  
**Outcome:** Grade structure established.

---

### UC-04: Create Module

**Actor:** Curriculum Designer  
**Description:** Create curriculum modules inside grade.  
**Outcome:** Ordered module hierarchy.

---

### UC-05: Create Topic / SubTopic

**Actor:** Curriculum Designer  
**Description:** Break module into pedagogical units.  
**Outcome:** Fine-grained curriculum structure.

---

## 2️⃣ Lesson & Card Authoring

### UC-06: Create Lesson

**Actor:** Content Creator  
**Description:** Create lesson under a subtopic with objectives.  
**Status:** Draft  
**Outcome:** Lesson shell ready.

---

### UC-07: Edit Lesson Metadata

**Actor:** Content Creator  
**Description:** Add learning objectives, duration, notes.  
**Outcome:** Lesson enriched pedagogically.

---

### UC-08: Assign Cards to Lesson

**Actor:** Content Creator  
**Description:** Attach physical RFID cards to lesson.  
**Outcome:** Lesson-card mapping created.

---

### UC-09: Reuse Card in Multiple Lessons

**Actor:** Content Creator  
**Description:** Use same physical card in another lesson.  
**Outcome:** No duplication, card reused safely.

---

## 3️⃣ Audio Asset Management

### UC-10: Upload Audio Asset

**Actor:** Content Creator  
**Description:** Upload audio files with language tagging.  
**Validation:** Format, duration, bitrate.  
**Outcome:** Audio stored and indexed.

---

### UC-11: Map Audio to Card Button

**Actor:** Content Creator  
**Description:** Assign audio to one of 4 buttons.  
**Outcome:** Button-action defined.

---

### UC-12: Replace Audio Asset

**Actor:** Content Creator  
**Description:** Update audio without changing card structure.  
**Outcome:** New revision linked.

---

### UC-13: Preview Audio Playback

**Actor:** Content Creator / Reviewer  
**Description:** Play audio within UI.  
**Outcome:** Quality validated.

---

## 4️⃣ Review & Approval

### UC-14: Submit Lesson for Review

**Actor:** Content Creator  
**Description:** Lock lesson and request academic review.  
**Outcome:** Lesson enters review state.

---

### UC-15: Review Lesson Content

**Actor:** Reviewer  
**Description:** Check pedagogy, accuracy, pronunciation.  
**Outcome:** Issues logged or approved.

---

### UC-16: Reject Lesson with Feedback

**Actor:** Reviewer  
**Description:** Send lesson back with comments.  
**Outcome:** Lesson returns to draft.

---

### UC-17: Approve Lesson

**Actor:** Reviewer  
**Description:** Academically approve lesson.  
**Outcome:** Lesson becomes publishable.

---

## 5️⃣ Publishing & Versioning

### UC-18: Create Publish Package

**Actor:** Publisher  
**Description:** Select approved lessons and define version.  
**Outcome:** Package build initiated.

---

### UC-19: Validate Publish Package

**Actor:** System  
**Description:** Auto-check completeness & hardware rules.  
**Outcome:** Pass or fail report.

---

### UC-20: Generate Device Package

**Actor:** System  
**Description:** Compile lesson hierarchy into device format.  
**Outcome:** SD-card-ready folder.

---

### UC-21: Release Package

**Actor:** Publisher  
**Description:** Mark package as official release.  
**Outcome:** Available for deployment.

---

### UC-22: Deprecate Package

**Actor:** Admin / Publisher  
**Description:** Retire outdated package.  
**Outcome:** Prevent future use.

---

## 6️⃣ Device & SD Card Operations

### UC-23: Detect Device / SD Card

**Actor:** Device Operator  
**Description:** System detects connected device or SD.  
**Outcome:** Ready for flashing.

---

### UC-24: Flash Package to SD Card

**Actor:** Device Operator  
**Description:** Copy published package to SD.  
**Outcome:** SD prepared for classroom use.

---

### UC-25: Verify Package Integrity

**Actor:** System  
**Description:** Check checksum after copy.  
**Outcome:** Deployment confirmed.

---

### UC-26: Track Device Deployment

**Actor:** System  
**Description:** Log which device received which package.  
**Outcome:** Audit trail created.

---

## 7️⃣ User & Access Control

### UC-27: Create User

**Actor:** Admin  
**Description:** Add system users with roles.  
**Outcome:** User onboarded.

---

### UC-28: Assign Roles

**Actor:** Admin  
**Description:** Define user permissions.  
**Outcome:** Controlled access.

---

### UC-29: Restrict Access by Grade/Course

**Actor:** Admin  
**Description:** Limit curriculum visibility.  
**Outcome:** Scoped editing.

---

## 8️⃣ Audit & Compliance

### UC-30: View Revision History

**Actor:** Admin / Reviewer  
**Description:** Inspect changes across versions.  
**Outcome:** Accountability ensured.

---

### UC-31: Export Curriculum Report

**Actor:** Admin  
**Description:** Generate documentation for schools.  
**Outcome:** Compliance documentation.

---

### UC-32: Trace Audio to Lesson

**Actor:** Admin  
**Description:** Identify which lesson uses an audio file.  
**Outcome:** Safe updates.

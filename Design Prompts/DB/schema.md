### `medium`

```sql
medium (
  id              UUID PK,
  name            TEXT,           -- English, Hindi
  board           TEXT,           -- CBSE, ICSE, State
  created_at      TIMESTAMP
)
```

### `course`

```sql
course (
  id              UUID PK,
  medium_id       UUID FK -> medium.id,
  name            TEXT,           -- English, Maths, Science
  created_at      TIMESTAMP
)
```

### `grade`

```sql
grade (
  id              UUID PK,
  course_id       UUID FK -> course.id,
  grade_label     TEXT,           -- KG, 1, 2, 3
  created_at      TIMESTAMP
)
```

### `module`

```sql
module (
  id              UUID PK,
  grade_id        UUID FK -> grade.id,
  title           TEXT,
  order_index     INT,
  created_at      TIMESTAMP
)
```

### `topic`

```sql
topic (
  id              UUID PK,
  module_id       UUID FK -> module.id,
  title           TEXT,
  order_index     INT
)
```

### `subtopic`

```sql
subtopic (
  id              UUID PK,
  topic_id        UUID FK -> topic.id,
  title           TEXT,
  order_index     INT
)
```

### `lesson`

```sql
lesson (
  id                  UUID PK,
  subtopic_id         UUID FK -> subtopic.id,
  title               TEXT,
  learning_objective  TEXT,
  duration_minutes    INT,
  status              TEXT,    -- draft | review | approved | published
  version             TEXT,    -- 1.0.0
  created_by          UUID FK -> user.id,
  updated_at          TIMESTAMP
)
```

### `card`

```sql
card (
  id              UUID PK,
  rfid_uid        TEXT UNIQUE,   -- physical RFID
  label           TEXT,          -- A, B, 1, +
  card_type       TEXT,          -- alphabet | number | symbol
  created_at      TIMESTAMP
)
```

### `lesson_card` (many-to-many)

```sql
lesson_card (
  lesson_id       UUID FK -> lesson.id,
  card_id         UUID FK -> card.id,
  position_index  INT,
  PRIMARY KEY (lesson_id, card_id)
)
```

### `button`

```sql
button (
  id              INT PK,       -- 1 to 4
  name            TEXT          -- Phonetic, Spelling, Sentence, Paragraph
)
```

### `audio_asset`

```sql
audio_asset (
  id              UUID PK,
  file_path       TEXT,
  duration_ms     INT,
  language        TEXT,          -- en, hi
  checksum        TEXT,
  uploaded_by     UUID FK -> user.id,
  created_at      TIMESTAMP
)
```

### `card_audio_mapping`

```sql
card_audio_mapping (
  lesson_id       UUID FK -> lesson.id,
  card_id         UUID FK -> card.id,
  button_id       INT FK -> button.id,
  audio_id        UUID FK -> audio_asset.id,
  PRIMARY KEY (lesson_id, card_id, button_id)
)
```

### `publish_package`

```sql
publish_package (
  id              UUID PK,
  name            TEXT,            -- ENG_CBSE_G1_ALPHA
  version         TEXT,            -- 1.0.0
  status          TEXT,            -- built | released | deprecated
  created_by      UUID FK -> user.id,
  created_at      TIMESTAMP
)
```

### `publish_package_lesson`

```sql
publish_package_lesson (
  package_id      UUID FK -> publish_package.id,
  lesson_id       UUID FK -> lesson.id,
  PRIMARY KEY (package_id, lesson_id)
)
```

### `publish_artifact`

```sql
publish_artifact (
  id              UUID PK,
  package_id      UUID FK -> publish_package.id,
  path            TEXT,            -- /published/...
  checksum        TEXT,
  generated_at    TIMESTAMP
)
```

### `device`

```sql
device (
  id              UUID PK,
  serial_number   TEXT,
  firmware_ver    TEXT,
  last_synced     TIMESTAMP
)
```

### `device_package_log`

```sql
device_package_log (
  device_id       UUID FK -> device.id,
  package_id      UUID FK -> publish_package.id,
  synced_at       TIMESTAMP
)
```

### `user`

```sql
user (
  id              UUID PK,
  name            TEXT,
  email           TEXT UNIQUE,
  role            TEXT,   -- admin | creator | reviewer | operator
  created_at      TIMESTAMP
)
```

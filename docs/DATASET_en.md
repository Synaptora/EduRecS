# Dataset Documentation

## 1. Overview

EduRecS uses **MOOCCubeX** as its primary candidate dataset for developing and evaluating educational recommendation algorithms.

MOOCCubeX is an open educational data repository maintained by the Knowledge Engineering Group of Tsinghua University with support from XuetangX.

The dataset contains information about online courses, educational resources, students, learning activities, and knowledge concepts.

**Official repository:** https://github.com/THU-KEG/MOOCCubeX

**Research paper:** MOOCCubeX: A Large Knowledge-centered Repository for Adaptive Learning in MOOCs (CIKM 2021).

The dataset is designed to support research in adaptive learning and educational data mining.

## 2. Dataset Characteristics

According to the official MOOCCubeX repository, the dataset includes:

| Entity | Number of records |
|---|---:|
| Courses | 4,216 |
| Videos | 230,263 |
| Exercises | 358,265 |
| Fine-grained concepts | 637,572 |
| Students | 3,330,294 |
| Raw behavioral records | Over 296 million |

These figures describe the original dataset, not the subset selected for EduRecS.

## 3. Data Categories

MOOCCubeX contains four major groups of data.

### 3.1. Educational Content

Contains information about courses and their learning resources.

Main files:

| File | Description |
|---|---|
| `entities/course.json` | Course information and resource organization |
| `entities/video.json` | Video metadata and subtitles |
| `entities/problem.json` | Educational exercises and problems |
| `entities/school.json` | Educational institution information |
| `entities/teacher.json` | Teacher information |

### 3.2. User Information

Contains student profiles and course enrollment information.

Main file:

| File | Description |
|---|---|
| `entities/user.json` | User profiles and course enrollment history |

### 3.3. User Interactions

Contains records of student activity and interaction with educational resources.

Main files:

| File | Description |
|---|---|
| `relations/user-video.json` | Video watching sequences |
| `relations/user-problem.json` | User activity when solving problems |
| `entities/comment.json` | User comments on educational resources |
| `entities/reply.json` | Replies to user comments |
| `relations/user-xiaomu.json` | User interactions with the XuetangX educational QA bot |

### 3.4. Knowledge Concepts

Contains educational concepts and relationships between concepts and learning resources.

Main files:

| File | Description |
|---|---|
| `entities/concept.json` | Educational concepts |
| `relations/concept-course.txt` | Relationships between concepts and courses |
| `relations/concept-video.txt` | Relationships between concepts and videos |
| `relations/concept-problem.txt` | Relationships between concepts and problems |

Additional prerequisite relationships are available for selected academic fields.

## 4. Main Data Entities

The following entities are relevant to the planned recommendation system.

### 4.1. User

Represents a student using the educational platform.

Source: `entities/user.json`

Documented attributes:

| Attribute | Description |
|---|---|
| `id` | Unique user identifier |
| `name` | User name |
| `gender` | Gender |
| `school` | Educational institution identifier |
| `year_of_birth` | Birth year and month |
| `course_order` | Array of selected courses |
| `enroll_time` | Corresponding course enrollment times |

User identifiers start with `U_`.

### 4.2. Course

Represents an educational course.

Source: `entities/course.json`

Documented attributes:

| Attribute | Description |
|---|---|
| `id` | Course identifier |
| `name` | Course name |
| `about` | Course description |
| `field` | Educational fields |
| `prerequisites` | Prerequisite knowledge |
| `resource` | List of course resources |

Course identifiers start with `C_`.

### 4.3. Video

Represents an educational video.

Source: `entities/video.json`

Documented attributes:

| Attribute | Description |
|---|---|
| `ccid` | Unique video identifier |
| `name` | Video name |
| `start` | Subtitle sentence start times |
| `end` | Subtitle sentence end times |
| `text` | Video subtitles |

Video resource identifiers start with `V_`. Multiple resource IDs may correspond to the same `ccid`.

### 4.4. Exercise and Problem

Exercises represent groups of problems included in educational courses.

Sources:

- `relations/exercise-problem.txt`
- `entities/problem.json`

Problem identifiers start with `Pm_`, while exercise identifiers start with `Ex_`.

### 4.5. User-Video Interaction

Represents a sequence of video-watching activities performed by a student.

Source: `relations/user-video.json`

Documented attributes:

| Attribute | Description |
|---|---|
| `user_id` | User identifier |
| `seq` | Sequence of video-watching activities |

The sequence contains information about video viewing time, playback intervals, and playback speed.

### 4.6. User-Problem Interaction

Represents a student's attempts to solve educational problems.

Source: `relations/user-problem.json`

Documented attributes:

| Attribute | Description |
|---|---|
| `log_id` | Interaction record identifier |
| `user_id` | User identifier |
| `problem_id` | Problem identifier |
| `is_correct` | Whether the answer was correct |
| `attempts` | Number of attempts |
| `score` | Obtained score |
| `submit_time` | Submission time |

## 5. Data Relationships

The original dataset organizes educational resources and student behavior through relationships between entities.

The following diagram represents a simplified logical view of the data relevant to EduRecS.

```mermaid
erDiagram
    USER ||--o{ USER_COURSE : enrolls
    COURSE ||--o{ USER_COURSE : receives
    COURSE ||--o{ COURSE_RESOURCE : contains
    COURSE_RESOURCE ||--o{ VIDEO : references
    USER ||--o{ USER_VIDEO : performs
    VIDEO ||--o{ USER_VIDEO : receives
    USER ||--o{ USER_PROBLEM : performs
    PROBLEM ||--o{ USER_PROBLEM : receives
    COURSE ||--o{ CONCEPT_COURSE : relates
    CONCEPT ||--o{ CONCEPT_COURSE : describes
```

This diagram is an initial conceptual representation. The exact relationships, cardinalities, and identifier mappings will be verified during data exploration.

## 6. Initial Data Selection

Due to the large size of MOOCCubeX, the initial implementation will use a representative subset of the original dataset.

The following files are considered primary candidates for the MVP:

| File | Initial purpose | Priority |
|---|---|---|
| `entities/course.json` | Educational content catalog | High |
| `entities/video.json` | Video metadata and content features | High |
| `entities/user.json` | User profiles and enrollment history | High |
| `relations/user-video.json` | Collaborative filtering interactions | High |
| `relations/course-field.json` | Course category information | Medium |
| `entities/concept.json` | Knowledge-based content features | Medium |
| `relations/concept-video.txt` | Video-concept relationships | Medium |

Additional interaction data, including problem-solving activity, may be included in later development stages.

The final selection will depend on data quality, availability, processing complexity, and recommendation objectives.

## 7. Data Processing Strategy

The planned data processing pipeline includes:

1. Downloading and inspecting selected source files.
2. Identifying data formats and field types.
3. Checking missing values and duplicate records.
4. Validating entity identifiers and relationships.
5. Extracting user-item interactions.
6. Preparing course and video metadata.
7. Constructing user-item interaction matrices.
8. Creating training, validation, and test datasets.

The processing pipeline will be implemented in Python.

## 8. Planned Recommendation Data

The initial recommendation system will use the following logical data structures:

### Users

Contains unique user identifiers and available profile information.

### Items

Contains educational content identifiers, titles, descriptions, categories, and other relevant metadata.

### Interactions

Contains user-item interaction records and available behavioral attributes.

The initial recommendation task will focus on generating personalized recommendations for educational courses and videos.

Collaborative filtering will use user-item interaction data.

Content-based filtering will use available educational content metadata and features.

A hybrid recommendation approach will be investigated after the initial models have been evaluated.

## 9. Data Quality and Validation

The following aspects will be investigated during exploratory data analysis:

- Missing values.
- Duplicate records.
- Invalid or inconsistent identifiers.
- User activity distribution.
- Item popularity distribution.
- Interaction frequency.
- Data sparsity.
- Temporal coverage.
- Relationships between courses and resources.

No data quality conclusions have been established yet.

Results will be added after the initial dataset audit.

## 10. Data Storage Structure

The project will separate original source data from processed datasets and analytical outputs.

Planned directory structure:

```text
data/
├── raw/
│   └── mooccubex/
│       ├── entities/
│       ├── relations/
│       └── prerequisites/
│
├── interim/
│   └── mooccubex/
│
├── processed/
│   ├── users/
│   ├── items/
│   └── interactions/
│
└── external/
```

- `raw/` — original downloaded data, preserved without modification.
- `interim/` — intermediate data processing results.
- `processed/` — cleaned and prepared datasets.
- `external/` — additional data sources.

Large dataset files will not be committed to the Git repository. Data storage and download instructions will be documented separately.

## 11. Dataset Limitations

The following limitations will be considered:

- The original dataset is large and requires selective processing.
- User enrollment does not necessarily indicate actual learning activity.
- Video views do not necessarily represent positive user feedback.
- Interaction records may be sparse across users and resources.
- Available user profile information may be incomplete.
- Behavioral signals require careful interpretation before being used as recommendation targets.

The recommendation system must distinguish between observed interactions, inferred preferences, and actual learning outcomes.

## 12. References

1. [MOOCCubeX — Official GitHub Repository](https://github.com/THU-KEG/MOOCCubeX)
2. [MOOCCubeX — Course Data Documentation](https://github.com/THU-KEG/MOOCCubeX/blob/main/docs/course-en.md)
3. [MOOCCubeX — User Data Documentation](https://github.com/THU-KEG/MOOCCubeX/blob/main/docs/user-en.md)
4. [MOOCCubeX — Data Organization Documentation](https://github.com/THU-KEG/MOOCCubeX/blob/main/docs/data-en.md)
5. Yu et al. (2021). *MOOCCubeX: A Large Knowledge-centered Repository for Adaptive Learning in MOOCs*. Proceedings of CIKM 2021.

## Course Dataset Analysis

The `entities/course.json` file was analyzed using `scripts/analyze_courses.py`.

### Dataset overview

- File format: JSON Lines (JSONL)
- File size: approximately 42.59 MiB
- Total course records: 3,781
- Unique course IDs: 3,781
- Skipped records: 0
- Unique educational fields: 81

### Missing or empty values

| Field | Count | Percentage |
|---|---:|---:|
| id | 0 | 0.00% |
| name | 0 | 0.00% |
| field | 3,234 | 85.53% |
| prerequisites | 2,580 | 68.24% |
| about | 89 | 2.35% |
| resource | 0 | 0.00% |

### Resource statistics

| Metric | Value |
|---|---:|
| Total resource entries | 271,043 |
| Unique resource IDs | 271,043 |
| Video resource entries (V) | 203,718 |
| Exercise resource entries (Ex) | 67,325 |
| Average resources per course | 71.69 |
| Median resources per course | 59 |
| Minimum resources per course | 1 |
| Maximum resources per course | 2,728 |

### Implications for the recommendation model

Course names and descriptions provide the most complete textual features for the initial content-based recommendation model.

Educational fields will be used as supplementary features because 85.53% of course records have missing or empty field values.

Courses with missing descriptions or educational fields will be retained.

The initial recommendation model will use TF-IDF with character-level n-grams and cosine similarity.

These statistics describe the locally downloaded course file rather than the entire MOOCCubeX dataset.
---

## Course Dataset Analysis

The `entities/course.json` file was analyzed using `scripts/analyze_courses.py`.

### Dataset overview

- File format: JSON Lines (JSONL)
- File size: approximately 42.59 MiB
- Total course records: 3,781
- Unique course IDs: 3,781
- Skipped records: 0
- Unique educational fields: 81

### Missing or empty values

| Field | Count | Percentage |
|---|---:|---:|
| id | 0 | 0.00% |
| name | 0 | 0.00% |
| field | 3,234 | 85.53% |
| prerequisites | 2,580 | 68.24% |
| about | 89 | 2.35% |
| resource | 0 | 0.00% |

### Resource statistics

| Metric | Value |
|---|---:|
| Total resource entries | 271,043 |
| Unique resource IDs | 271,043 |
| Video resource entries (V) | 203,718 |
| Exercise resource entries (Ex) | 67,325 |
| Average resources per course | 71.69 |
| Median resources per course | 59 |
| Minimum resources per course | 1 |
| Maximum resources per course | 2,728 |

### Implications for the recommendation model

Course names and descriptions provide the most complete textual features for the initial content-based recommendation model.

Educational fields will be used as supplementary features because 85.53% of course records have missing or empty field values.

Courses with missing descriptions or educational fields will be retained.

The initial recommendation model will use TF-IDF with character-level n-grams and cosine similarity.

These statistics describe the locally downloaded course file rather than the entire MOOCCubeX dataset.

---

## Analysis of Duplicate Course Names

During additional dataset analysis, 363 groups of courses with identical names were identified.

It is important to note that identical course names do not necessarily indicate duplicate records.

### Types of Duplicates

- **Duplicate ID** — repeated course identifiers.
- **Duplicate Name** — identical course names with different identifiers.
- **Duplicate Resources** — overlapping identifiers of educational resources.

### Analysis of Linear Algebra Courses

To investigate whether courses with identical names represent duplicate records, 9 courses named "线性代数" (Linear Algebra) were examined.

Results:

- Number of courses analyzed: 9.
- Total number of educational resources: 606.
- Number of unique resource identifiers: 606.
- No overlap was found between the resource ID sets of the analyzed courses.
- The Jaccard similarity coefficient for all 36 course pairs was 0.

### Conclusions

The analysis demonstrates that courses with identical names may represent different educational offerings with independent sets of learning resources.

Therefore, removing records based solely on identical course names is not recommended.

All original courses and their identifiers are preserved.

Future development of the recommendation system will consider recommendation diversity to avoid presenting users with multiple nearly identical recommendations.

---

**Project:** EduRecS  
**Organization:** Synaptora — Intelligent Systems Lab  
**Document status:** Initial Draft  
**Last updated:** December 2026
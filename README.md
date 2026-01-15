# Educator's Insight Platform

## Project Overview
A web application to empower KS2 teachers in England with advanced analytics for student assessment data.

---

## 1. High-Level System Architecture

```mermaid
flowchart TD
  subgraph Frontend
    A["React.js (TypeScript) Web App"]
  end
  subgraph Backend
    B["Django REST API"]
    C["Celery Worker"]
  end
  subgraph Database
    D["PostgreSQL"]
    E["Redis (Cache/Queue)"]
  end
  subgraph External
    F["Email Service (SMTP/SendGrid)"]
    G["Cloud Storage (for reports, CSV uploads)"]
  end
  A <--> B
  B <--> D
  B <--> E
  C <--> E
  B <--> F
  B <--> G
  C <--> D
  A -.-> G
```

---

## 2. Database Schema (MVP)

### Entity Relationship Diagram

```mermaid
erDiagram
  USER {
    int id PK
    string email
    string password_hash
    string name
    string role
    string school
    datetime created_at
    datetime updated_at
  }
  CLASS {
    int id PK
    string name
    string subject
    string academic_year
    int teacher_id FK
    bool is_archived
    datetime created_at
    datetime updated_at
  }
  STUDENT {
    int id PK
    string first_name
    string last_name
    string student_id
    int class_id FK
    datetime created_at
    datetime updated_at
  }
  ASSESSMENT {
    int id PK
    string name
    date date
    int class_id FK
    int total_marks
    string topic_tags
    datetime created_at
    datetime updated_at
  }
  MARK {
    int id PK
    int assessment_id FK
    int student_id FK
    int marks_obtained
    string entered_by
    datetime created_at
    datetime updated_at
  }
  BENCHMARK {
    int id PK
    string type
    string subject
    string academic_year
    string assessment_name
    float average_score
    datetime created_at
    datetime updated_at
  }
  AUDIT_LOG {
    int id PK
    int user_id FK
    string action
    string details
    datetime created_at
  }
  USER ||--o{ CLASS : teaches
  CLASS ||--o{ STUDENT : has
  CLASS ||--o{ ASSESSMENT : includes
  STUDENT ||--o{ MARK : receives
  ASSESSMENT ||--o{ MARK : records
  USER ||--o{ AUDIT_LOG : triggers
```

### Table Descriptions

- **USER**: Teachers and admins. Fields: id, email, password_hash, name, role (teacher/admin), school, created_at, updated_at
- **CLASS**: School classes. Fields: id, name, subject, academic_year, teacher_id (FK), is_archived, created_at, updated_at
- **STUDENT**: Students in classes. Fields: id, first_name, last_name, student_id, class_id (FK), created_at, updated_at
- **ASSESSMENT**: Exams/tests. Fields: id, name, date, class_id (FK), total_marks, topic_tags, created_at, updated_at
- **MARK**: Marks for assessments. Fields: id, assessment_id (FK), student_id (FK), marks_obtained, entered_by, created_at, updated_at
- **BENCHMARK**: LA/National averages. Fields: id, type (LA/National), subject, academic_year, assessment_name, average_score, created_at, updated_at
- **AUDIT_LOG**: Activity logs. Fields: id, user_id (FK), action, details, created_at

---

## 3. Project Planning & Tracking

- [Trello Board Structure (JSON)](./trello_board.json) *(to be created)*
- [Software Requirements Specification](./cursor_software_requirements_for_educat.md)

---

## 4. Next Steps
- [ ] Set up backend and frontend codebases
- [ ] Implement authentication and user management
- [ ] Build class, student, and assessment management modules
- [ ] Develop mark entry and analysis features
- [ ] Add data visualization and reporting
- [ ] Set up CI/CD and infrastructure

---

*This README tracks all key outputs and progress for the Educator's Insight Platform.* 
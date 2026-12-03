python
---

## 1. 키 종류 한눈에 보기

```mermaid
flowchart TD
    SK["슈퍼키 (Super Key)<br/>유일성 O · 최소성 X"]
    CK["후보키 (Candidate Key)<br/>유일성 O · 최소성 O"]
    PK["기본키 (Primary Key)<br/>후보키 중 1개 선택<br/>NOT NULL + UNIQUE"]
    AK["대체키 (Alternate Key)<br/>선택 안 된 나머지 후보키<br/>→ UNIQUE 제약으로 구현"]
    FK["외래키 (Foreign Key)<br/>다른 테이블의 PK를 참조"]
    COMP["복합키 (Composite Key)<br/>2개 이상 컬럼 조합"]
    SUR["대리키 (Surrogate Key)<br/>의미 없는 인공 ID<br/>예: AUTOINCREMENT"]

    SK --> CK
    CK --> PK
    CK --> AK
    PK -. "참조됨" .-> FK
    PK -. "형태" .-> COMP
    PK -. "형태" .-> SUR
```

| 키 | 설명 | 예시 (`students` 테이블) |
|---|---|---|
| 슈퍼키 | 행을 유일하게 식별하는 컬럼 집합 (불필요한 컬럼 포함 가능) | `(student_id, name)` |
| 후보키 | 슈퍼키 중 더 줄일 수 없는 최소 집합 | `student_id`, `email` |
| 기본키 (PK) | 후보키 중 대표로 선택한 하나 | `student_id` |
| 대체키 | PK로 선택되지 않은 후보키 | `email` (UNIQUE) |
| 외래키 (FK) | 다른 테이블의 PK를 가리키는 컬럼 | `enrollments.student_id` |
| 복합키 | 여러 컬럼을 묶은 키 | `(student_id, course_id)` |
| 대리키 | 업무 의미가 없는 인공 키 | `id INTEGER AUTOINCREMENT` |

---
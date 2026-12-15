
# Knowledge Base / Support Docs API

## Project Overview

A Knowledge Base API project developed as part of Phase 2, Week 1.

The project uses Python and PostgreSQL to store and manage users, documents, categories, and tags.

## Technologies

- Python 3.14
- PostgreSQL 18
- psycopg (PostgreSQL driver)
- python-dotenv
- uv (Python package and project manager)

## Project Structure

```text
week-1-knowledge-base/
├── database/
├── scripts/
│   └── connect_db.py
├── docs/
├── .env.example
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## Setup Instructions

### 1. Clone the repository

```powershell
git clone https://github.com/BamlakChernet/Akiba.git
```

### 2. Navigate to the project

```powershell
cd Akiba/phase-2/week-1-knowledge-base
```

### 3. Install dependencies

```powershell
uv sync
```

### 4. Configure environment variables

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your PostgreSQL credentials.

### 5. Run the database connection test

```powershell
uv run python scripts/connect_db.py
```

## Database Configuration

The project uses a local PostgreSQL database named `knowledge_base`.

Default connection settings:

- Host: localhost
- Port: 5432
- Database: knowledge_base
- User: postgres

The actual database password is stored privately in `.env`.

## Week 1: Database Design and Analysis

### 1. Database Overview

The Knowledge Base system uses PostgreSQL to store users, documentation, categories, and tags.

### 2. Database Tables

The database contains five tables:

- **users:** Stores user information, email, password hash, and role.
- **categories:** Stores document categories.
- **documents:** Stores document content, title, status, author, and category.
- **tags:** Stores reusable document tags.
- **document_tags:** Junction table implementing the many-to-many relationship between documents and tags.

### 3. Relationships

- One user can create many documents (1:N).
- One category can contain many documents (1:N).
- One document can have many tags, and one tag can belong to many documents (M:N).

The ERD is available in `docs/erd.md`.

### 4. Sample Data

The database contains:

| Table | Records |
|---|---:|
| Users | 5 |
| Categories | 5 |
| Tags | 10 |
| Documents | 20 |
| Document Tags | 26 |

### 5. Analytical Queries

The `database/queries.sql` file contains five analytical queries:

1. Count documents created by each user.
2. Count documents in each category.
3. Find the most frequently used tags.
4. Find users who created more than three documents using HAVING.
5. Count published and draft documents in each category.

These queries use JOIN, aggregate functions, GROUP BY, and HAVING.

### 6. Indexing and Performance Analysis

The following indexes were created:

| Index | Purpose |
|---|---|
| idx_documents_author_id | Speeds up searching documents by author |
| idx_documents_category_id | Speeds up searching documents by category |
| idx_documents_status | Helps filter documents by status |
| idx_document_tags_tag_id | Speeds up searching documents by tag |

**EXPLAIN ANALYZE comparison**

The query used for testing was:

```sql
EXPLAIN ANALYZE
SELECT * FROM documents WHERE author_id = 1;
```

Before and after creating the indexes, PostgreSQL selected a Sequential Scan.

This is expected because the database contains only 20 documents. For such a small table, scanning all rows can be faster than using an index.

The measured execution time after indexing was approximately 0.030 ms.

With a larger dataset, the indexes may become more beneficial.

### 7. Project Files

- `database/schema.sql` – Database table definitions and constraints.
- `database/seed.sql` – Sample data.
- `database/queries.sql` – Analytical SQL queries.
- `database/indexes.sql` – Database indexes.
- `docs/erd.md` – Entity Relationship Diagram source.
- `scripts/connect_db.py` – Python database connection script.
- `.env.example` – Example environment configuration.


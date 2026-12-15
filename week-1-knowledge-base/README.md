# Knowledge Base / Support Docs API

## 1. Project Overview

The Knowledge Base / Support Docs API is a database project developed as part of Phase 2, Week 1.

It uses PostgreSQL to store and organize users, documents, categories, and tags. The database is designed as the foundation for a REST API that will be developed in the following weeks using Django.

## 2. Technologies

- Python 3.14
- PostgreSQL 18
- psycopg
- python-dotenv
- uv

## 3. Project Structure

```text
Akiba_phase2/
└── week-1-knowledge-base/
    ├── database/
    │   ├── schema.sql
    │   ├── seed.sql
    │   ├── queries.sql
    │   └── indexes.sql
    ├── scripts/
    │   └── connect_db.py
    ├── docs/
    │   └── erd.md
    ├── .env.example
    ├── .gitignore
    ├── pyproject.toml
    ├── uv.lock
    └── README.md
```

## 4. Setup Instructions

### Prerequisites

Install the following:

- Python
- PostgreSQL
- uv
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/BamlakChernet/Akiba_phase2.git
```

### Step 2: Navigate to the project

```bash
cd Akiba_phase2/week-1-knowledge-base
```

### Step 3: Install dependencies

```bash
uv sync
```

This creates the virtual environment and installs the required Python packages.

### Step 4: Configure environment variables

Create a `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your PostgreSQL credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=knowledge_base
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Never commit your actual `.env` file or database password.

## 5. Database Setup

### Step 1: Create the database

Open PostgreSQL using:

```bash
psql -U postgres -d postgres
```

Create the database:

```sql
CREATE DATABASE knowledge_base;
```

Exit PostgreSQL:

```sql
\q
```

### Step 2: Create the tables

From the project directory, run:

```bash
psql -U postgres -d knowledge_base -f database/schema.sql
```

### Step 3: Insert sample data

```bash
psql -U postgres -d knowledge_base -f database/seed.sql
```

### Step 4: Create database indexes

```bash
psql -U postgres -d knowledge_base -f database/indexes.sql
```

## 6. Database Design

The database contains five tables:

| Table | Description |
|---|---|
| users | Stores user information, email, password hash, and role. |
| categories | Stores document categories. |
| documents | Stores document content, title, status, author, and category. |
| tags | Stores reusable document tags. |
| document_tags | Junction table implementing the many-to-many relationship between documents and tags. |

### Relationships

- One user can create many documents (one-to-many).
- One category can contain many documents (one-to-many).
- One document can have many tags.
- One tag can belong to many documents (many-to-many).

The `document_tags` table manages the many-to-many relationship.

### Normalization

The database follows Third Normal Form (3NF):

- Each table has a primary key.
- Each column stores an individual attribute.
- User, category, and tag information is stored separately.
- Relationships are maintained using foreign keys.
- The junction table prevents duplication when associating documents with tags.

### Entity Relationship Diagram

The ERD source is available in:

`docs/erd.md`

It describes all five tables, their columns, keys, relationships, and cardinalities.

## 7. Sample Data

The database contains:

| Table | Records |
|---|---:|
| Users | 5 |
| Categories | 5 |
| Tags | 10 |
| Documents | 20 |
| Document Tags | 26 |

## 8. Analytical SQL Queries

The `database/queries.sql` file contains five analytical queries:

1. Count documents created by each user.
2. Count documents in each category.
3. Find the most frequently used tags.
4. Find users who created more than three documents using `HAVING`.
5. Count published and draft documents in each category.

These queries use JOIN operations, aggregate functions, GROUP BY, and HAVING.

To execute the queries:

```bash
psql -U postgres -d knowledge_base -f database/queries.sql
```

## 9. Indexing and Performance Analysis

The following indexes were created:

| Index | Purpose |
|---|---|
| idx_documents_author_id | Speeds up searching documents by author. |
| idx_documents_category_id | Speeds up searching documents by category. |
| idx_documents_status | Helps filter documents by status. |
| idx_document_tags_tag_id | Speeds up searching documents associated with a tag. |

### Query selected for analysis

```sql
EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE author_id = 1;
```

### Before and after indexing

Before adding the indexes, PostgreSQL used a Sequential Scan to retrieve matching documents.

After adding the indexes, PostgreSQL continued to use a Sequential Scan.

This is expected because the documents table contains only 20 records. For a small table, scanning all rows can be more efficient than using an index.

The measured execution time after indexing was approximately 0.030 ms.

The indexes are intended to improve performance as the database grows. However, the test did not demonstrate a faster execution plan for this small dataset.

Execution times and query plans may vary depending on the machine and database statistics.

## 10. Python and PostgreSQL Connection

The Python script is located at:

`scripts/connect_db.py`

It performs the following operations:

- Reads database configuration from `.env`.
- Connects to PostgreSQL using psycopg.
- Reads the analytical queries from `database/queries.sql`.
- Executes all five queries.
- Displays column names and query results.
- Handles database and file operation errors.
- Closes the database connection properly.

Run the script using:

```bash
uv run python scripts/connect_db.py
```

## 11. Project Files

- `database/schema.sql` – Database table definitions and constraints.
- `database/seed.sql` – Sample data.
- `database/queries.sql` – Analytical SQL queries.
- `database/indexes.sql` – Database indexes.
- `docs/erd.md` – Entity Relationship Diagram source.
- `scripts/connect_db.py` – Python database connection and query execution script.
- `.env.example` – Example environment configuration.
- `README.md` – Project documentation.
## 12. Detailed EXPLAIN ANALYZE Results

### Query selected for analysis

The following query was selected to analyze database performance when retrieving documents by author:

```sql
EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE author_id = 1;
```

### Before creating the index

The index `idx_documents_author_id` was dropped before running the test.

Execution plan:

```text
Seq Scan on documents
(cost=0.00..1.25 rows=1 width=1006)
(actual time=0.031..0.033 rows=6.00 loops=1)

Filter: (author_id = 1)
Rows Removed by Filter: 14
Buffers: shared hit=1
```

### After creating the index

The following index was created:

```sql
CREATE INDEX idx_documents_author_id
ON documents(author_id);
```

Execution plan:

```text
Seq Scan on documents
(cost=0.00..1.25 rows=1 width=1006)
(actual time=0.016..0.019 rows=6.00 loops=1)

Filter: (author_id = 1)
Rows Removed by Filter: 14
Buffers: shared hit=1
```

### Comparison and conclusion

PostgreSQL continued using a Sequential Scan after the index was created.

This is expected because the documents table contains only 20 records. For a small table, scanning all rows can be more efficient than using an index.

Although the measured execution time was lower in the second test, this difference does not prove that the index improved performance because execution times can fluctuate between runs.

The index remains useful for potential future growth when the database contains more documents.

## 13. Conclusion

This project establishes the relational database foundation for the Knowledge Base / Support Docs API. It demonstrates database design, normalization, SQL queries, indexing, sample data management, and Python connectivity with PostgreSQL.
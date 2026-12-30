# Knowledge Base API (Django)

## Project Description
A Django backend project for managing documents, categories, and tags using PostgreSQL.

## Technologies
- Python
- Django
- Django REST Framework
- PostgreSQL
- Django Debug Toolbar

## Project Structure
- `config/` – Django project configuration.
- `documents/` – Document, Category, and Tag models and application logic.
- `templates/` – HTML templates.
- `static/` – Static files.
- `screenshots/` – Debug Toolbar screenshots.
- `manage.py` – Django management commands.

## Installation and Setup

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd kb_api
```

### 2. Create and Activate Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```powershell
python -m pip install -r requirements.txt
python -m pip install django-debug-toolbar
```

### 4. Configure Environment Variables

Copy the example file:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your own secret key and PostgreSQL credentials.

### 5. Create PostgreSQL Database

Create a PostgreSQL database named:

`knowledge_base`

Make sure the database credentials in `.env` match your PostgreSQL configuration.

### 6. Apply Migrations
```powershell
python manage.py migrate
```

### 7. Create Superuser
```powershell
python manage.py createsuperuser
```

### 8. Seed Database
```powershell
python manage.py seed_database
```

Run the seed command once to create the sample data.

### 9. Run Development Server
```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Main Features
- Document, Category, and Tag models.
- Django Admin configuration.
- Sample data seeding.
- ORM practice queries.
- Query optimization using `select_related()` and `prefetch_related()`.
- Django Debug Toolbar for SQL query inspection.

## Query Optimization Results

| Version | Queries | Execution Time |
|---|---:|---:|
| Unoptimized | 3001 | 1129.68 ms |
| Optimized | 2 | 40.23 ms |

## Screenshots

See the `screenshots/` folder for the unoptimized and optimized SQL query results.

## Security
- Environment variables are stored in `.env`.
- `.env` and `.venv/` are excluded through `.gitignore`.
- Never commit passwords or secret keys.

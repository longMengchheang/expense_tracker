# Expense Tracker - Dual-Backend Architecture

This is a full-stack expense tracker application featuring a **dual-backend architecture**:

- **Django Backend** (port 8001) - Serves the web frontend with HTML templates
- **FastAPI Backend** (port 8000) - Provides REST API endpoints for data operations

Both backends run simultaneously and communicate with each other via HTTP requests.

## Project Structure

```
expense_tracker_django/
├── fastapi_backend.py      # FastAPI backend (single file at root)
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── db.sqlite3             # SQLite database
├── expense_tracker/       # Django project settings
│   ├── __init__.py
│   ├── settings.py        # Django configuration
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI entry point
│   └── asgi.py            # ASGI entry point
└── expenses/              # Django app
    ├── __init__.py
    ├── apps.py            # App configuration
    ├── urls.py            # URL routing
    ├── views.py           # Views calling FastAPI
    ├── templates/expenses/
    │   ├── base.html
    │   ├── expense_list.html
    │   ├── add_expense.html
    │   ├── expense_detail.html
    │   └── delete_expense.html
    └── static/expenses/
        └── style.css     # CSS styles
```

## Prerequisites

- Python 3.8+
- Django
- FastAPI and Uvicorn
- PostgreSQL (optional, for production)

All dependencies are listed in `requirements.txt`.

## Installation

### 1. Install All Dependencies

```bash
cd expense_tracker_django
pip install -r requirements.txt
```

The `requirements.txt` file includes both Django and FastAPI dependencies.

### 2. Configure Database (Django)

```bash
python manage.py migrate
```

### 3. Configure FastAPI URL

In `expense_tracker/settings.py`, ensure the FastAPI URL is configured:

```python
FASTAPI_BASE_URL = 'http://localhost:8000'
```

## Running the Application

Both backends must run simultaneously in separate terminals.

### FastAPI Backend (Port 8000)

```bash
cd expense_tracker_django
uvicorn fastapi_backend:app --reload --port 8000
```

**Features:**
- RESTful API endpoints for CRUD operations
- Automatic API documentation at http://localhost:8000/docs
- OpenAPI schema available at http://localhost:8000/openapi.json

### Django Backend (Port 8001)

```bash
cd expense_tracker_django
python manage.py runserver 8001
```

**Features:**
- Serves HTML templates for the web interface
- Handles user sessions
- Communicates with FastAPI for data operations
- Responsive, modern UI with toast notifications

### Access URLs

| Service | URL |
|---------|-----|
| Django Web UI | http://127.0.0.1:8001 |
| FastAPI Docs (Swagger) | http://127.0.0.1:8000/docs |
| FastAPI OpenAPI Schema | http://127.0.0.1:8000/openapi.json |

## API Integration

The Django frontend communicates with the FastAPI backend via HTTP requests:

| Django View | HTTP Method | FastAPI Endpoint | Action |
|-------------|-------------|------------------|--------|
| expense_list | GET | `/expenses` | Get all expenses |
| add_expense | POST | `/expenses` | Create new expense |
| expense_detail | GET | `/expenses/{id}` | Get single expense |
| delete_expense | DELETE | `/expenses/{id}` | Delete expense |

## Features

- ✅ View all expenses with total calculation
- ✅ Add new expenses
- ✅ View expense details
- ✅ Delete expenses with confirmation
- ✅ Responsive, modern UI
- ✅ Error handling and user notifications
- ✅ Interactive API documentation (FastAPI)

## Troubleshooting

### Connection Error
If you see "Cannot connect to backend", make sure:
1. FastAPI is running on port 8000
2. `FASTAPI_BASE_URL` in settings.py matches your FastAPI URL

### Database Error (FastAPI)
If using PostgreSQL, make sure the database exists:
```sql
CREATE DATABASE expense_tracker;
```

And the `expenses` table is created (FastAPI handles this automatically with SQLAlchemy models).

## Quick Start Summary

```bash
# Terminal 1 - FastAPI Backend
cd expense_tracker_django
uvicorn fastapi_backend:app --reload --port 8000

# Terminal 2 - Django Frontend
cd expense_tracker_django
python manage.py runserver 8001
```

Then visit: **http://127.0.0.1:8001**

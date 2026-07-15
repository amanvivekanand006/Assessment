# Backend Assignment

## Overview

This project implements a reconciliation system that compares records from two different systems (System A and System B), identifies disagreements, and exposes the results through a REST API. A simple React frontend is included to display disagreements with filtering and sorting capabilities.

The solution is built using **Django**, **Django REST Framework**, **React**, and **SQLite**.

---

# Tech Stack

## Backend

- Python 3.12
- Django
- Django REST Framework
- SQLite

## Frontend

- React
- Axios

---

# Features

### CSV Import

- Imports Locations
- Imports System A records
- Imports System B records

### Dirty Data Handling

The importer does not silently discard invalid records.

Instead, invalid records are stored with:

- `is_valid`
- `import_error`

This allows invalid rows to be reviewed later instead of being lost.

---

### Comparison Logic

The system detects the following disagreements:

- Missing in System B
- Invalid Reference
- Duplicate Entry
- Value Mismatch

---

### REST API

The backend exposes a single endpoint:

```
GET /api/disagreements/
```

Supported query parameters:

| Parameter | Description |
|------------|-------------|
| reason | Filter by disagreement reason |
| sort | Sort results by field |
| org | Filter by organization |

Example:

```
GET /api/disagreements/?reason=Value Mismatch&sort=-system_a_value&org=ORG-A
```

---

### React Dashboard

The frontend provides:

- Disagreement table
- Filter by disagreement type
- Filter by organization
- Sort disagreements

---

# Project Structure

```
Backend/
│
├── App/
│   ├── management/
│   │    └── commands/
│   │         └── import_csv.py
│   │
│   ├── services/
│   │    └── comparison_service.py
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── admin.py
│
├── csv_files/
│
├── manage.py
│
└── db.sqlite3

Frontend/
│
├── src/
│   ├── api/axios_instance
│   ├── components/
│   │         ├──css/Dashboard.css
│   │         ├──Dashboard.jsx
│   │
│   └── ...
```

---

# Setup Instructions

## Backend

Create virtual environment

```
virtualenv env
```

Activate environment

Windows

```
env\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Run migrations

```
python manage.py migrate
```

Import CSV data

```
python manage.py import_csv
```

Start server

```
python manage.py runserver
```

Backend runs at

```
http://127.0.0.1:8000
```

---

## Frontend

Install dependencies

```
npm install
```

Run

```
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# Running Tests

Run

```
python manage.py test
```

The test suite covers:

- Missing in System B
- Invalid Reference
- Duplicate Entry
- Value Mismatch

---

# Assumptions

- `record_id` uniquely identifies a record in System A.
- `record_ref` in System B refers to `record_id` in System A.
- Dirty records should not be discarded.
- Duplicate entries are treated as disagreements.
- Missing values are stored and reported instead of causing import failures.

---

# Design Decisions

### Why use a Service Layer?

All comparison logic is placed inside `comparison_service.py`.

This keeps:

- Views focused on HTTP handling.
- Business logic reusable.
- Easier unit testing.

---

### Why use `update_or_create()` during CSV import?

This allows the import command to be safely executed multiple times without creating duplicate records.

---

### Why normalize record references?

System B contains inconsistent record references such as:

```
REC-1034
rec1034
 REC - 1034
```

These are normalized before comparison to improve matching accuracy.

---

### Why store invalid rows?

Instead of skipping invalid data, rows are stored with:

- `is_valid = False`
- `import_error`

This preserves all imported data and makes debugging easier.

---

# What I Would Improve With More Time

If given additional time, I would:

- Add pagination to the API.
- Improve API documentation using Swagger/OpenAPI.
- Move filtering and sorting completely into the service layer using reusable filter classes.
- Improve duplicate detection with optimized database queries.
- Add Docker support.
- Improve frontend UI responsiveness.

---

# AI Usage

AI was used as a development assistant to:

- Discuss architecture choices.
- Review comparison logic.
- Improve code structure.
- Generate documentation.
- Explain Django concepts during development.


---

# Submission Checklist

- ✅ Django Models
- ✅ CSV Import
- ✅ Dirty Data Handling
- ✅ Comparison Logic
- ✅ REST API
- ✅ Filtering
- ✅ Sorting
- ✅ React Frontend
- ✅ Unit Tests
- ✅ Documentation

---

# Author

Aman Vivekanand
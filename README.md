# CampusHub — University Campus Management System
Academic Track 1 project using Python, Flask, SQLite, HTML, CSS and Bootstrap.

## Quick start
Python 3.10+ required.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed.py
python run.py
```
Open http://127.0.0.1:5000

## Features
- Dashboard with aggregate KPIs and popular-event query
- Event listing and participant registration
- Venue inventory
- Venue booking with time-overlap validation
- JSON endpoints: `/health`, `/api/summary`
- PK/FK, UNIQUE, CHECK constraints, indexes, and transaction handling

## Tests
`pytest -q`

## Database
`app/schema.py` defines five relational tables: users, venues, events, bookings, event_registrations. The SQLite file is created automatically. Set `DATABASE_PATH` to override its location.

## Demo users
Alice Chen, Brian Lee, Carol Kim, David Wong, Admin User. Authentication is intentionally outside this academic prototype.

## Scope and security
This is a course prototype, not a production system. It omits real authentication, authorization, CSRF protection, approval workflow, and notifications. Do not deploy with the development secret key.

## Suggested contribution allocation
person1: requirements, architecture, ERD.
person2: schema, constraints, indexes, SQL.
person3: Flask routes, service layer, API.
person4: frontend templates and styling.
person5: tests, evaluation, report, presentation.
Edit this statement to match actual work performed.

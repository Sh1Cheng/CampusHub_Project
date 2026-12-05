# CampusHub: University Campus Management System

## Abstract
CampusHub is a database-centered web application for university event, venue, registration, and booking management. It uses Flask and SQLite to demonstrate relational modeling, integrity constraints, transaction processing, indexing, and analytical SQL.

## 1. Group Information
Five members. Complete each member's name and undergraduate major:
- person1 — [Name], [Major]
- person2 — [Name], [Major]
- person3 — [Name], [Major]
- person4 — [Name], [Major]
- person5 — [Name], [Major]

## 2. Contribution Statement
person1: requirements, coordination, architecture, ER model.
person2: schema, constraints, indexes, SQL queries.
person3: Flask routes, service layer, transaction logic, API.
person4: page templates, navigation, styling, user workflows.
person5: tests, evaluation, report integration, video and slides.
This proposed allocation must be edited to reflect actual work.

## 3. Project Overview
Universities coordinate events, rooms, clubs, and student participation. Disconnected spreadsheets make venue availability difficult to verify and event demand hard to analyze. CampusHub centralizes event browsing, registration, venue inventory, and room booking requests. Target users are students, organizers, and administrators.

## 4. Technical Design
The application uses a three-layer architecture. The presentation layer is server-rendered HTML styled with Bootstrap. Flask routes and service functions implement business logic. SQLite provides persistent relational storage. Transaction-aware services use BEGIN IMMEDIATE before capacity or venue-conflict checks. Foreign-key enforcement is enabled on database connections.

## 5. Database Design
Five tables: users, venues, events, bookings, and event_registrations. The associative event_registrations entity resolves the many-to-many relationship between users and events. Primary and foreign keys provide identity and referential integrity. UNIQUE constraints prevent duplicate emails, venue names, and user-event pairs. CHECK constraints validate roles, statuses, positive capacities, and time ordering. Indexes cover event start time, venue/time lookups, and registrations by event/status or user. See docs/ERD.md.

## 6. Implementation
Dashboard: KPI aggregates and popular-event ranking via LEFT JOIN and GROUP BY. Event registration: verifies event status, duplicate registration and capacity, then commits atomically. Venue booking: checks active venue, time ordering, and overlaps with pending/approved bookings or published events. API endpoints provide health and summary JSON. SQL uses parameterized statements.

## 7. Evaluation and Results
The included automated tests cover health, dashboard rendering, successful registration, capacity enforcement, and duplicate-registration rejection. Run `pytest -q` and include the actual output and environment. Suggested experiments: inspect EXPLAIN QUERY PLAN; scale synthetic rows to 1k, 10k and 100k; measure median latency over 30 runs after warm-up; test overlapping and non-overlapping booking slots. Do not claim speedups unless measured.

## 8. Challenges and Lessons Learned
Capacity and time-slot consistency are important. A check-then-insert workflow can overbook without transaction control, so validation and writes occur inside an explicit transaction. The associative entity models many-to-many participation, while indexes target common query predicates.

## 9. Limitations and Future Work
No production authentication, role-based authorization, CSRF protection, email notifications, payment processing, or booking approval interface. Future work includes password hashing, authorization, approval workflow, calendar integration, pagination, audit logs, and load testing.

## 10. Deliverable Links
Repository: [Insert GitHub URL]
Video: [Insert accessible video URL]
Report filename: XXXX-report.pdf

## References
1. SQLite Documentation: https://www.sqlite.org/docs.html
2. Flask Documentation: https://flask.palletsprojects.com/
3. Bootstrap Documentation: https://getbootstrap.com/docs/
4. Python Documentation: https://docs.python.org/3/

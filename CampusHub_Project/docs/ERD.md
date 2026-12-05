# ER Model
```mermaid
erDiagram
 USERS ||--o{ EVENTS : organizes
 VENUES ||--o{ EVENTS : hosts
 USERS ||--o{ BOOKINGS : requests
 VENUES ||--o{ BOOKINGS : receives
 EVENTS ||--o{ EVENT_REGISTRATIONS : has
 USERS ||--o{ EVENT_REGISTRATIONS : joins
 USERS { int user_id PK string full_name string email UK string role }
 VENUES { int venue_id PK string venue_name UK string building int capacity }
 EVENTS { int event_id PK int organizer_id FK int venue_id FK string title datetime start_time datetime end_time int capacity }
 BOOKINGS { int booking_id PK int venue_id FK int requester_id FK datetime start_time datetime end_time string purpose }
 EVENT_REGISTRATIONS { int registration_id PK int event_id FK int user_id FK datetime registered_at string status }
```
`event_registrations` resolves the many-to-many relationship between users and events.

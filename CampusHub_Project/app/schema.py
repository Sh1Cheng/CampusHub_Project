import sqlite3
from pathlib import Path
SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS users(
 user_id INTEGER PRIMARY KEY AUTOINCREMENT,
 full_name TEXT NOT NULL,
 email TEXT NOT NULL UNIQUE,
 role TEXT NOT NULL DEFAULT 'student' CHECK(role IN ('student','organizer','admin')),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS venues(
 venue_id INTEGER PRIMARY KEY AUTOINCREMENT,
 venue_name TEXT NOT NULL UNIQUE,
 building TEXT NOT NULL,
 capacity INTEGER NOT NULL CHECK(capacity>0),
 venue_type TEXT NOT NULL DEFAULT 'classroom',
 is_active INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1))
);
CREATE TABLE IF NOT EXISTS events(
 event_id INTEGER PRIMARY KEY AUTOINCREMENT,
 title TEXT NOT NULL, description TEXT,
 organizer_id INTEGER NOT NULL, venue_id INTEGER NOT NULL,
 start_time TEXT NOT NULL, end_time TEXT NOT NULL,
 capacity INTEGER NOT NULL CHECK(capacity>0),
 status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('draft','published','cancelled','completed')),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(organizer_id) REFERENCES users(user_id),
 FOREIGN KEY(venue_id) REFERENCES venues(venue_id),
 CHECK(end_time>start_time)
);
CREATE TABLE IF NOT EXISTS bookings(
 booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
 venue_id INTEGER NOT NULL, requester_id INTEGER NOT NULL,
 start_time TEXT NOT NULL, end_time TEXT NOT NULL, purpose TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','approved','rejected','cancelled')),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(venue_id) REFERENCES venues(venue_id),
 FOREIGN KEY(requester_id) REFERENCES users(user_id),
 CHECK(end_time>start_time)
);
CREATE TABLE IF NOT EXISTS event_registrations(
 registration_id INTEGER PRIMARY KEY AUTOINCREMENT,
 event_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
 registered_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 status TEXT NOT NULL DEFAULT 'registered' CHECK(status IN ('registered','cancelled','attended')),
 FOREIGN KEY(event_id) REFERENCES events(event_id),
 FOREIGN KEY(user_id) REFERENCES users(user_id),
 UNIQUE(event_id,user_id)
);
CREATE INDEX IF NOT EXISTS idx_events_start_time ON events(start_time);
CREATE INDEX IF NOT EXISTS idx_events_venue_time ON events(venue_id,start_time,end_time);
CREATE INDEX IF NOT EXISTS idx_bookings_venue_time ON bookings(venue_id,start_time,end_time);
CREATE INDEX IF NOT EXISTS idx_registrations_event_status ON event_registrations(event_id,status);
CREATE INDEX IF NOT EXISTS idx_registrations_user ON event_registrations(user_id);
"""
def init_db(path):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(path); c.execute("PRAGMA foreign_keys=ON")
    c.executescript(SCHEMA); c.commit(); c.close()

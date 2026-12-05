import sys,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from config import Config
from app.schema import init_db
p=Config.DATABASE; init_db(p)
c=sqlite3.connect(p); c.execute("PRAGMA foreign_keys=ON")
c.executescript("DELETE FROM event_registrations; DELETE FROM bookings; DELETE FROM events; DELETE FROM venues; DELETE FROM users;")
c.executemany("INSERT INTO users(full_name,email,role) VALUES (?,?,?)",[
 ("Alice Chen","alice@campus.edu","student"),("Brian Lee","brian@campus.edu","student"),
 ("Carol Kim","carol@campus.edu","organizer"),("David Wong","david@campus.edu","organizer"),
 ("Admin User","admin@campus.edu","admin")])
c.executemany("INSERT INTO venues(venue_name,building,capacity,venue_type) VALUES (?,?,?,?)",[
 ("Innovation Hall 101","Innovation Hall",80,"classroom"),("Main Auditorium","Central Building",300,"auditorium"),
 ("Study Room A","Library",12,"study room"),("Sports Hall","Recreation Center",150,"sports")])
c.executemany("""INSERT INTO events(title,description,organizer_id,venue_id,start_time,end_time,capacity,status)
 VALUES (?,?,?,?,?,?,?,?)""",[
 ("Database Systems Workshop","Hands-on SQL and data modeling.",3,1,"2026-12-03 14:00","2026-12-03 16:00",60,"published"),
 ("Campus Career Fair","Meet employers and alumni.",4,2,"2026-12-05 09:00","2026-12-05 17:00",250,"published"),
 ("Python Study Group","Collaborative Python practice.",3,3,"2026-12-07 18:00","2026-12-07 20:00",12,"published"),
 ("Winter Sports Day","Friendly campus sports event.",4,4,"2026-12-10 10:00","2026-12-10 15:00",120,"published")])
c.executemany("INSERT INTO event_registrations(event_id,user_id) VALUES (?,?)",[(1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(4,2)])
c.commit(); c.close(); print("Seed data loaded:",p)

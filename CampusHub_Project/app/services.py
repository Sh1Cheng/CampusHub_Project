def register_for_event(db,event_id,user_id):
    db.execute("BEGIN IMMEDIATE")
    try:
        event=db.execute("SELECT capacity,status FROM events WHERE event_id=?",(event_id,)).fetchone()
        if event is None: raise ValueError("Event not found.")
        if event["status"]!="published": raise ValueError("Only published events accept registrations.")
        old=db.execute("SELECT registration_id,status FROM event_registrations WHERE event_id=? AND user_id=?",(event_id,user_id)).fetchone()
        if old and old["status"]=="registered": raise ValueError("You are already registered for this event.")
        count=db.execute("SELECT COUNT(*) FROM event_registrations WHERE event_id=? AND status='registered'",(event_id,)).fetchone()[0]
        if count>=event["capacity"]: raise ValueError("Event is full.")
        if old:
            db.execute("UPDATE event_registrations SET status='registered',registered_at=CURRENT_TIMESTAMP WHERE registration_id=?",(old["registration_id"],))
        else:
            db.execute("INSERT INTO event_registrations(event_id,user_id) VALUES (?,?)",(event_id,user_id))
        db.commit()
    except Exception:
        db.rollback(); raise

def create_booking(db,venue_id,requester_id,start_time,end_time,purpose):
    if end_time<=start_time: raise ValueError("End time must be later than start time.")
    db.execute("BEGIN IMMEDIATE")
    try:
        venue=db.execute("SELECT venue_id FROM venues WHERE venue_id=? AND is_active=1",(venue_id,)).fetchone()
        if not venue: raise ValueError("Venue is unavailable.")
        conflict=db.execute("""SELECT booking_id FROM bookings
          WHERE venue_id=? AND status IN ('pending','approved')
          AND start_time < ? AND end_time > ? LIMIT 1""",(venue_id,end_time,start_time)).fetchone()
        event_conflict=db.execute("""SELECT event_id FROM events
          WHERE venue_id=? AND status='published'
          AND start_time < ? AND end_time > ? LIMIT 1""",(venue_id,end_time,start_time)).fetchone()
        if conflict or event_conflict: raise ValueError("The venue already has a booking or event in that time range.")
        cur=db.execute("INSERT INTO bookings(venue_id,requester_id,start_time,end_time,purpose) VALUES (?,?,?,?,?)",(venue_id,requester_id,start_time,end_time,purpose))
        db.commit(); return cur.lastrowid
    except Exception:
        db.rollback(); raise

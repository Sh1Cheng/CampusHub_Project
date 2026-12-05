from flask import Blueprint,current_app,render_template,request,redirect,url_for,flash,jsonify
from .services import register_for_event,create_booking
bp=Blueprint("main",__name__)
def db(): return current_app.get_db()

@bp.route("/")
def dashboard():
    c=db()
    stats={"users":c.execute("SELECT COUNT(*) FROM users").fetchone()[0],
           "venues":c.execute("SELECT COUNT(*) FROM venues WHERE is_active=1").fetchone()[0],
           "events":c.execute("SELECT COUNT(*) FROM events WHERE status='published'").fetchone()[0],
           "registrations":c.execute("SELECT COUNT(*) FROM event_registrations WHERE status='registered'").fetchone()[0]}
    popular=c.execute("""SELECT e.title,COUNT(r.registration_id) registrations
       FROM events e LEFT JOIN event_registrations r ON e.event_id=r.event_id AND r.status='registered'
       GROUP BY e.event_id ORDER BY registrations DESC,e.title LIMIT 5""").fetchall()
    return render_template("dashboard.html",stats=stats,popular=popular)

@bp.route("/events")
def events():
    rows=db().execute("""SELECT e.*,u.full_name organizer,v.venue_name,
       (SELECT COUNT(*) FROM event_registrations r WHERE r.event_id=e.event_id AND r.status='registered') registered
       FROM events e JOIN users u ON e.organizer_id=u.user_id JOIN venues v ON e.venue_id=v.venue_id ORDER BY e.start_time""").fetchall()
    return render_template("events.html",events=rows)

@bp.route("/events/<int:event_id>/register",methods=["POST"])
def event_register(event_id):
    try:
        register_for_event(db(),event_id,request.form.get("user_id",type=int))
        flash("Registration completed.","success")
    except (ValueError,TypeError) as e: flash(str(e),"danger")
    return redirect(url_for("main.events"))

@bp.route("/venues")
def venues():
    rows=db().execute("SELECT * FROM venues ORDER BY building,venue_name").fetchall()
    return render_template("venues.html",venues=rows)

@bp.route("/bookings",methods=["GET","POST"])
def bookings():
    c=db()
    if request.method=="POST":
        try:
            create_booking(c,int(request.form["venue_id"]),int(request.form["requester_id"]),
              request.form["start_time"],request.form["end_time"],request.form["purpose"])
            flash("Booking request submitted.","success")
        except (ValueError,KeyError) as e: flash(str(e),"danger")
        return redirect(url_for("main.bookings"))
    rows=c.execute("""SELECT b.*,v.venue_name,u.full_name requester FROM bookings b
      JOIN venues v ON b.venue_id=v.venue_id JOIN users u ON b.requester_id=u.user_id ORDER BY b.created_at DESC""").fetchall()
    users=c.execute("SELECT user_id,full_name FROM users ORDER BY full_name").fetchall()
    venues=c.execute("SELECT venue_id,venue_name FROM venues WHERE is_active=1 ORDER BY venue_name").fetchall()
    return render_template("bookings.html",bookings=rows,users=users,venues=venues)

@bp.route("/api/summary")
def api_summary():
    c=db()
    daily=c.execute("SELECT substr(start_time,1,10) day,COUNT(*) total FROM events GROUP BY day ORDER BY day").fetchall()
    return jsonify({"stats":{"users":c.execute("SELECT COUNT(*) FROM users").fetchone()[0],
      "venues":c.execute("SELECT COUNT(*) FROM venues WHERE is_active=1").fetchone()[0],
      "events":c.execute("SELECT COUNT(*) FROM events").fetchone()[0],
      "registrations":c.execute("SELECT COUNT(*) FROM event_registrations WHERE status='registered'").fetchone()[0]},
      "events_by_day":[dict(x) for x in daily]})

@bp.route("/health")
def health():
    db().execute("SELECT 1")
    return jsonify({"status":"ok","database":"connected"})

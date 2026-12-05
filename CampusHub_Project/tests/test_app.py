def test_health(client):
    r=client.get("/health"); assert r.status_code==200 and r.json["status"]=="ok"
def test_dashboard(client):
    r=client.get("/"); assert r.status_code==200 and b"CampusHub" in r.data
def test_registration(client):
    r=client.post("/events/1/register",data={"user_id":1},follow_redirects=True)
    assert r.status_code==200 and b"Registration completed" in r.data
def test_capacity(app):
    from app.services import register_for_event
    with app.app_context():
        d=app.get_db(); register_for_event(d,1,1)
        try: register_for_event(d,1,2); assert False
        except ValueError as e: assert "full" in str(e).lower()
def test_duplicate(app):
    from app.services import register_for_event
    with app.app_context():
        d=app.get_db(); register_for_event(d,1,1)
        try: register_for_event(d,1,1); assert False
        except ValueError as e: assert "already registered" in str(e).lower()

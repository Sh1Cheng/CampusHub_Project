import pytest
from app import create_app
@pytest.fixture()
def app(tmp_path):
    app=create_app({"TESTING":True,"DATABASE":str(tmp_path/"test.db"),"SECRET_KEY":"test"})
    with app.app_context():
        d=app.get_db()
        d.execute("INSERT INTO users(full_name,email,role) VALUES ('Test Student','test@campus.edu','student')")
        d.execute("INSERT INTO users(full_name,email,role) VALUES ('Test Organizer','org@campus.edu','organizer')")
        d.execute("INSERT INTO venues(venue_name,building,capacity) VALUES ('Test Room','Building',10)")
        d.execute("""INSERT INTO events(title,organizer_id,venue_id,start_time,end_time,capacity,status)
          VALUES ('Test Event',2,1,'2026-12-01 10:00','2026-12-01 11:00',1,'published')""")
        d.commit()
    yield app
@pytest.fixture()
def client(app): return app.test_client()

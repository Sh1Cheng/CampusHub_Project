import sqlite3
from flask import Flask,g
from config import Config
from .schema import init_db

def create_app(test_config=None):
    app=Flask(__name__)
    app.config.from_object(Config)
    if test_config: app.config.update(test_config)
    with app.app_context(): init_db(app.config["DATABASE"])
    def get_db():
        if "db" not in g:
            g.db=sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory=sqlite3.Row
            g.db.execute("PRAGMA foreign_keys=ON")
        return g.db
    @app.teardown_appcontext
    def close_db(exception=None):
        conn=g.pop("db",None)
        if conn is not None: conn.close()
    app.get_db=get_db
    from .routes import bp
    app.register_blueprint(bp)
    return app

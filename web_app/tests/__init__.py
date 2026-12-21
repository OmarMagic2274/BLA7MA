
import os
from pathlib import Path

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def create_app(test_config=None):

    app = Flask(__name__)

    # Load local environment variables when available
    env_file = Path(__file__).resolve().parent.parent / ".env.local"

    if env_file.exists():
        try:
            from dotenv import load_dotenv
            load_dotenv(env_file)
        except ImportError:
            pass

    database_url = os.environ.get("DATABASE_URL") or "sqlite:///bla7ma.db"

    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql://", 1
        )

    app.config.update(
        SECRET_KEY=os.environ.get(
            "SECRET_KEY", "local-development-key"
        ),
        SQLALCHEMY_DATABASE_URI=database_url,
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    csrf.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."

    from web_app.auth import auth_bp
    from web_app.dashboard import dashboard_bp
    from web_app.cart_routes import cart_bp
    from web_app.menu_routes import menu_bp
    from web_app.orders import orders_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(orders_bp)

    from web_app import models

    with app.app_context():
        db.create_all()

    return app

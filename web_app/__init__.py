
import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def create_app(test_config=None):

    app = Flask(__name__)

    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or "local-development-key",
        SQLALCHEMY_DATABASE_URI="sqlite:///bla7ma.db",
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    csrf.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."

    # Import blueprints
    from web_app.auth import auth_bp
    from web_app.dashboard import dashboard_bp
    from web_app.cart_routes import cart_bp
    from web_app.menu_routes import menu_bp
    from web_app.orders import orders_bp

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(orders_bp)

    # Import models and create database tables
    from web_app import models

    with app.app_context():
        db.create_all()

    return app
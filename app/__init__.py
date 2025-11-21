from flask import Flask
from flask_login import LoginManager
from dotenv import load_dotenv
import os

from app.extensions import db, migrate
from app.configs import DevConf, ProdConf
from app.routes.main_bp import main_bp
from app.routes.auth_bp import auth_bp
from app.extensions import login_manager

load_dotenv()

isDev = os.getenv("FLASK_DEBUG")

def create_app():
    # APP FACTORY
    app = Flask(__name__)
    if isDev:
        app.config.from_object(DevConf)
    else:
        app.config.from_object(ProdConf)
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # REGISTER BP
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    return app
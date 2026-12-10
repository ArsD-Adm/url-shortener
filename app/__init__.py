
from flask import Flask
from pathlib import Path
import os

from . import models
from .routes import bp


def create_app():
    app = Flask(__name__)

    db_path = Path(__file__).resolve().parent.parent / "urls.db"
    app.config["DATABASE"] = str(db_path)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "dev-only-change-this-before-deployment"
    )

    models.initialize_database(app.config["DATABASE"])

    app.register_blueprint(bp)

    return app

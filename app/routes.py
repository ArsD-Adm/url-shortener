
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    jsonify,
    current_app,
    session,
    url_for
)
from werkzeug.security import generate_password_hash, check_password_hash
from urllib.parse import urlparse
from datetime import date
from functools import wraps
import secrets
import string
import re

from . import models


bp = Blueprint("main", __name__)


# -------------------------
# Login protection
# -------------------------

def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if "user_id" not in session:
            return redirect(url_for("main.login"))

        return view(**kwargs)

    return wrapped_view


# -------------------------
# Home
# -------------------------

@bp.route("/")
def home():
    return render_template("index.html")


# -------------------------
# User registration
# -------------------------

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        database_path = current_app.config["DATABASE"]

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", username):
            return render_template(
                "register.html",
                error="Username must be 3-30 characters and contain only letters, numbers, or underscores."
            )

        if len(password) < 8:
            return render_template(
                "register.html",
                error="Password must contain at least 8 characters."
            )

        password_hash = generate_password_hash(password)

        user_id = models.create_user(
            database_path,
            username,
            password_hash
        )

        if user_id is None:
            return render_template(
                "register.html",
                error="This username is already taken."
            )

        return redirect(url_for("main.login"))

    return render_template("register.html")


# -------------------------
# User login
# -------------------------

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        database_path = current_app.config["DATABASE"]

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = models.get_user_by_username(
            database_path,
            username
        )

        if user is None or not check_password_hash(user[2], password):
            return render_template(
                "login.html",
                error="Incorrect username or password."
            )

        session.clear()
        session["user_id"] = user[0]
        session["username"] = user[1]

        return redirect(url_for("main.dashboard"))

    return render_template("login.html")


# -------------------------
# User logout
# -------------------------

@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("main.home"))


# -------------------------
# Dashboard
# -------------------------

@bp.route("/dashboard")
@login_required
def dashboard():
    database_path = current_app.config["DATABASE"]
    user_id = session["user_id"]

    urls = models.get_all_urls(
        database_path,
        user_id
    )

    total_links = len(urls)
    total_clicks = sum(url[2] for url in urls)

    return render_template(
        "dashboard.html",
        urls=urls,
        total_links=total_links,
        total_clicks=total_clicks,
        host_url=request.host_url
    )


# -------------------------
# URL shortening
# -------------------------

@bp.route("/shorten", methods=["POST"])
@login_required
def shorten():
    database_path = current_app.config["DATABASE"]
    user_id = session["user_id"]

    long_url = request.form.get("long_url", "").strip()
    custom_code = request.form.get("custom_code", "").strip()
    expiration_date = request.form.get("expiration_date", "").strip()

    parsed_url = urlparse(long_url)

    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.hostname
    ):
        return jsonify({
            "error": "Please enter a valid URL."
        }), 400

    if expiration_date:
        try:
            parsed_date = date.fromisoformat(expiration_date)

            if parsed_date < date.today():
                return jsonify({
                    "error": "Expiration date cannot be in the past."
                }), 400

        except ValueError:
            return jsonify({
                "error": "Invalid expiration date."
            }), 400
    else:
        expiration_date = None

    if custom_code:
        if not re.fullmatch(r"[A-Za-z0-9_-]{3,30}", custom_code):
            return jsonify({
                "error": "Custom alias must be 3-30 characters and contain only letters, numbers, hyphens, or underscores."
            }), 400

        success = models.create_url(
            database_path,
            custom_code,
            long_url,
            expiration_date,
            user_id
        )

        if not success:
            return jsonify({
                "error": "This custom alias is already taken."
            }), 409

        short_code = custom_code

    else:
        characters = string.ascii_letters + string.digits

        while True:
            short_code = "".join(
                secrets.choice(characters) for _ in range(6)
            )

            success = models.create_url(
                database_path,
                short_code,
                long_url,
                expiration_date,
                user_id
            )

            if success:
                break

    short_url = request.host_url + short_code

    return jsonify({
        "short_url": short_url
    })


# -------------------------
# Delete URL
# -------------------------

@bp.route("/delete/<short_code>", methods=["POST"])
@login_required
def delete_link(short_code):
    database_path = current_app.config["DATABASE"]
    user_id = session["user_id"]

    success = models.delete_url(
        database_path,
        short_code,
        user_id
    )

    if not success:
        return "Short link not found.", 404

    return redirect(url_for("main.dashboard"))


# -------------------------
# Redirect short URL
# -------------------------

@bp.route("/<short_code>")
def redirect_to_original(short_code):
    database_path = current_app.config["DATABASE"]

    result = models.get_url_by_code(
        database_path,
        short_code
    )

    if result is None:
        return "Short link not found.", 404

    long_url, expiration_date = result

    if expiration_date and expiration_date < date.today().isoformat():
        return "This short link has expired.", 410

    models.increment_clicks(database_path, short_code)

    return redirect(long_url)


import sqlite3


def get_connection(database_path):
    return sqlite3.connect(database_path)


def initialize_database(database_path):
    with get_connection(database_path) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code TEXT NOT NULL UNIQUE,
                long_url TEXT NOT NULL,
                clicks INTEGER NOT NULL DEFAULT 0
            )
        """)

        columns = connection.execute(
            "PRAGMA table_info(urls)"
        ).fetchall()

        column_names = [column[1] for column in columns]

        if "clicks" not in column_names:
            connection.execute("""
                ALTER TABLE urls
                ADD COLUMN clicks INTEGER NOT NULL DEFAULT 0
            """)

        if "expires_at" not in column_names:
            connection.execute("""
                ALTER TABLE urls
                ADD COLUMN expires_at TEXT
            """)

        if "user_id" not in column_names:
            connection.execute("""
                ALTER TABLE urls
                ADD COLUMN user_id INTEGER
            """)


# -------------------------
# User operations
# -------------------------

def create_user(database_path, username, password_hash):
    try:
        with get_connection(database_path) as connection:
            cursor = connection.execute("""
                INSERT INTO users (username, password_hash)
                VALUES (?, ?)
            """, (username, password_hash))

            return cursor.lastrowid

    except sqlite3.IntegrityError:
        return None


def get_user_by_username(database_path, username):
    with get_connection(database_path) as connection:
        return connection.execute("""
            SELECT id, username, password_hash
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()


def get_user_by_id(database_path, user_id):
    with get_connection(database_path) as connection:
        return connection.execute("""
            SELECT id, username
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()


# -------------------------
# URL operations
# -------------------------

def get_all_urls(database_path, user_id):
    with get_connection(database_path) as connection:
        return connection.execute("""
            SELECT short_code, long_url, clicks, expires_at
            FROM urls
            WHERE user_id = ?
            ORDER BY id DESC
        """, (user_id,)).fetchall()


def get_url_by_code(database_path, short_code):
    with get_connection(database_path) as connection:
        return connection.execute("""
            SELECT long_url, expires_at
            FROM urls
            WHERE short_code = ?
        """, (short_code,)).fetchone()


def url_code_exists(database_path, short_code):
    with get_connection(database_path) as connection:
        result = connection.execute("""
            SELECT id
            FROM urls
            WHERE short_code = ?
        """, (short_code,)).fetchone()

    return result is not None


def create_url(database_path, short_code, long_url, expiration_date, user_id):
    try:
        with get_connection(database_path) as connection:
            connection.execute("""
                INSERT INTO urls (
                    short_code,
                    long_url,
                    expires_at,
                    user_id
                )
                VALUES (?, ?, ?, ?)
            """, (
                short_code,
                long_url,
                expiration_date,
                user_id
            ))

        return True

    except sqlite3.IntegrityError:
        return False


def delete_url(database_path, short_code, user_id):
    with get_connection(database_path) as connection:
        cursor = connection.execute("""
            DELETE FROM urls
            WHERE short_code = ?
            AND user_id = ?
        """, (short_code, user_id))

        return cursor.rowcount > 0


def increment_clicks(database_path, short_code):
    with get_connection(database_path) as connection:
        connection.execute("""
            UPDATE urls
            SET clicks = clicks + 1
            WHERE short_code = ?
        """, (short_code,))

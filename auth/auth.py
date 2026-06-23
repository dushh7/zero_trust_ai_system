# auth/auth.py

from database.db import get_connection
from auth.hash_utils import hash_password, verify_password

def register_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        hashed = hash_password(password)
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed)
        )
        conn.commit()
        return True, "User registered successfully"

    except Exception as e:
        return False, str(e)

    finally:
        conn.close()


def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    result = cursor.fetchone()

    conn.close()

    if not result:
        return False, "User not found"

    stored_password = result[0]

    if verify_password(password, stored_password):
        return True, "Login successful"
    else:
        return False, "Invalid credentials"
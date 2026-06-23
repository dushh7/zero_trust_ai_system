# database/db.py

import sqlite3
import os
from config.settings import DB_PATH


# =========================
# SAFE CONNECTION HANDLER
# =========================
def get_connection():
    try:
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        return conn

    except Exception as e:
        raise Exception(f"[DB ERROR] Connection failed: {e}")


# =========================
# DATABASE INITIALIZER (ZERO-TRUST SAFE)
# =========================
def init_db():

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # =========================
        # USERS TABLE
        # =========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
        """)

        # =========================
        # MESSAGES TABLE (FIXED TIMESTAMP)
        # =========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            receiver TEXT,
            message TEXT,
            encrypted_message TEXT,
            risk_level TEXT,
            timestamp TEXT
        )
        """)

        # =========================
        # AUDIT LOG TABLE
        # =========================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            details TEXT,
            timestamp TEXT
        )
        """)

        conn.commit()

        print("[DB STATUS] Initialization completed successfully")

    except Exception as e:
        if conn:
            conn.rollback()
        raise Exception(f"[DB ERROR] Initialization failed: {e}")

    finally:
        if conn:
            conn.close()


# =========================
# OPTIONAL: DB HEALTH CHECK
# =========================
def check_db():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()

        conn.close()

        return [t[0] for t in tables]

    except Exception as e:
        raise Exception(f"[DB ERROR] Health check failed: {e}")
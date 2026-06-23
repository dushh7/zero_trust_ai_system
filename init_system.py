# init_system.py

from database.db import init_db

def setup_system():
    print("🔧 Initializing Zero Trust System Database...")
    init_db()
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    setup_system()
import sqlite3
from werkzeug.security import generate_password_hash


DATABASE = "spendFlow.db"


def get_db():
    """Open a connection to the SQLite database.

    Sets row_factory for dict-like access and enables foreign key enforcement.
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create the database tables if they don't exist.

    Safe to call multiple times.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)

    # Create expenses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)

    conn.commit()
    conn.close()


def seed_db():
    """Insert sample data for development.

    Only inserts data if the database is empty (prevents duplicates).
    """
    conn = get_db()
    cursor = conn.cursor()

    # Check if users table already has data
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] > 0:
        conn.close()
        return  # Data already exists, skip seeding

    # Insert demo user
    demo_password_hash = generate_password_hash("demo123")
    cursor.execute("""
        INSERT INTO users (name, email, password_hash)
        VALUES (?, ?, ?)
    """, ("Demo User", "demo@spendFlow.com", demo_password_hash))

    # Get the demo user's ID
    cursor.execute("SELECT id FROM users WHERE email = 'demo@spendFlow.com'")
    demo_user_id = cursor.fetchone()[0]

    # Insert 8 sample expenses across categories
    sample_expenses = [
        (demo_user_id, 500.0, "Food", "2026-04-01", "Breakfast at cafe"),
        (demo_user_id, 200.0, "Transport", "2026-04-02", "Metro card recharge"),
        (demo_user_id, 1500.0, "Bills", "2026-04-03", "Electricity bill"),
        (demo_user_id, 800.0, "Health", "2026-04-04", "Pharmacy"),
        (demo_user_id, 600.0, "Entertainment", "2026-04-05", "Movie tickets"),
        (demo_user_id, 1200.0, "Shopping", "2026-04-06", "New shirt"),
        (demo_user_id, 300.0, "Other", "2026-04-07", "Miscellaneous"),
        (demo_user_id, 350.0, "Food", "2026-04-08", "Lunch at restaurant"),
    ]

    cursor.executemany("""
        INSERT INTO expenses (user_id, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
    """, sample_expenses)

    conn.commit()
    conn.close()

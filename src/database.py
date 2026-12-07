import sqlite3
from pathlib import Path

# Define the database location
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "brightline.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection

def initialize_database():
    connection = get_connection()

    try:
        # Create crossings table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS crossings (
                crossing_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                location TEXT NOT NULL
            )
        """)

        # Create events table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS events (
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                crossing_id INTEGER NOT NULL,
                equipment_id TEXT NOT NULL,
                event_type TEXT NOT NULL,
                description TEXT,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                status TEXT NOT NULL DEFAULT 'Active'
                    CHECK (status IN ('Active', 'Resolved')),
                FOREIGN KEY (crossing_id)
                    REFERENCES crossings(crossing_id)
            )
        """)

        # Create recommendations table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (
                recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id INTEGER NOT NULL,
                recommendation TEXT NOT NULL,
                source TEXT NOT NULL,
                review_status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK (review_status IN (
                        'Pending', 'Approved', 'Rejected'
                    )),
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                reviewed_at TEXT,
                FOREIGN KEY (event_id)
                    REFERENCES events(event_id)
            )
        """)

        connection.commit()

    finally:
        connection.close() 


def seed_crossings():
    connection = get_connection()

    crossings = [
        ("MIA-001", "Miami, FL"),
        ("FTL-001", "Fort Lauderdale, FL"),
        ("BOC-001", "Boca Raton, FL"),
        ("WPB-001", "West Palm Beach, FL"),
        ("ORL-001", "Orlando, FL")
    ]

    try:
        connection.executemany("""
            INSERT INTO crossings (name, location)
            VALUES (?, ?)
            ON CONFLICT(name) DO NOTHING
        """, crossings)

        connection.commit()

    finally:
        connection.close()

def get_crossings():
    connection = get_connection()

    try:
        crossings = connection.execute("""
            SELECT * FROM crossings
            ORDER BY crossing_id
        """).fetchall()

        return [dict(crossing) for crossing in crossings]

    finally:
        connection.close()

def add_event(crossing_id, equipment_id, event_type, description):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO events (
                crossing_id,
                equipment_id,
                event_type,
                description
            )
            VALUES (?, ?, ?, ?)
        """, (crossing_id, equipment_id, event_type, description))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close() 

def get_events(crossing_id):
    connection = get_connection()

    try:
        events = connection.execute("""
            SELECT * FROM events
            WHERE crossing_id = ?
            ORDER BY timestamp DESC, event_id DESC
        """, (crossing_id,)).fetchall()

        return [dict(event) for event in events]

    finally:
        connection.close() 

def save_recommendation(event_id, recommendation):
    connection = get_connection()

    try:
        existing = connection.execute("""
            SELECT recommendation_id
            FROM recommendations
            WHERE event_id = ?
            AND recommendation = ?
        """, (event_id, recommendation)).fetchone()

        if existing:
            return existing["recommendation_id"]

        cursor = connection.execute("""
            INSERT INTO recommendations (
                event_id,
                recommendation,
                source
            )
            VALUES (?, ?, ?)
        """, (event_id, recommendation, "Rule-based"))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close() 

def get_recommendations(crossing_id):
    connection = get_connection()

    try:
        recommendations = connection.execute("""
            SELECT recommendations.*, events.equipment_id
            FROM recommendations
            JOIN events
                ON recommendations.event_id = events.event_id
            WHERE events.crossing_id = ?
            ORDER BY recommendations.recommendation_id DESC
        """, (crossing_id,)).fetchall()

        return [dict(row) for row in recommendations]

    finally:
        connection.close() 

def review_recommendation(recommendation_id, status):

    if status not in ("Approved", "Rejected"):
        raise ValueError("Invalid review status.")

    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE recommendations
            SET review_status = ?,
                reviewed_at = CURRENT_TIMESTAMP
            WHERE recommendation_id = ?
            AND review_status = 'Pending'
        """, (status, recommendation_id))

        if cursor.rowcount == 0:
            raise ValueError(
                "Recommendation not found or already reviewed."
            )

        connection.commit()

    finally:
        connection.close() 

def resolve_event(event_id):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE events
            SET status = 'Resolved'
            WHERE event_id = ?
            AND status = 'Active'
        """, (event_id,))

        if cursor.rowcount == 0:
            raise ValueError(
                "Event not found or already resolved."
            )

        connection.commit()

    finally:
        connection.close() 


# Test the database connection
if __name__ == "__main__":
    initialize_database()
    seed_crossings()

    print("Database initialized successfully!")
    print("\nAvailable Crossings:")

    for crossing in get_crossings():
        print(crossing)  
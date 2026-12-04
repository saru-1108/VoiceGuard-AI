
import sqlite3
import json
from pathlib import Path


DATABASE_PATH = Path("data/voiceguard.db")


def get_connection():
    """Create a connection to the VoiceGuard database."""

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


def initialize_database():
    """Create the audit reports table if it does not exist."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT UNIQUE NOT NULL,
            audit_status TEXT NOT NULL,
            risk_score REAL NOT NULL,
            risk_category TEXT NOT NULL,
            report_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_audit_report(report):
    """Save or update an audit report."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO audit_reports (
            conversation_id,
            audit_status,
            risk_score,
            risk_category,
            report_json
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        report["conversation_id"],
        report["audit_status"],
        report["risk_score"],
        report["risk_category"],
        json.dumps(report)
    ))

    connection.commit()
    connection.close()


def get_audit_report(conversation_id):
    """Retrieve an audit report using its conversation ID."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT report_json
        FROM audit_reports
        WHERE conversation_id = ?
    """, (conversation_id,))

    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    return json.loads(result[0])


def get_all_audit_reports():
    """Retrieve all stored audit reports."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT report_json
        FROM audit_reports
        ORDER BY created_at DESC
    """)

    results = cursor.fetchall()

    connection.close()

    return [
        json.loads(row[0])
        for row in results
    ]

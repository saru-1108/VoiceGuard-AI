
import sqlite3
import json
from pathlib import Path


# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

DATABASE_PATH = Path("data/voiceguard.db")


def get_connection():
    """Create a connection to the VoiceGuard database."""

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# ==========================================
# 2. DATABASE INITIALIZATION
# ==========================================

def initialize_database():
    """Create the audit reports table and indexes."""

    connection = get_connection()

    try:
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

        # Index for conversation ID searches
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_conversation_id
            ON audit_reports(conversation_id)
        """)

        # Index for audit status filtering
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_status
            ON audit_reports(audit_status)
        """)

        # Index for sorting reports by creation time
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_created_at
            ON audit_reports(created_at, id)
        """)

        connection.commit()

    finally:
        connection.close()


# ==========================================
# 3. SAVE AUDIT REPORT
# ==========================================

def save_audit_report(report):
    """Save or update an audit report."""

    connection = get_connection()

    try:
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

    finally:
        connection.close()


# ==========================================
# 4. RETRIEVE ONE AUDIT REPORT
# ==========================================

def get_audit_report(conversation_id):
    """Retrieve an audit report using its conversation ID."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT report_json
            FROM audit_reports
            WHERE conversation_id = ?
        """, (conversation_id,))

        result = cursor.fetchone()

        if result is None:
            return None

        return json.loads(result[0])

    finally:
        connection.close()


# ==========================================
# 5. RETRIEVE ALL AUDIT REPORTS
# ==========================================

def get_all_audit_reports():
    """Retrieve all stored audit reports.

    Retained for compatibility with existing project modules.
    For the dashboard, prefer get_audit_reports_page().
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT report_json
            FROM audit_reports
            ORDER BY created_at DESC, id DESC
        """)

        results = cursor.fetchall()

        return [
            json.loads(row[0])
            for row in results
        ]

    finally:
        connection.close()


# ==========================================
# 6. GET AUDIT STATISTICS
# ==========================================

def get_audit_report_stats():
    """Calculate dashboard statistics directly in SQLite."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*),

                SUM(
                    CASE
                        WHEN audit_status = 'PASS'
                        THEN 1 ELSE 0
                    END
                ),

                SUM(
                    CASE
                        WHEN audit_status = 'REVIEW_REQUIRED'
                        THEN 1 ELSE 0
                    END
                ),

                SUM(
                    CASE
                        WHEN risk_category = 'LOW'
                        THEN 1 ELSE 0
                    END
                ),

                SUM(
                    CASE
                        WHEN risk_category = 'MEDIUM'
                        THEN 1 ELSE 0
                    END
                ),

                SUM(
                    CASE
                        WHEN risk_category = 'HIGH'
                        THEN 1 ELSE 0
                    END
                )

            FROM audit_reports
        """)

        result = cursor.fetchone()

        return {
            "total": result[0] or 0,
            "passed": result[1] or 0,
            "review_required": result[2] or 0,
            "low_risk": result[3] or 0,
            "medium_risk": result[4] or 0,
            "high_risk": result[5] or 0
        }

    finally:
        connection.close()


# ==========================================
# 7. SEARCH, FILTER AND PAGINATE REPORTS
# ==========================================

def get_audit_reports_page(
    search_query="",
    status_filter="ALL",
    limit=100,
    offset=0
):
    """Retrieve filtered audit reports one page at a time."""

    limit = max(1, int(limit))
    offset = max(0, int(offset))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        conditions = []
        parameters = []

        # Conversation ID search
        if search_query.strip():

            conditions.append(
                "conversation_id LIKE ?"
            )

            parameters.append(
                f"%{search_query.strip()}%"
            )

        # Audit status filter
        if status_filter != "ALL":

            conditions.append(
                "audit_status = ?"
            )

            parameters.append(status_filter)

        where_clause = ""

        if conditions:

            where_clause = (
                "WHERE " + " AND ".join(conditions)
            )

        # Count matching reports
        cursor.execute(
            f"""
            SELECT COUNT(*)
            FROM audit_reports
            {where_clause}
            """,
            parameters
        )

        total_matches = cursor.fetchone()[0]

        # Retrieve only the requested page
        cursor.execute(
            f"""
            SELECT report_json
            FROM audit_reports
            {where_clause}
            ORDER BY created_at DESC, id DESC
            LIMIT ? OFFSET ?
            """,
            parameters + [limit, offset]
        )

        results = cursor.fetchall()

        reports = [
            json.loads(row[0])
            for row in results
        ]

        return reports, total_matches

    finally:
        connection.close()

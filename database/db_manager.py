import sqlite3
import json

from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "code_detective.db"


def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS analyses (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                language TEXT NOT NULL,

                original_code TEXT NOT NULL,

                corrected_code TEXT,

                analysis_result TEXT NOT NULL,

                summary TEXT,

                created_at TEXT NOT NULL

            )
        """)

        connection.commit()


def save_analysis(language, original_code, result):

    with get_connection() as connection:

        cursor = connection.execute("""

            INSERT INTO analyses (

                language,
                original_code,
                corrected_code,
                analysis_result,
                summary,
                created_at

            )

            VALUES (?, ?, ?, ?, ?, ?)

        """, (

            language,

            original_code,

            result.get("corrected_code", ""),

            json.dumps(result),

            result.get("summary", ""),

            datetime.now().astimezone().isoformat(
                timespec="seconds"
            )

        ))

        connection.commit()

        return cursor.lastrowid


def get_all_analyses(search=""):

    with get_connection() as connection:

        if search:

            search_value = f"%{search}%"

            cursor = connection.execute("""

                SELECT id, language, original_code,
                       summary, created_at

                FROM analyses

                WHERE language LIKE ?
                   OR original_code LIKE ?
                   OR summary LIKE ?

                ORDER BY id DESC

            """, (
                search_value,
                search_value,
                search_value
            ))

        else:

            cursor = connection.execute("""

                SELECT id, language, original_code,
                       summary, created_at

                FROM analyses

                ORDER BY id DESC

            """)

        return [dict(row) for row in cursor.fetchall()]


def get_analysis_by_id(analysis_id):

    with get_connection() as connection:

        cursor = connection.execute("""

            SELECT *

            FROM analyses

            WHERE id = ?

        """, (analysis_id,))

        row = cursor.fetchone()

        if row:

            record = dict(row)

            record["analysis_result"] = json.loads(
                record["analysis_result"]
            )

            return record

        return None


def delete_analysis(analysis_id):

    with get_connection() as connection:

        cursor = connection.execute("""

            DELETE FROM analyses

            WHERE id = ?

        """, (analysis_id,))

        connection.commit()

        return cursor.rowcount > 0


def get_statistics():

    with get_connection() as connection:

        total = connection.execute("""

            SELECT COUNT(*) FROM analyses

        """).fetchone()[0]

        languages = connection.execute("""

            SELECT COUNT(DISTINCT language)
            FROM analyses

        """).fetchone()[0]

        return {
            "total_analyses": total,
            "languages_used": languages
        }
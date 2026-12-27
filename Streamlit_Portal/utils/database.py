"""Beginner-friendly SQLite database helper for supplementary SQL exploration.

Note:
    SQL and SQLite were NOT used in the original internship project.
    This module is a supplementary enhancement added during the portal rebuild
    to demonstrate simple SQL analysis on a single table built directly from
    the original Excel dataset.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "project_data.db"
TABLE_NAME = "citizen_services"
SQL_FILE_PATH = BASE_DIR / "sql" / "queries.sql"


BEGINNER_QUERIES: list[dict[str, Any]] = [
    {
        "id": "q1",
        "number": 1,
        "title": "Applications by District",
        "business_question": "Which Delhi districts received the highest and lowest total citizen service applications?",
        "concepts": ["SELECT", "SUM", "COUNT", "GROUP BY", "ORDER BY"],
        "sql": """SELECT
    "District",
    SUM("Applications Received") AS total_applications_received,
    SUM("Applications Completed") AS total_applications_completed,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "District"
ORDER BY total_applications_received DESC;""",
        "explanation": (
            "This query groups all 2,112 records by District, adds up the applications received "
            "and completed for each district, counts how many monthly service rows belong to each "
            "district (192 rows per district), and sorts the result from highest to lowest volume."
        ),
        "interpretation": (
            "North-West (114,357), West (105,269), and South-West (101,514) handle the highest "
            "application volumes, while Central (48,369) and New Delhi (39,622) record the lowest. "
            "High-demand districts may benefit most from capacity planning."
        ),
    },
    {
        "id": "q2",
        "number": 2,
        "title": "Applications by Service",
        "business_question": "Which digital citizen services experience the highest demand and digital adoption?",
        "concepts": ["SELECT", "SUM", "AVG", "COUNT", "GROUP BY", "ORDER BY"],
        "sql": """SELECT
    "Service",
    SUM("Applications Received") AS total_applications_received,
    ROUND(AVG("Digital Adoption %"), 2) AS avg_digital_adoption_pct,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "Service"
ORDER BY total_applications_received DESC;""",
        "explanation": (
            "This query groups rows by Service, sums total applications received, calculates the "
            "average Digital Adoption % rounded to two decimal places, counts records per service "
            "(264 rows each), and orders services by demand."
        ),
        "interpretation": (
            "Public Grievance Portal (189,623) and Birth & Death Certificate Portal (168,430) "
            "lead in total demand. Digital File Tracking shows the highest average digital adoption "
            "(87.28%), while Online Property Registration has the lowest (59.43%)."
        ),
    },
    {
        "id": "q3",
        "number": 3,
        "title": "Pending Applications",
        "business_question": "Which services have the largest backlog of pending applications?",
        "concepts": ["SELECT", "WHERE", "SUM", "GROUP BY", "ORDER BY"],
        "sql": """SELECT
    "Service",
    SUM("Pending Applications") AS total_pending_applications,
    SUM("Applications Received") AS total_applications_received
FROM citizen_services
WHERE "Pending Applications" > 0
GROUP BY "Service"
ORDER BY total_pending_applications DESC;""",
        "explanation": (
            "This query uses WHERE to filter only rows where Pending Applications is greater than 0, "
            "then groups by Service and adds up pending and received applications to highlight where "
            "backlogs are concentrated."
        ),
        "interpretation": (
            "Pending counts closely follow overall demand: Public Grievance Portal has the highest "
            "pending count (12,102), followed by Birth & Death Certificate Portal (10,542) and "
            "e-District Certificates (9,413). Total pending across all services is 57,527."
        ),
    },
    {
        "id": "q4",
        "number": 4,
        "title": "Average Processing Time",
        "business_question": "How long does each citizen service take to process on average, and how does SLA compliance compare?",
        "concepts": ["SELECT", "AVG", "COUNT", "GROUP BY", "ORDER BY"],
        "sql": """SELECT
    "Service",
    ROUND(AVG("Average Processing Days"), 2) AS avg_processing_days,
    ROUND(AVG("SLA Compliance %"), 2) AS avg_sla_compliance_pct,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "Service"
ORDER BY avg_processing_days DESC;""",
        "explanation": (
            "This query groups records by Service and uses AVG() to compute the mean processing "
            "time in days and mean SLA compliance percentage, sorted from slowest to fastest service."
        ),
        "interpretation": (
            "Online Property Registration (9.49 days) and RTI Online (7.97 days) have the longest "
            "average processing times, while Citizen Helpdesk Portal (3.11 days) and Digital File "
            "Tracking (3.98 days) are the fastest. Average SLA compliance stays between 91.3% and "
            "91.8% across services."
        ),
    },
    {
        "id": "q5",
        "number": 5,
        "title": "Monthly Application Records",
        "business_question": "How many records and applications were logged in each reporting month across 2024 and 2025?",
        "concepts": ["SELECT", "COUNT", "SUM", "GROUP BY", "ORDER BY"],
        "sql": """SELECT
    "Year",
    "Month",
    COUNT(*) AS record_count,
    SUM("Applications Received") AS total_applications_received,
    SUM("Applications Completed") AS total_applications_completed
FROM citizen_services
GROUP BY "Year", "Month"
ORDER BY "Year", MIN("Date");""",
        "explanation": (
            "This query groups data by Year and Month to verify monthly completeness (88 records "
            "per month = 11 districts x 8 services) and tracks total received and completed "
            "applications chronologically."
        ),
        "interpretation": (
            "Every month from January 2024 through December 2025 contains exactly 88 complete "
            "records. Monthly application volume trends steadily upward over both years, reflecting "
            "the dataset's ~7.8% year-over-year growth rule."
        ),
    },
]


def ensure_database(df: pd.DataFrame, force_rebuild: bool = False) -> Path:
    """Create the single-table SQLite database from the original Excel DataFrame."""
    DB_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists() and not force_rebuild:
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cur = conn.cursor()
                cur.execute(
                    "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name=?",
                    (TABLE_NAME,),
                )
                if cur.fetchone()[0] == 1:
                    cur.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
                    if cur.fetchone()[0] == len(df):
                        return DB_PATH
        except sqlite3.Error:
            pass

    export_df = df.copy()
    if "Date" in export_df.columns:
        export_df["Date"] = pd.to_datetime(export_df["Date"]).dt.strftime("%Y-%m-%d")

    with sqlite3.connect(DB_PATH) as conn:
        export_df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)

    return DB_PATH


def get_database_metadata(db_path: Path = DB_PATH) -> dict[str, Any]:
    """Return metadata for the SQLite database and table."""
    if not db_path.exists():
        return {
            "exists": False,
            "db_name": db_path.name,
            "table_name": TABLE_NAME,
            "row_count": 0,
            "column_count": 0,
            "columns": [],
            "file_size_kb": 0.0,
        }

    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        cur.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        row_count = int(cur.fetchone()[0])
        cur.execute(f"PRAGMA table_info({TABLE_NAME})")
        col_info = cur.fetchall()
        columns = [{"name": row[1], "type": row[2]} for row in col_info]

    return {
        "exists": True,
        "db_name": db_path.name,
        "table_name": TABLE_NAME,
        "row_count": row_count,
        "column_count": len(columns),
        "columns": columns,
        "file_size_kb": round(db_path.stat().st_size / 1024, 1),
    }


@st.cache_data(show_spinner=False)
def run_sql_query(sql: str, db_path_str: str) -> pd.DataFrame:
    """Execute a read-only SELECT query against the SQLite database."""
    with sqlite3.connect(db_path_str) as conn:
        return pd.read_sql_query(sql, conn)


def read_queries_sql_file() -> str:
    """Return the contents of sql/queries.sql if available."""
    if SQL_FILE_PATH.exists():
        return SQL_FILE_PATH.read_text(encoding="utf-8")
    return ""


if __name__ == "__main__":
    excel_file = BASE_DIR / "assets" / "data" / "delhi_egov_dataset.xlsx"
    dataframe = pd.read_excel(excel_file, sheet_name="Data")
    path = ensure_database(dataframe, force_rebuild=True)
    meta = get_database_metadata(path)
    print(f"Database created: {path}")
    print(f"Table: {meta['table_name']} | Rows: {meta['row_count']} | Columns: {meta['column_count']}")
    with sqlite3.connect(path) as connection:
        for q in BEGINNER_QUERIES:
            res = pd.read_sql_query(q["sql"], connection)
            print(f"\n--- Query {q['number']}: {q['title']} ({len(res)} rows) ---")
            print(res.head(3).to_string(index=False))

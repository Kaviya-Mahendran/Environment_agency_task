import sqlite3
import os

DB_NAME = "hydrology.db"


def test_database_exists():
    assert os.path.exists(DB_NAME)


def test_measurement_row_count():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM measurements;")
    count = cursor.fetchone()[0]

    assert count == 20

    conn.close()


def test_two_parameters_exist():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM parameters;")
    count = cursor.fetchone()[0]

    assert count == 2

    conn.close()


def test_no_unit_column_in_fact_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(measurements);")
    columns = [col[1] for col in cursor.fetchall()]

    assert "unit" not in columns

    conn.close()
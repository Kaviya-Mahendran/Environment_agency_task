import sqlite3
import os

def test_database_created():
    assert os.path.exists("hydrology.db")


def test_measurement_count():
    conn = sqlite3.connect("hydrology.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM measurements")
    count = cursor.fetchone()[0]

    assert count <= 20
    conn.close()


def test_two_parameters():
    conn = sqlite3.connect("hydrology.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT parameter) FROM measurements")
    distinct_count = cursor.fetchone()[0]

    assert distinct_count == 2
    conn.close()
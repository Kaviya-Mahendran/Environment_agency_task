import sqlite3

def test_measurement_count():
    conn = sqlite3.connect("hydrology.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM measurements")
    count = cursor.fetchone()[0]

    assert count <= 20
    conn.close()
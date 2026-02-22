import sqlite3

DB_NAME = "hydrology.db"

def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stations (
            station_id TEXT PRIMARY KEY,
            station_name TEXT,
            river_name TEXT,
            latitude REAL,
            longitude REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            measurement_id INTEGER PRIMARY KEY AUTOINCREMENT,
            station_id TEXT,
            parameter TEXT,
            value REAL,
            unit TEXT,
            timestamp TEXT,
            FOREIGN KEY (station_id) REFERENCES stations(station_id),
            UNIQUE (station_id, parameter, timestamp)
        )
    """)

    conn.commit()
    conn.close()


def insert_station(station_data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO stations 
        (station_id, station_name, river_name, latitude, longitude)
        VALUES (?, ?, ?, ?, ?)
    """, station_data)

    conn.commit()
    conn.close()


def insert_measurements(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for row in data:
        cursor.execute("""
            INSERT OR IGNORE INTO measurements 
            (station_id, parameter, value, unit, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (
            row["station_id"],
            row["parameter"],
            row["value"],
            row["unit"],
            row["timestamp"]
        ))

    conn.commit()
    conn.close()
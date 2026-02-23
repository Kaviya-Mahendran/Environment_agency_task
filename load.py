import sqlite3

DB_NAME = "hydrology.db"


def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Enable foreign key enforcement
    cursor.execute("PRAGMA foreign_keys = ON;")

    # -----------------------------
    # Stations Dimension Table
    # -----------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stations (
            station_id TEXT PRIMARY KEY,
            station_name TEXT NOT NULL,
            river_name TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL
        )
    """)

    # -----------------------------
    # Parameters Dimension Table
    # -----------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parameters (
            parameter_id INTEGER PRIMARY KEY AUTOINCREMENT,
            parameter_name TEXT UNIQUE NOT NULL,
            unit TEXT NOT NULL
        )
    """)

    # -----------------------------
    # Measurements Fact Table
    # -----------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            measurement_id INTEGER PRIMARY KEY AUTOINCREMENT,
            station_id TEXT NOT NULL,
            parameter_id INTEGER NOT NULL,
            value REAL NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (station_id) REFERENCES stations(station_id),
            FOREIGN KEY (parameter_id) REFERENCES parameters(parameter_id)
        )
    """)

    # Optional performance index
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_measurements_timestamp
        ON measurements(timestamp)
    """)

    conn.commit()
    conn.close()


# ---------------------------------
# Insert Station (Dimension)
# ---------------------------------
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


# ---------------------------------
# Insert Parameter (Dimension)
# ---------------------------------
def insert_parameter(parameter_name, unit):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Insert if not exists
    cursor.execute("""
        INSERT OR IGNORE INTO parameters
        (parameter_name, unit)
        VALUES (?, ?)
    """, (parameter_name, unit))

    conn.commit()

    # Retrieve parameter_id
    cursor.execute("""
        SELECT parameter_id FROM parameters
        WHERE parameter_name = ?
    """, (parameter_name,))

    result = cursor.fetchone()

    conn.close()

    return result[0]


# ---------------------------------
# Insert Measurements (Fact Table)
# ---------------------------------
def insert_measurements(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    for row in data:
        cursor.execute("""
            INSERT INTO measurements
            (station_id, parameter_id, value, timestamp)
            VALUES (?, ?, ?, ?)
        """, (
            row["station_id"],
            row["parameter_id"],
            row["value"],
            row["timestamp"]
        ))

    conn.commit()
    conn.close()
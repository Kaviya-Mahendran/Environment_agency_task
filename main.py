import sqlite3

def load_to_db(station_info, measurement_list):
    conn = sqlite3.connect('river_data.db')
    cursor = conn.cursor()

    # 1. Read and Run Schema
    with open('sql_queries/schema.sql', 'r') as f:
        cursor.executescript(f.read())

    # 2. Insert Parent (Station)
    cursor.execute("INSERT OR IGNORE INTO stations (station_id, name) VALUES (?, ?)", station_info)

    # 3. Insert Children (10 Measurements)
    # Using ? prevents SQL injection
    cursor.executemany("""
        INSERT INTO measurements (station_id, value, timestamp) 
        VALUES (?, ?, ?)
    """, measurement_list)

    conn.commit()
    conn.close()
    print(f"Successfully loaded {len(measurement_list)} records into SQLite.")
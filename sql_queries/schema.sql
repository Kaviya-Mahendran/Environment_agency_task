-- Create the Parent Table
CREATE TABLE IF NOT EXISTS stations (
    station_id TEXT PRIMARY KEY,
    name TEXT
);

-- Create the Child Table
CREATE TABLE IF NOT EXISTS measurements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    station_id TEXT,
    value REAL,
    timestamp DATETIME,
    FOREIGN KEY (station_id) REFERENCES stations (station_id)
);
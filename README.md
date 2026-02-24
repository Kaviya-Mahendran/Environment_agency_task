# Hydrology Data Engineering Task

## 1. Problem Statement

The objective of this task was to build a small data engineering pipeline that:

## 2. Solution Design

I implemented an ETL pipeline using Python for orchestration and SQLite for storage.

The pipeline follows a simple structure:

Extract → Transform → Load

### Architectural Flow

Hydrology API  
↓  
Extract Module  
↓  
Transform Module  
↓  
Load Module (SQLite)  
↓  
Star Schema Database  

API Reference:  
https://environment.data.gov.uk/hydrology/doc/reference  

The project modular:

- `extract.py` – Handles API calls  
- `transform.py` – Cleans and validates data  
- `load.py` – Creates schema and inserts records  
- `main.py` – Orchestrates execution  

The entire pipeline runs with a single command:

python main.py


## 3. Database Design (Star Schema)

The database follows a dimensional model.

### Dimension Tables

**stations**  
Contains descriptive information about the station.

**parameters**  
Stores parameter metadata including unit.

### Fact Table

**measurements**  
Stores measurable events (value and timestamp) linked to dimensions via foreign keys.

### Why This Design

I separated parameters into a dimension to avoid storing units repeatedly.
I enforced foreign keys to maintain referential integrity.
I validated timestamps to ensure the most recent data is stored.
I used a modular structure to keep responsibilities separated.  


## 4. Data Validation and Quality Checks

Validation is applied throughout the pipeline.

### During Extraction
- API response status is checked.  
- Empty responses raise controlled errors.  

### During Transformation
- Timestamps are validated and converted to ISO format.  
- Data is sorted by timestamp to guarantee most recent records.  
- Only the 10 most recent valid readings per parameter are kept.  
- Null timestamps and values are removed.  
- Values are cast to numeric.  
- Duplicate entries are removed if present.  

### During Load
- Foreign key constraints are enabled.  
- Parameter dimension uses `INSERT OR IGNORE` to prevent duplication.  
- Fact table enforces `NOT NULL` constraints.  

---

## 5. Tests

Basic tests were written to verify:

- The database file is created.  
- Exactly 20 measurement records are inserted (10 per parameter).  
- Two parameters exist in the parameter dimension.  
- The fact table does not contain a unit column.  
- The schema structure matches the expected design.  

Tests can be executed using:


pytest

## 6. How to Run

Install dependencies:


pip install -r requirements.txt


Run the pipeline:


python main.py


Run tests:


pytest

## Sample Output

Example pipeline execution:

![Execution](output/execution.png)

Example fact and dimension tables:

![Schema](output/schema.png)

Test results:

![Tests](output/test_result.png)


## 7. Notes and Future Scalability

- The solution was designed within the 4 hour preparation guidance.  
- The implementation prioritises clarity and structure over unnecessary complexity.  
- The modular approach allows easy extension (e.g., adding new parameters or stations).  
Orchestration: While main.py handles the logic here, the modular design allows this to be easily ported to Azure Data Factory or Apache Airflow.

Storage: The SQLite implementation serves as a proof of concept for a future migration to Azure SQL Database or Snowflake.
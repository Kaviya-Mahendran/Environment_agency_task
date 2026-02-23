# Hydrology Data Engineering Task

## 1. Problem Statement

The objective of this task was to build a simple data engineering pipeline that:

-Connects to the Environment Agency Hydrology Data Explorer API
-Retrieves the 10 most recent measurements for two parameters
-Uses station: HIPPER_PARK ROAD BRIDGE_E_202312
-Loads the data in a star schema design
-Includes basic validation and tests


## 2. Solution Design

I implemented an ETL pipeline using Python for orchestration and SQLite for storage.

The pipeline follows this structure:

Extract → Transform → Load(in starschema)

### Architectural Flow

API(https://environment.data.gov.uk/hydrology/doc/reference)  
↓  
Extract Module (clean & validate) 
↓  
Transform Module
↓  
Load Module (SQLite)  
↓  
Star Schema Database  

The project modular:

- `extract.py` handles API calls
- `transform.py` handles cleaning and validation
- `load.py` handles schema creation and inserts
- `main.py` orchestrates execution instead of running all files seperate

The entire pipeline runs using a single command: python main.py

## 3. Database Design (Star Schema)

The database follows a dimensional model.

### Dimension Tables

**stations** 
-containing descriptive details of the station

**parameters**
-containing units for the parameters

### Fact Table

**measurements**
-the recent first 20 rows of the data

Design decisions:
- The fact table stores only measurable events.
- Units are stored in the parameter dimension because they do not vary per reading.
- Foreign keys are enforced to maintain integrity.
- An index is created on timestamp for query performance.


## 4. Data Validation and Quality Checks

Validation was applied during transformation and loading:

### During Extraction
- API response status is checked.
- Empty responses raise controlled errors.

### During Transformation
- Timestamps are validated and converted to ISO format.
- Data is sorted by timestamp to guarantee most recent records.
- Only the 10 most recent valid readings are kept.
- Null timestamps and values are removed.
- Values are cast to numeric.
- Duplicate entries are removed if present.

### During Load
- Foreign key constraints are enabled.
- Parameter dimension uses INSERT OR IGNORE to prevent duplication.
- Fact table enforces NOT NULL constraints.


## 5. Tests

Basic tests were written to verify:

- The database file is created.
- Exactly 20 measurement records are inserted (10 per parameter).
- Two parameters exist in the parameter dimension.
- The fact table does not contain a unit column.
- Schema structure matches the expected design.


## 6. How to Run

-Install dependency: pip install -r requirements.txt

-Run pipeline: python main.py

-Run tests: pytest


## 7. Notes

- The implementation prioritises clarity and structure over unnecessary complexity.
- The modular approach allows easy extension (e.g., adding new parameters or stations).

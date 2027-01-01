# PyFlow — Configurable Python ETL Framework

PyFlow is a configuration-driven ETL (Extract, Transform, Load) framework built using Python. It simplifies data processing by allowing users to extract datasets, validate data quality, apply transformations, and load the processed data into a MySQL database using YAML configuration files.

The goal of PyFlow is to make ETL workflows reusable and configurable without having to rewrite the pipeline for every dataset.

## Features

### 1. Data Extraction
- Extract data from supported file formats.
- Automatic file format detection.
- Support extraction options through configuration.
- Logging of extraction operations.

### 2. Data Validation
- Required column validation.
- NULL value validation.
- Data type validation.
- Duplicate record validation.
- Numerical range validation.

### 3. Data Transformation
- Remove duplicate records.
- Handle missing values using:
  - Drop
  - Constant
  - Mean
  - Median
  - Mode
- Select specific columns for NULL handling.
- Convert data types (Integer, Float, String, Datetime).
- Rename columns.
- Filter records using configurable conditions.
- Create calculated columns using arithmetic operations.

### 4. Database Loading
- Connect to MySQL using SQLAlchemy.
- Secure credential management using environment variables.
- Load Pandas DataFrames into MySQL tables.
- Support three loading modes:
  - `fail` – Raise an error if the table already exists.
  - `append` – Add records to an existing table.
  - `replace` – Drop and recreate the existing table.

### 5. Logging and Error Handling
- Track extraction, database connections and loading operations.
- Log errors with tracebacks.
- Raise exceptions when validation or processing fails.

## Project Architecture

```text
pyflow/
│
├── pyflow/
│   ├── __init__.py
│   ├── utils.py
│   ├── extractors.py
│   ├── validators.py
│   ├── transformers.py
│   ├── loaders.py
│   └── pipeline.py
│
├── config/
│   └── taxi.yaml
│
├── sample_data/
│   └── yellow_tripdata_2024-01.parquet
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- Pandas
- NumPy
- PyYAML
- SQLAlchemy
- PyMySQL
- MySQL
- python-dotenv

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hrishi1138/pyflow-ETL-Pipeline.git
cd pyflow
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=pyflow_db
```

Replace the credentials with your MySQL configuration.

### 5. Create the MySQL database

Open MySQL Workbench and execute:

```sql
CREATE DATABASE pyflow_db;
```

## Configuration

PyFlow uses YAML files to define extraction, validation, transformation and loading instructions.

Example configuration (`config/taxi.yaml`):

```yaml
dataset_name: nyc_taxi

source:
  file_path: sample_data/yellow_tripdata_2024-01.parquet
  options: {}

destination:
  table_name: nyc_taxi
  if_exists: append

validation:
  required_columns:
    - passenger_count
    - fare_amount
    - trip_distance
    - tpep_pickup_datetime
    - tpep_dropoff_datetime

  not_null_columns: []

  expected_dtypes:
    fare_amount: float64
    trip_distance: float64

  duplicate_subset: null
  expected_ranges: {}

transformations:
  remove_duplicates:
    enabled: true
    subset: null
    keep: first

  handle_nulls:
    strategy: mean
    columns:
      - fare_amount
      - trip_distance

  convert_dtypes: {}

  rename_columns:
    tpep_pickup_datetime: pickup_datetime
    tpep_dropoff_datetime: dropoff_datetime
    passenger_count: passengers
    fare_amount: fare

  filter_data:
    enabled: true
    logic: and
    conditions:
      - column: fare
        operator: ">"
        value: 0

      - column: trip_distance
        operator: ">"
        value: 0

  create_columns:
    enabled: true
    columns:
      fare_per_mile:
        operation: divide
        left: fare
        right: trip_distance
```

The configuration can be modified to define different ETL workflows without changing the core pipeline implementation.

## Running the Pipeline

From the project root directory, execute:

```bash
python -m pyflow.pipeline
```

The pipeline automatically:

1. Loads the YAML configuration.
2. Extracts the source dataset.
3. Validates the extracted data.
4. Removes duplicate records.
5. Handles missing values.
6. Converts data types when configured.
7. Renames columns.
8. Filters records.
9. Creates calculated columns.
10. Loads the transformed data into MySQL.

## Example Transformation

For the NYC Yellow Taxi dataset, PyFlow creates a calculated column called `fare_per_mile`.

The calculation is:

```python
fare_per_mile = fare / trip_distance
```

The resulting DataFrame is loaded into the configured MySQL table.

## Database Verification

After executing the pipeline, verify the loaded data using MySQL Workbench:

```sql
USE pyflow_db;

SELECT COUNT(*) FROM nyc_taxi;

SELECT * FROM nyc_taxi LIMIT 10;
```

Check the table structure:

```sql
DESCRIBE nyc_taxi;
```

## Future Improvements

- Support additional source file formats and data sources.
- Improve large-dataset loading performance.
- Add automated unit and integration tests.
- Improve data quality reporting.
- Add configurable logging and execution summaries.
- Support incremental data loading.
- Add more transformation operations.
- Introduce pipeline scheduling and orchestration.

## Author

**Hrishikesh M**

Built as a hands-on project to explore Python, data engineering, ETL development, data validation, and database integration.

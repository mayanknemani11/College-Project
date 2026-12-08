```mermaid
flowchart TD
    A["Data is ingestied in GitHub<br/>(Structured Data in CSV format)"] --> B["GitHub Action runs the YAML file<br/>(Creates virtual Ubuntu session, installs Python & modules)"]
    
    B --> C["Validate the data<br/>(Using Python's pandera and pytest modules)"]
    C -- Fail --> Stop1([Stop])
    C -- Pass --> D["Data Transformation and grouping<br/>(Using Python's numpy and pandas modules)"]
    
    D -- Fail --> Stop2([Stop])
    D -- Pass --> E["Validate the transformed data<br/>(Using Python's pandera and pytest modules)"]
    
    E -- Fail --> Stop3([Stop])
    E -- Pass --> F["Save the verified file at designated location<br/>(Using Python's numpy and pandas modules)"]
    
    F --> G["Verified data is used for visualization<br/>(Using Python or Power BI)"]
```

<!--
healthcare-analysis/
├── .github/
│ └── workflows/
│ └── ci.yml # Step 1 (CI): Runs Ruff linting, then pytest
├── data/ # Ignored by Git (.gitignore)
│ ├── raw/
│ │ └── healthcare_dataset.csv # Original Kaggle CSV
│ └── processed/
│ └── clean_healthcare.parquet # Final validated output
├── src/
│ ├── init.py
│ ├── schemas.py # Pandera contracts (RawHealthcareSchema & CleanHealthcareSchema)
│ ├── ingestion.py # Step 1 (Runtime): Loads raw CSV
│ ├── transform.py # Step 2 (Runtime): Cleans nulls, duplicates, billing, & dates
│ ├── output.py # Step 3 (Runtime): Exports clean data & KPI summaries
│ └── main.py # Orchestrates: Ingest -> Validate -> Transform -> Validate -> Output
├── tests/
│ ├── init.py
│ └── test_pipeline.py # Step 2 (CI): Runs pytest + Pandera on mock fixtures
├── .gitignore # Excludes data/, .venv/, pycache/
├── pyproject.toml # Ruff linting/formatting rules & pytest paths
└── requirements.txt # pandas, pandera, pytest, ruff, pyarrow
-->
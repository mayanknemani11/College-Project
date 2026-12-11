flowchart TD
    A["Data is ingested from CSV<br/>(data/raw/healthcare_dataset.csv)"] --> B["GitHub Action runs YAML workflow<br/>(.github/workflows/ci.yml: Ubuntu, Ruff, Python)"]
    B --> C["Validate raw data<br/>(src/schemas.py: RawHealthcareSchema & pytest)"]
    C -- Fail --> Stop1([Stop])
    C -- Pass --> D["Data transformation & grouping<br/>(src/transform.py: pandas & numpy)"]
    D -- Fail --> Stop2([Stop])
    D -- Pass --> E["Validate transformed data<br/>(src/schemas.py: CleanHealthcareSchema & pytest)"]
    E -- Fail --> Stop3([Stop])
    E -- Pass --> F["Save verified Parquet & KPIs<br/>(src/output.py -> data/processed/clean_healthcare.parquet)"]
    F --> G["Verified data used for visualization<br/>(Python or Power BI)"]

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
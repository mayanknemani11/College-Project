# College-Project:

*Project Topic:* 
Healthcare Data Analysis &ETL Pipeline

*Project TItle:* 
Automating Heathcare Data Processing and Analytical system for operational insights 

*Project Aim:* 
To build an automated healthcare data processing and analytics pipeline that 
transform raw dataset into actionable insight to support data-driven decision making.

*Project Objectives:*
1. To ensure schema sanctity and appropriately handle the errors.
2. To extract, transform and standardize raw healthcare dataset.
3. To perform EDA on the standardized dataset as the needs of the requirements.
4. To calculate healthcare KPIs.
5. To visulaize the KPIs appropriately.
6. To design an interactive and insightful Dashboard.

*Tools Utilized:*
1. vs_code
2. Power BI
3. Github
4. GitHub Action
5. Google AI for quick syntax's

*Tech Stack :*
1. Data Referencing: Path from pathlib
2. Data Processing: Python, Pandas, NumPy
3. Data Validation: Pandera (tests/schema_validation.py)
4. CI/CD: GitHub Actions
5. Visualization: Power BI

*Assumptions*
1. Datasets will be entered manually.
2. Data will be utilized for hospital analysis.
3. Even though the data is created using the Faker library it carries some readmission records of patients.
4. Data provided adheres to the schema to completely.

*Reference:*
1. Source of Data - https://www.kaggle.com/datasets/prasad22/healthcare-dataset
        *Note:* Data utilized in this project is synthetically created using Python's Faker Library to mimic real-world records. 
2. Pipeline Architecture: Ingestion mode - Manual 
    ```mermaid 
    flowchart TD
      A["Data is ingested from CSV<br/>(data/raw_data/Input_dataset_*.csv)"] --> B["GitHub Action runs YAML workflow<br/>(.github/workflows/ci.yml: Ubuntu, Python)"]
      B --> C["Validate raw data structure<br/>(tests/schema_validation.py: pandera)"]
      C -- Fail --> Stop1([Stop])
      C -- Pass --> D["Data transformation & grouping<br/>(src/transform.py: pandas)"]
      D -- Fail --> Stop2([Stop])
      D -- Pass --> E["Save data as Parquet file to minimize the workflow runtime <br/>(src/transform.py -> data/processed_data/transformed_data/)"]
      E --> E["Run analysis and save the result as csv <br/>(src/output.py -> data/processed_data/Final_Output/)"]
    ```
3. Project Structure:
```text
College-Project/ 
├── .github/
│ └── workflows/
│   └── ci.yml # Step 1 (CI): Runs Ruff linting, then pytest
├── .vscode
│ └── launch.json # Points to src.main
├── data
│ └── raw_data/
│   └── Input_dataset_*.csv
| └── processed_data/
│   └── transformed_data
│     |── cleaned_df.parquest
│     |── medical_df.parquest
│     |── patient_df.parquest
│     └── billing_df.parquest
│   └── Final_Output # Final validated output
│ ├── src/
│ ├── init.py
│ ├── load.py # Step 1 (Runtime): Loads raw CSV
│ ├── transform.py # Step 2 (Runtime): Cleans nulls, duplicates, billing, & dates and save the output as parquets
│ ├── output.py # Step 3 (Runtime): Exports clean data & KPI summaries as csv
│ └── main.py # Orchestrates: Ingest -> Validate_schema -> Transform -> Output
├── tests/
│ ├── init.py
│ └── schema_validation.py # Step 2 (CI): Runs pytest + Pandera on mock fixtures
├── .gitignore 
└── requirements.txt # pandas, pandera, pytest, ruff, pyarrow
```

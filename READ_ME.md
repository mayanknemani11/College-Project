# College-Project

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

*Tech Stack :*
1. Data Referencing: Path from pathlib
2. Data Processing: Python, Pandas, NumPy
3. Data Validation: Pandera (tests/schema_validation.py)
4. CI/CD: GitHub Actions
5. Visualization: Power BI

*Reference:*
1.  Source of Data - https://www.kaggle.com/datasets/prasad22/healthcare-dataset
        Note: Data utilized in this project is synthetically created using Python's Faker Library to mimic real-world records.
2.  The data flow is as follows: 
        ![Data Flow]()
3.  


Healthcare Data Analysis & ETL Pipeline

An automated, schema-validated ETL pipeline built with Python, Pandera, and GitHub Actions to ingest, clean, validate, and prepare healthcare datasets for downstream BI visualization.

Overview

This project processes raw healthcare CSV records (healthcare_dataset.csv) through strict data contracts before outputting clean, analytics-ready Parquet files and KPI summaries. Continuous Integration (CI) automatically enforces code quality via Ruff and runs unit and schema validation tests via Pytest on every push.

Pipeline Architecture


Project Structure



Getting Started


1. Clone the Repository

bash
git clone <your-repository-url>
cd healthcare-analysis
Use code with caution.

2. Set Up the Virtual Environment

bash
python -m venv .venv
source .venv/bin/activate        # On Windows use: .venv\Scripts\activate
pip install -r requirements.txt
Use code with caution.

3. Add the Raw Dataset

Because the data/ directory is excluded via .gitignore, place your source dataset manually into the raw data folder:
text
data/raw/healthcare_dataset.csv
Use code with caution.

Usage


Run Linting and Unit Tests

Verify code style and run mock schema tests before executing the full pipeline:
bash
ruff check .
pytest
Use code with caution.

Execute the ETL Pipeline

Run the orchestrator as a Python module from the project root:
bash
python -m src.main
Use code with caution.
Once complete, the validated dataset will be saved to data/processed/clean_healthcare.parquet.

Visualization

Connect data/processed/clean_healthcare.parquet directly to Power BI (via the Parquet connector) or load it into a Python notebook (pandas.read_parquet()) to explore patient demographics, billing distributions, and admission trends.
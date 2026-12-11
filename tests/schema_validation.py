from datetime import datetime
import pandas as pd
import pandera.pandas as pa
from pandera.typing import Series
from pandera.errors import SchemaErrors
from pathlib import Path

#Variable name with the latest uploaded file's data is **Raw_Data_df

#Check that only the required columns are present in the raw data:
class Raw_DataSchema(pa.DataFrameModel):
    # Define the expected columns and their data types
    Name: Series[str] = pa.Field(nullable=False)
    Age: Series[int] = pa.Field(nullable=False)
    Gender: Series[str] = pa.Field(nullable=False)
    Blood_Type: Series[str] = pa.Field(alias ="Blood Type",nullable=True)
    Medical_Condition: Series[str] = pa.Field(alias = "Medical Condition",nullable=False)
    Date_of_Admission: Series[str] = pa.Field(alias = "Date of Admission",nullable=False)
    Doctor: Series[str] = pa.Field(nullable = False)
    Hospital: Series[str] = pa.Field(nullable=False)
    Insurance_Provider: Series[str] = pa.Field(alias = "Insurance Provider",nullable=False)
    Billing_Amount: Series[float] = pa.Field(alias = "Billing Amount", nullable=False)
    Room_Number: Series[int] = pa.Field(alias = "Room Number",nullable=False)
    Admission_Type: Series[str] = pa.Field(alias = "Admission Type",nullable=False)
    Discharge_Date: Series[str] = pa.Field(alias = "Discharge Date",nullable=False)
    Medication: Series[str] = pa.Field(nullable=True)
    Test_Results: Series[str] = pa.Field(alias = "Test Results",nullable=True)

    class Config: #Note: Must always inside the schema class. 
        strict = True  # Ensure no extra columns are present
        coerce = True  # Coerce data types to the specified types

def validate_rawdata_schema(a: pd.DataFrame) -> pd.DataFrame:
    # Check for the presence of the latest uploaded file and confirm it's not 0 
    assert not a.empty, f"The latest uploaded file is empty."

    results_log = ""
    status = " "
    try: # Validate the raw data against the schema in the try block
        results = Raw_DataSchema.validate(a, lazy = True)
        status = "INFO"
        results_log = f"Raw data schema validation passed. Validated DataFrame: rows-{len(a)}; columns-{len(a.columns)}\n"
        return results
    except SchemaErrors as e: # Catched the errors that occur while running the function. 
        status = "ERROR"
        results_log = f"Raw data schema validation failed: \n {e.failure_cases.to_string(index=False)}\n"
        raise
    finally:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        output_log = Path("data/tests_log/initial_schema_validation_logs.log")
        output_log.parent.mkdir(parents=True, exist_ok=True)  # Ensure the directory exists
        with open(output_log, "a", encoding="utf-8") as log_file:
            log_file.write(f"{timestamp}, {status}, {results_log} \n")
            
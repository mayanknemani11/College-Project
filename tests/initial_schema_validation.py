import sys
import 

import pandas as pd
import pandera.pandas as pa
from pandera.typing import Series
from pandera.errors import SchemaError
import pytest
from src import load

#Variable name with the latest uploaded file is **Raw_Data

#Check that only the required columns are present in the raw data:
class Raw_DataSchema(pa.DataFrameModel):
    # Define the expected columns and their data types
    Name: Series[str] = pa.Field(nullable=False)
    Age: Series[int] = pa.Field(nullable=False)
    Gender: Series[str] = pa.Field(nullable=False)
    Blood_Type: Series[str] = pa.Field(alias ="Blood Type",nullable=True)
    Medical_Condition: Series[str] = pa.Field(alias = "Medical Condition",nullable=False)
    Date_of_Admission: Series[str] = pa.Field(alias = "Date of Admission",nullable=True)
    Hospital: Series[str] = pa.Field(nullable=False)
    Insurance_Provider: Series[str] = pa.Field(alias = "Insurance Provider",nullable=False)
    Billing_Amount: Series[float] = pa.Field(alias = "Billing Amount", nullable=False)
    Room_Number: Series[int] = pa.Field(alias = "Room Number",nullable=False)
    Admission_Type: Series[str] = pa.Field(alias = "Admission Type",nullable=False)
    Discharge_Date: Series[str] = pa.Field(alias = "Discharge Date",nullable=False)
    Medication: Series[str] = pa.Field(nullable=True)
    Test_Results: Series[str] = pa.Field(alias = "Test Results",nullable=True)

    class Config:
        strict = True  # Ensure no extra columns are present
        coerce = True  # Coerce data types to the specified types

def test_rawdata_schema():
    # Check for the presence of the latest uploaded file and confirm it's not 0 
    assert load.Raw_Data is not None and load.Raw_Data.exists(), f"No latest uploaded file found."
    assert load.Raw_Data.stat().st_size > 0, f"The latest uploaded file is empty: {load.Raw_Data}"

    Raw_Data_df = pd.read_csv(load.Raw_Data)

    # Validate the raw data against the schema
    try:
        Raw_DataSchema.validate(Raw_Data_df)
    except SchemaError as e:
        pytest.fail(f"Raw data schema validation failed: {e}")
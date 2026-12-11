import pandas as pd
import numpy as np
from pathlib import Path

def _clean_text(series: pd.Series, fill_value: str| None = None) -> pd.Series:
    cleaned = (
        series.astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
        .replace("", pd.NA)
    ) 
    return cleaned.fillna(fill_value) if fill_value is not None else cleaned
 

def primary_df(a: pd.DataFrame) -> pd.DataFrame:
    # 1. Remove duplicates
    a = a.drop_duplicates()

    # 2. Fiiling the nullable columns
    a["Medication"] = _clean_text(a["Medication"],"None Prescribed")
    a["Test Results"] = _clean_text(a["Test Results"],"None Conducted")

    # 3. Convert Date_of_Admission and Discharge_Date to datetime format
    a["Date of Admission"] = pd.to_datetime(a["Date of Admission"], errors='coerce')
    a = a.rename(columns={"Discharge Date": "Date of Discharge"})
    a["Date of Discharge"] = pd.to_datetime(a["Date of Discharge"], errors='coerce')

    # 4. Standardize Naming
    a["Name"] = _clean_text(a["Name"],"Unknown")
    
    # 5. Standardize Billing Amount
    a["Billing Amount"] = a["Billing Amount"].round(2)

    # 6. Standardize Blood Type
    a["Blood Type"] = _clean_text(a["Blood Type"],"NaN")
    # 7. Standardize Gender
    a["Gender"] = _clean_text(a["Gender"],"Not Say")

    # 8. Standardize Columns
    text_cols = ["Admission Type","Insurance Provider","Hospital","Doctor"]

    for col in text_cols:
        a[col] = _clean_text(a[col],"Unknown")

    # 9. Standardizing Age int type
    a["Age"] = a["Age"].astype("Int64")

    return a

def date_age_check(a: pd.DataFrame) -> pd.DataFrame:
    valid_dates = a["Date of Discharge"] >= a["Date of Admission"]
    invalid_dates = len(a) - valid_dates.sum()
    print(f"Number of invalid rows with (Date of Discharge) < (Date of Admission): {invalid_dates}")

    # Check for negative ages and more than 130 years of Age
    valid_ages = a["Age"].between(0,130, inclusive="both")
    num_invalid_ages = len(a) - valid_ages.sum()
    print(f"Number of invalid rows with (Age < 0) or (Age > 130): {num_invalid_ages}")

    if num_invalid_ages > 0:
        a["Age"] = a["Age"].where(valid_ages,pd.NA)
    
    if invalid_dates > 0:
        a["Date of Discharge"] = a["Date of Discharge"].where(valid_dates,pd.NaT)
    return a

# DataFrame 1: Patient Details 
def patient_df(a):
    # 1. Remove duplicates based on Name and Date of Admission    
    duped_rows = a.drop_duplicates(subset=["Name", "Date of Admission"])
    # 2. Create a new DataFrame with only the required columns
    return duped_rows[["Name", "Age", "Gender", "Blood Type"]].copy()

# DataFrame 2: Billing Details
def billing_df(a):
    billing_df = a[["Name", "Date of Admission", "Date of Discharge", "Billing Amount", "Insurance Provider"]].copy()
    billing_df["Length_of_Stay"] = (billing_df["Date of Discharge"] - billing_df["Date of Admission"]).dt.days.clip(lower=1).astype("Int64")
    billing_df["Billing_Status"] = np.where(billing_df["Billing Amount"] < 0, "Credit / Adjustment", "Charge")
    billing_df["Gross_Charge"] = billing_df["Billing Amount"].clip(lower=0).round(2)
    billing_df["Credit_Adjustment"] = billing_df["Billing Amount"].clip(upper=0).abs().round(2)
    billing_df = billing_df.rename(columns={"Billing Amount": "Net_Amount"})
    return billing_df

# DataFrame 3. Medical Details
def medical_df(a):
    medical_df = a[["Name",  "Blood Type", "Doctor","Hospital","Room Number","Admission Type","Medical Condition","Test Results","Medication"]].copy()
    return medical_df

def transform_data(raw_df: pd.DataFrame) -> pd.DataFrame:
 
    # Transform the data
    cleaned_df = primary_df(raw_df)
    
    # Perform date's and age checks
    date_age_check(cleaned_df)
    
    # Check Directory Presence
    Output_Dir = Path("data/processed_data/transformed_data")
    Output_Dir.mkdir(parents=True, exist_ok=True)

    # Save the cleaned and transformed data
    outputs = {
        "cleaned_data.parquet": cleaned_df,
        "patient_data.parquet": patient_df(cleaned_df),
        "billing_data.parquet": billing_df(cleaned_df),
        "medical_data.parquet": medical_df(cleaned_df),
    }

    for filename,table in outputs.items():
        table.to_parquet(Output_Dir/filename,index=False)


    #print("Data transformation complete.\n","Cleaned data and separate DataFrames have been saved.\n")
    return cleaned_df



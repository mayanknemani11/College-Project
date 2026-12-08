from src.load import load_raw_data
from tests.initial_schema_validation import validate_rawdata_schema

def main():
    # 1. Load the latest CSV into a DataFrame
    raw_df = load_raw_data()

    # 2. Validate the DataFrame against Raw_DataSchema (and write the timestamped log)
    validated_df = validate_rawdata_schema(raw_df)

    print("Initial validation complete! Ready for transformation.")
    return validated_df

if __name__ == "__main__":
    main()
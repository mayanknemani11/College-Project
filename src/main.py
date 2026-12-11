from src.load import load_raw_data
from tests.schema_validation import validate_rawdata_schema
from src.transform import transform_data
from src.output import main_output

def main():
    # 1. Load the latest CSV into a DataFrame
    raw_df = load_raw_data()

    # 2. Validate the DataFrame against Raw_DataSchema (and write the timestamped log)
    validated_df = validate_rawdata_schema(raw_df)
    print("Initial validation complete! Ready for transformation.\n")
    
    # 3. Run the transformation function to clean and transform the data, and save the cleaned data in separate DataFrames and produce a parquet file with the dataframe data
    transformed_df = transform_data(validated_df) 
    print("\nTransformation complete! Ready for analysis.\n")

    # 4. Release the final output in csv
    Analyzed_output =  main_output(transformed_df)
    print("Analyzed Results have been created.\n","Ready for Visualization.\n")
    return Analyzed_output
   
if __name__ == "__main__":
    main()
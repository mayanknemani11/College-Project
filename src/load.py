from pathlib import path

#Storing the main directory location 
Repo_Root = path(__file__).resolve().parent.parent

#Storing the sub-directory location 
Raw_Dir = Repo_Root/"data"/"raw_data"/
Cleaned_Dir = Repo_Root/"data"/"processed_data"/

#Accessing the file:
csv_lst = list(Raw_Dir.glob("Input_data_*.csv"))
if not csv_lst:
    raise FileNotFoundError(f"No CSV files found in {Raw_Dir}")


raw_data = max(csv_lst.key=lambda p: p.name)
print("Processing file: {raw_data.name}")
from pathlib import Path

Repo_Root = Path(__file__).resolve().parent.parent  #Storing the main directory location 
Raw_Dir = Repo_Root/"data"/"raw_data" #Storing the sub-directory location 

def get_latest_upload(raw_dir: Path = Raw_Dir) -> Path:
    #Accessing the file:
    csv_lst = list(raw_dir.glob("Input_dataset_*.csv"))
    if not csv_lst:
        raise FileNotFoundError(f"No CSV files found in {raw_dir}")

    # Get the file with the highest number in its name
    File_name = max(csv_lst, key=lambda p: int(p.stem.split("_")[-1]))
    print(f"Latest uploaded file: {File_name.name}")
    return File_name
# We have identified the path or url to the latest uploaded file. 
# Now we can read it into a pandas DataFrame using the read_csv function.

try:
    Raw_Data = get_latest_upload()
except FileNotFoundError:
    Raw_Data = None
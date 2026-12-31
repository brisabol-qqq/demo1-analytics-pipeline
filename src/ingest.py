#Ingest raw data

import seaborn as sns
from pathlib import Path

# View all available seaborn dataset names
#print(sns.get_dataset_names())

# Load a dataset into a Pandas dataframe
df = sns.load_dataset("mpg")

#Get the folder where current script lives
script_dir = Path(__file__).resolve().parent
data_dir = script_dir.parent / "data" / "raw"
print(data_dir)

data_dir.mkdir(parents=True, exist_ok=True)

file_path = data_dir / "mpg_raw.csv"

#Save dataframe as csv file in data folder directory 
df.to_csv(file_path, index=False)
print(f"Target path: {file_path}")
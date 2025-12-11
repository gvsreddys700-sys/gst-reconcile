import pandas as pd
import json

def read_file_and_normalize(file):
    if file.name.endswith(".xlsx"):
        df = pd.read_excel(file)
    elif file.name.endswith(".csv"):
        df = pd.read_csv(file)
    elif file.name.endswith(".json"):
        df = pd.json_normalize(json.load(file))
    else:
        raise ValueError("Unsupported file type")

    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    return df

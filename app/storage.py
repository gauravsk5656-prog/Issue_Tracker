from pathlib import Path
import json


data_dir=Path("data")
data_file=data_dir/"issues.json"


def load_data():
    if data_file.exists:
        with open(data_file, "r") as f:
            content=f.read()
            if content.strip():
                return json.loads(content)
    return []

def save_data(data):
    data_dir.mkdir(parents=True, exist_ok=True)
    with open(data_file, "w") as f:
        json.dump(data, f, indent=2)

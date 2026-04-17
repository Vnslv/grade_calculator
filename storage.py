import json
import os

DATA_FILE = os.path.join("data", "students.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"students": []}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {"students": []}

def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

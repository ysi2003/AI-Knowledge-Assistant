import json
import os

JSON_FILE = "utils/processed_files.json"


def load_processed_files():

    if not os.path.exists(JSON_FILE):
        return []

    with open(JSON_FILE, "r") as file:
        data = json.load(file)

    return data["processed_files"]


def save_processed_files(files):

    with open(JSON_FILE, "w") as file:
        json.dump(
            {"processed_files": files},
            file,
            indent=4)
        
def is_processed(filename):

    files = load_processed_files()

    return filename in files   

def is_processed(filename):

    files = load_processed_files()

    return filename in files    

def add_processed_file(filename):

    files = load_processed_files()

    if filename not in files:
        files.append(filename)
        save_processed_files(files)
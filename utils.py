#PROCESS: file scanning, filtering, data handling
import os
from config import APP_NAME, VERSION, INPUT_DIR

def hello():
    return f"{APP_NAME} v{VERSION}: ready"

def list_files(folder=INPUT_DIR):
    if not os.path.exists(folder):
        return [], f"Folder Not found: {folder}"

    files = []
    for f in os.listdir(folder):
        if f.startswith(".") or f.startswith("~"):
            continue
        if not f.lower().endswith(".csv"):
            continue

        full_path = os.path.join(folder, f)
        if os.path.isfile(full_path):
            files.append(full_path)
            
    return files, None



def read_lines(file_path):
    with open(file_path, "r") as f:
        return f.readlines()
    

def parse_numbers(lines):
    numbers = []
    skipped = 0
    for line in lines:
        cleaned = line.strip() #remove spaces and \n
        if cleaned.isdigit():
            numbers.append(int(cleaned))
        else:
            skipped += 1
    return numbers, skipped


def compute_stats(numbers):
    return {
        "Count": len(numbers),
        "Sum": sum(numbers),
        "Min": min(numbers),
        "Max": max(numbers),
        "Average": sum(numbers)/len(numbers),
    }


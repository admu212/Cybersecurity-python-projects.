import hashlib
import json

FILES = ["README.txt", "log_analyzer.py", "soc_toolkit.py"]

def calculate_hash(filename):
    with open(filename, "rb") as f:
        data = f.read()
        return hashlib.sha256(data).hexdigest()

def create_baseline():
    baseline = {}
    for file in FILES:
        baseline[file] = calculate_hash(file)
        print(f"{file}: {baseline[file]}")
    with open("baseline.json", "w") as f:
        json.dump(baseline, f, indent=4)
    print("Baseline saved to baseline.json")

def check_files():
    try:
        with open("baseline.json", "r") as f:
             baseline = json.load(f)
    except FileNotFoundError:
        print("[ERROR] baseline.json not found create baseline first.")
        return
    
    for file in FILES:
        try:
            current_hash = calculate_hash(file)
        except FileNotFoundError:
            print(f"[ALERT] {file} is missing!")
            continue
        if current_hash == baseline[file]:
            print(f"[OK] {file} unchanged")
        else:
            print(f"[ALERT] {file} has been modified")
print("1. Create baseline")
print("2. Check files")
choice = input("Choose 1 or 2: ")

if choice == "1":
    create_baseline()
elif choice == "2":
    check_files()
else:
    print("Invalid choice")

# File Integrity Monitor

A Python blue-team tool that detects unauthorized file modification or deletion using SHA256 hashing.

## How It Works
1. Create baseline: calculates SHA256 hash of trusted files and saves them to baseline.json
2. Check files: recalculates hashes and compares with baseline
3. Alerts if a file is modified or missing

## Files Monitored
- README.txt
- log_analyzer.py
- soc_toolkit.py

## Usage
python file_integrity.py
- Choose 1 to create baseline
- Choose 2 to check files

## Example Output
[OK] README.txt unchanged
[ALERT] log_analyzer.py is missing!
[ALERT] README.txt has been modified!

## Security Lesson
Baseline must be created when the system is known clean. If baseline is created after compromise, the attacker's hash becomes trusted and no alert will trigger.

## Skills Demonstrated
Python, hashlib SHA256, JSON, file handling, exception handling, blue-team detection
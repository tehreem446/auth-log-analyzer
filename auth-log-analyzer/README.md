# Auth Log Analyzer

A simple Python tool that reads a server login log and detects possible brute-force attacks.

## What it does
- Reads an `auth.log` file
- Counts failed login attempts per IP address
- Warns if an IP has 3 or more failed attempts
- Saves the results in `report.txt`

## How to run
1. Install Python
2. Put your log file in the same folder, named `auth.log`
3. Run: `python analyzer.py`

## What I learned
- Reading files in Python
- Using dictionaries to count data
- Basic brute-force attack detection
# Wireshark DNS IP Extractor

## Overview
This Python script processes Wireshark logs to extract unique DNS IP addresses, which can be filtered and added to a Pi-hole adblocker for enhanced network filtering.

## Features
- Reads input from `input.txt` containing Wireshark log lines.
- Extracts unique IP addresses from lines split by " A ".
- Saves unique IPs to `output.txt`, one per line.
- Uses a set to ensure no duplicate IPs.

## Usage
1. Ensure `input.txt` contains Wireshark log data with IP addresses.
2. Run the script: `python script.py`.
3. Find unique IPs in `output.txt` for use in Pi-hole or other adblockers.

## Requirements
- Python 3.x

## Notes
- Ensure `input.txt` is in the correct format (domain followed by " A " and IP).
- Modify the script if your log format differs.

-  Run
-  python3 Inputdata.py

# Login Attempt Analyzer

## Overview
Login Attempt Analyzer is a beginner-level Python project that analyzes login records stored in a CSV file. It counts failed login attempts for each username and identifies accounts that reach or exceed a predefined failure threshold.

The project demonstrates basic Python programming, CSV file handling, dictionary operations, and introductory cybersecurity concepts.

## Features
- Reads login records from a CSV file.
- Counts failed login attempts for each username.
- Uses a threshold of 3 failed attempts to flag accounts.
- Displays a report of failed login attempts.
- Identifies accounts that meet the suspicious activity threshold.
- Handles missing CSV files using exception handling.

## Technologies Used
- Python
- CSV module
- Dictionaries
- File handling
- Exception handling

## Project Structure
login_attempt_analyzer
│
├── main.py
├── login_data.csv
├── README.md
└── problem_statement.md


## Input Format
The program uses a CSV file named `login_data.csv` with two columns:

| username | status |
| user01 | Success |
| user02 | Failed |
| user01 | Failed |

The `status` column contains either `Success` or `Failed`.

## How It Works
1. Reads the login records from the CSV file.
2. Checks the status of each login attempt.
3. Counts failed attempts for each username.
4. Compares the counts against the threshold of 3.
5. Displays the analysis report and flags accounts that meet the threshold.

## How to Run
1. Make sure Python is installed.
2. Place `main.py` and `login_data.csv` in the project directory.
3. Open the project directory in your code editor.
4. Run the following command:

python main.py

## Project Limitations
- Uses a predefined threshold of 3 failed attempts.
- Processes records from a local CSV file.
- Does not perform real-time login monitoring.
- A flagged account indicates activity worth reviewing; it does not prove malicious activity.

## Purpose
This project was developed as a practical exercise to strengthen Python programming fundamentals and explore basic security analytics.
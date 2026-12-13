# Problem Statement: Login Attempt Analyzer

## Problem
Repeated failed login attempts can be an indication of suspicious account activity.

When login records are stored in a CSV file, manually checking and counting failed attempts for individual usernames can become repetitive.

A simple automated approach is needed to analyze these records and identify usernames with repeated failed login attempts.

## Objective
To develop a Python program that reads login records from a CSV file, counts failed login attempts for each username, and flags accounts that reach or exceed a predefined threshold.

## Input
A CSV file containing:
- `username`: The username associated with a login attempt.
- `status`: The result of the login attempt (`Success` or `Failed`).

## Expected Output
The program should:
1. Display the number of failed login attempts for each username.
2. Identify usernames with 3 or more failed attempts.
3. Display a message when no accounts meet the threshold.
4. Display an error message if the input CSV file cannot be found.

## Scope
This project focuses on basic offline analysis of login records using Python.
It is intended as a beginner-level exercise in programming and introductory security analytics, not as a real-time intrusion detection or account security system.
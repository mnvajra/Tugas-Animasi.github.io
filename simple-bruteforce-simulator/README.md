# Simple Brute Force Simulator

A beginner-friendly Python project demonstrating the brute-force concept through a **local, offline simulation**.

## Features

- Generates combinations using lowercase letters and digits.
- Compares each guess with a locally entered target string.
- Displays the number of attempts and elapsed time.
- Limits the demonstration to a maximum target length of four characters.

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Run

```bash
python main.py
```

Enter a target consisting of lowercase letters (`a-z`) and digits (`0-9`), with a maximum length of four characters.

## How it works

1. Python's `itertools.product()` generates character combinations.
2. The program checks each candidate against the target string in local memory.
3. When a match is found, it reports the attempt count and elapsed time.

## Safety note

This is strictly an educational, offline demonstration. It does not attempt authentication, access accounts, test websites, send network requests, or crack real password hashes. Do not adapt it to access systems without explicit authorization.

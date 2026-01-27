# Refactored Number Analyzer (Python CLI Tool)

## TL;DR
- CLI-based number analysis tool
- Uses argparse for input/output control
- Logging instead of print statements
- Refactored into clean, modular structure

## What this project does
Brief 2–3 lines:
- Reads numbers from an input file
- Performs analysis (count, sum, average, etc.)
- Writes results to an output file

## Why I built this
Explain in 2 lines:
- Original script was monolithic and hard to maintain
- Goal was to practice refactoring, CLI design, and logging

## Key features
- Command-line arguments (--in, --out, --quiet)
- Logging with INFO and ERROR levels
- Separation of control (main.py) and logic (utils.py)
- Defensive handling of missing or invalid input files

## How to run
Example:
python main.py --in data.txt --out summary.txt
python main.py --quiet
python main.py --in nope.txt



## What I learned
- Refactoring messy scripts into maintainable projects
- Building CLI tools using argparse
- Replacing print debugging with logging
- Structuring real-world Python projects

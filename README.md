# Week 6 – Refactored Number Analyzer

A refactor of my Week 3 Number Analyzer into a cleaner project structure with:

- CLI arguments using argparse (--in, --out, --quiet)
- Logging (INFO/ERROR) instead of print statements
- Clear separation of control (main.py) and logic (utils.py)

## Run

py main.py --in data.txt --out summary.txt
py main.py --quiet
py main.py --in nope.txt
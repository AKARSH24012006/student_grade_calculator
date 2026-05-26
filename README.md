# Student Grade Calculator

A Python project that reads student marks from a CSV file, calculates averages, assigns grades, and exports results.

## How it works
- Reads `students.csv` (name, maths, science, english)
- Calculates average score per student
- Assigns grade: A (≥80), B (≥60), C (≥40), F (<40)
- Writes output to `result.csv`

## Run
```bash
python main.py
```

## Grade Scale
| Grade | Average |
|-------|---------|
| A | ≥ 80 |
| B | ≥ 60 |
| C | ≥ 40 |
| F | < 40 |

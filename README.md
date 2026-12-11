# Shift Scheduler

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Build a fair weekly shift rota for a team — Morning, Evening and Night shifts spread evenly, honouring days off, and never giving one person two shifts in a day.

## Features
- Fair spread: the person with the fewest shifts so far gets the next one
- Custom shift names and rota length (1-31 days)
- Days off per person, e.g. `Alice:Mon Bob:Fri,Sat`
- Start date of your choice (defaults to today)

## How to Run
```bash
python3 shift_scheduler.py --staff Alice Bob Carol Dan --days 7
python3 shift_scheduler.py --staff Alice Bob Carol --days 7 --off Alice:Mon Bob:Fri
python3 shift_scheduler.py --staff Alice Bob Carol Dan --days 7 --shifts Morning Evening
```

## Example output
```
2026-12-07 (Mon)  Morning: Alice  Evening: Bob  Night: Carol
2026-12-08 (Tue)  Morning: Dan  Evening: Alice  Night: Bob
2026-12-09 (Wed)  Morning: Carol  Evening: Dan  Night: Alice

Shifts per person:
  Alice: 6
  Bob: 5
  Carol: 5
  Dan: 5
```

## Author
Shabd Vyas

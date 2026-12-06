# Git & Linux Data Pipeline

## 1. About This Project
This is a simple Python project for processing log files in Linux with Git & GitHub. It reads a CSV file of service events, skips empty or bad rows, & saves a daily summary report for each service.

## 2. Tools & Versions
- OS: Ubuntu 26.04.1 LTS (Kernel `7.0.0-44-generic`)
- Python: 3.14.4
- Git: 2.53.0
- Docker: 29.1.3

## 3. Project Folders & Files
- `data/events.csv`: sample input file with 20 log rows (some rows are broken on purpose to test validation)
- `src/process_logs.py`: Python script that checks the rows & calculates the stats
- `output/daily_summary.csv`: output CSV file with total events, error count, & average duration
- `docs/workflow.md`: notes about Linux commands, Git steps, network, system health, & Docker
- `Dockerfile`: file for building & running the script in Docker
- `.gitignore`: ignores `.venv/`, `__pycache__/`, `.tmp`, & `.tar.gz` files

## 4. Virtual Environment Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 5. How to Run
```bash
python src/process_logs.py
```

## 6. Sample Input & Output
Input (`data/events.csv`):
```csv
event_time,service,level,duration_ms,status_code
2026-12-05 09:11:05,auth,INFO,95,200
2026-12-05 09:19:48,pay,ERROR,870,500
2026-12-05 09:28:14,pay,INFO,abc,200
```

Output (`output/daily_summary.csv`):
```csv
service,total_events,error_events,avg_duration_ms
auth,5,1,228.0
shop,4,1,386.25
pay,4,2,515.0
user,4,0,120.0
```

## 7. Run with Docker
```bash
docker build -t log-processor:1.0 .
docker run --rm log-processor:1.0
```
To get the output file on the host machine:
```bash
docker

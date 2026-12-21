# ICT Lab Help Desk

This repository contains the deliverables for the IT Lab Help Desk, device inventory cleaning and SQLite querying, backup estimator script, and cloud/VM planning report.

## Contents
- `index.html` & `styles.css` — One-page help desk portal (served via `python -m http.server 8000`).
- `devices_raw.csv` — Starter device inventory data.
- `devices_clean.csv` — Cleaned device inventory data.
- `devices.db` — SQLite database imported from `devices_clean.csv`.
- `queries.sql` — Three SQL queries for lab staff.
- `backup_estimator.py` — CLI backup size and transfer time estimator (with multi-copy support and low-space warning).
- `report.md` — Technical report covering design, HTTP status evidence, cleaning decisions, SQL results, test cases, cloud/VM plan, and lessons learned.

## Quick Start
1. **Help desk page:**
   ```bash
   python -m http.server 8000
   ```
   Open `http://localhost:8000`.
2. **SQLite queries:**
   ```bash
   sqlite3 devices.db < queries.sql
   ```
3. **Backup estimator:**
   ```bash
   python backup_estimator.py
   ```

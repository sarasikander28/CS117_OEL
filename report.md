# Lab Submission Report

## 1. Your Design and Why You Chose It
The help desk page (`index.html` paired with `styles.css`) uses a clean, single-column-plus-grid layout with high-contrast typography and minimal dependencies. A separate CSS file was chosen over inline styles so that DevTools Network inspection clearly demonstrates both a successful `200` asset load (`styles.css`) and a deliberate `404` missing-resource request (`missing-icon.png`).

## 2. Screenshots of the 200 and 404 Requests

### Successful Request (200 OK)
![200 OK request showing styles.css](screenshots/network-200.png)

### Missing Resource Request (404 Not Found)
![404 Not Found request for missing-icon.png](screenshots/network-404.png)

**Why 404 does not mean the server is down:** An HTTP `404` response proves the server received the TCP connection and HTTP request and actively replied with a status code. A downed server fails at the connection/transport layer (e.g., connection refused or timeout), not with a `404`.


## 3. Data Cleaning Decisions and Query Results
### Cleaning Decisions (`devices_raw.csv` -> `devices_clean.csv`)
- **Whitespace:** Trimmed leading/trailing spaces in `D202` (`" desktop "` -> `"Desktop"`, `"active"` -> `"Active"`).
- **Capitalization:** Standardized `device_type` and `status` to Title Case (`LAPTOP` -> `Laptop`, `active` -> `Active`).
- **Repeated ID & Missing Value:** Kept the first `D203` record (`Printer, Repair, Lab A`) and removed the duplicate row (`D203, printer, , Lab A`), which also had a missing `status` value.

### SQL Query Results (`devices.db`)
- **Query 1 (Devices needing repair):** [('D203', 'Printer', 'Lab A'), ('D206', 'Desktop', 'Bilal')]
- **Query 2 (Count by status):** [('Active', 3), ('Repair', 2), ('Spare', 1)]
- **Query 3 (Individually assigned devices):** [('D201', 'Laptop', 'Active', 'Ali'), ('D206', 'Desktop', 'Repair', 'Bilal'), ('D204', 'Laptop', 'Active', 'Hina'), ('D202', 'Desktop', 'Active', 'Sara')]

## 4. Program Test Cases: Input, Predicted Result, Actual Result
| Case | Inputs | Predicted Result | Actual Result |
| :--- | :--- | :--- | :--- |
| Normal | 2 files (500 MB, 512 MB), 2 GB, 100 Mbps, 1 copy | Total 1012.00 MB <= 2048.00 MB (Fits); ~80.96 s | Exit code 1; matched prediction (`1012.00 MB`, `80.96 s`, Fits) |
| Invalid | 1 file (-50 MB, then 256 MB), 1 GB, 64 Mbps, 1 copy | Reject `-50` with error message, then accept `256` MB and fit | Exit code 1; rejected `-50`, accepted `256.00 MB`, Fits |

## 5. Cloud and Virtual Machine Plan with the Risk Table
- **Stay Local:** Active workstation troubleshooting notes, immediate hardware staging logs, and local USB/imaging tools.
- **Cloud:** Encrypted backup copies of `devices_clean.csv` and `devices.db` (**Storage/Object Storage — IaaS/Storage service**), collaborative documentation/issue tracking (**SaaS**), and optional managed database snapshots (**PaaS**).
- **Virtual Machine (VM — IaaS):** An isolated Linux VM for testing command-line tools, packet inspection, and scripts without risking host lab machines.
- **Sharing Exercise:** Share one fictional file with view-only access, verify read-only behavior, then revoke access.

| Risk | Mitigation |
| :--- | :--- |
| Accidental public sharing or over-permissioned access | Enforce least privilege, use view-only links with expiration, and audit/revoke access after review |
| Data loss or ransomware affecting primary records | Maintain immutable 3-2-1 backups including an offline/versioned cloud copy |
| VM escape, misconfiguration, or credential exposure | Keep VM networks isolated, disable root SSH password login, and apply timely OS patches |

## 6. One Problem You Faced, How You Solved It and What You Would Improve
- **Problem:** Inconsistent casing, whitespace, and a duplicate ID in `devices_raw.csv` would cause primary-key collisions or fragmented `GROUP BY` counts in SQLite.
- **Solution:** Normalized strings and deduplicated records before importing into `devices.db` with a `PRIMARY KEY` constraint.
- **Improvement:** Add an automated Python validation script (`validate_devices.py`) in CI to flag duplicate IDs, null statuses, and schema drift before commits are merged.

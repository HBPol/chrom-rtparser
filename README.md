# chrom-rtparser

**chrom-rtparser** is a lightweight web application for parsing chromatography
results exported from **Waters Empower™**. It extracts key metrics from SEC or
other chromatographic runs and produces a clean, per-sample summary table.

The app runs inside Docker (Flask + Gunicorn + NGINX) and provides a simple
drag-and-drop browser interface.

---

## Features

- Upload one or more Empower CSV files
- One summary row generated per `SampleName`
- Automatically selects main peak (largest `% Area`)
- Computes:
  - Retention time
  - HMW / LMW / purity (%)
  - Calculated MW (Da)
  - Total area
  - Acquisition date
- Percentages formatted to 1 decimal place
- Molecular weight reported in Daltons
- Browser interface for quick copy/paste or export

---

## Required input fields

Empower CSV exports must include:

```
SampleName
Retention Time
% Area
Mw
Total Area
Date Acquired
Vial
Injection Volume
```

Header names can be adjusted in `app/config.py`.

---

## Quick start (Docker)

```bash
git clone https://github.com/your-org/chrom-rtparser.git
cd chrom-rtparser
cp .env.sample .env
docker compose up --build -d
```

Then open:

```
https://<APP_HOST_IP>:<HTTPS_PORT>
```

(Your browser will warn about the self-signed certificate.)

---

## Development (no Docker)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Local server runs at:

```
http://localhost:5000
```

---

## Customisation

* Edit required headers, upload folder, and allowed file types in `app/config.py`.
* Modify parsing logic in `app/parser.py` (e.g., peak selection, output fields).

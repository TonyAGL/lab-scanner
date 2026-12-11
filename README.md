# Authorized Lab Scanner

A Flask web interface for running a basic TCP scan against an approved cybersecurity lab target.

## Lab Target

Replace `<lab-host>` in `app.py` with the host authorized by the instructor.

## Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py

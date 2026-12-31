# Fake Email Detector – DevOps Project

A beginner-friendly Flask web app that screens email addresses for common suspicious patterns and stores recent checks in SQLite.

## Features
- Basic email format validation
- Small demonstration list of disposable email domains
- Simple risk score and warning categories
- SQLite history of the last 10 checks
- Docker and Docker Compose setup
- Jenkins pipeline example

## Run locally
```bash
python -m pip install -r requirements.txt
python app.py
```
Open http://localhost:5000

## Run with Docker
```bash
docker compose up --build -d
```
Open http://localhost:5000

Check container:
```bash
docker compose ps
```
Stop:
```bash
docker compose down
```

## Health check
Open http://localhost:5000/health

## Tests
```bash
python -m unittest discover -s tests
```

## Important limitation
This starter project identifies risk signals only. It does not verify mailbox existence, ownership, or whether an email sender is trustworthy. A low-risk result is not a guarantee of legitimacy. The disposable-domain list is small and should be maintained for real use.

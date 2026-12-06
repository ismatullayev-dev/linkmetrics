# LinkMetrics v2.0

AI-assisted Python learning project for Ismatullayev Kamronbek.

URL shortener with custom aliases, SQLite persistence, redirect tracking and daily click reports. Local demonstration only; public deployment would require authentication, rate limits and abuse controls.

## Setup
Python 3.10+.
```bash
pip install -r requirements.txt
uvicorn api_v2:app --reload
```
Visit http://127.0.0.1:8000/docs.

## Endpoints
- POST /links with url and optional alias
- GET /r/{alias} redirects and records clicks
- GET /links/{alias}/stats returns daily and total clicks

## Architecture
- link_validation.py: URL and alias validation
- link_storage.py: SQLite tables and statistics
- link_service.py: alias generation and creation
- api_v2.py: FastAPI endpoints
- test_links_v2.py: offline tests

Original main.py remains available. Run tests with python -m unittest discover -v.

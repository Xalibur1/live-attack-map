# live-attack-map

A minimal Python Flask starter for the Live Attack Map project.

Features
- Flask app factory
- Unit tests with pytest
- GitHub Actions CI workflow (lint + tests)
- Dockerfile
- MIT license

Quickstart

1. Create a virtualenv and install deps:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run locally:

```bash
set FLASK_APP=app.py
set FLASK_ENV=development
flask run
# or
python app.py
```

3. Tests:

```bash
pytest
```

To create a GitHub repo and push, provide your GitHub username and a personal access token (repo scope) when prompted.

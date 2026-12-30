# Document store

A small Flask service that stores documents in SQLite and finds duplicates by fingerprint.

- `POST /documents` stores the body and returns its fingerprint.
- `GET /documents/<fingerprint>` returns the document.

Run the tests: `pip install -r requirements.txt && pytest -q`

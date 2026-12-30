"""A minimal SQLite-backed document store."""

import sqlite3

from app.fingerprint import legacy_fingerprint


def connect():
    """Open a fresh in-memory database and create the schema."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE documents (fingerprint TEXT PRIMARY KEY, content TEXT NOT NULL)")
    conn.commit()
    return conn


def add_document(conn, content):
    """Store a document once and return its fingerprint."""
    fingerprint = legacy_fingerprint(content)
    conn.execute(
        "INSERT OR IGNORE INTO documents (fingerprint, content) VALUES (?, ?)",
        (fingerprint, content),
    )
    conn.commit()
    return fingerprint


def get_document(conn, fingerprint):
    """The content stored under a fingerprint, or None."""
    row = conn.execute(
        "SELECT content FROM documents WHERE fingerprint = ?", (fingerprint,)
    ).fetchone()
    return row[0] if row else None

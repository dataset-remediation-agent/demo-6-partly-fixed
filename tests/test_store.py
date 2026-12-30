"""Tests for the document store."""

from app.store import add_document, connect, get_document


def test_stored_document_is_found_by_its_fingerprint():
    conn = connect()
    assert get_document(conn, add_document(conn, "hello")) == "hello"


def test_same_content_is_stored_once():
    conn = connect()
    assert add_document(conn, "hello") == add_document(conn, "hello")
    assert conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0] == 1


def test_link_issued_before_still_works():
    conn = connect()
    add_document(conn, "hello")
    assert get_document(conn, "5d41402abc4b2a76b9719d911017c592") == "hello"

"""Tests for the HTTP routes."""

from app.web import app


def test_document_round_trip():
    client = app.test_client()
    created = client.post("/documents", json={"content": "report"})
    assert created.status_code == 201
    shown = client.get("/documents/" + created.get_json()["fingerprint"])
    assert shown.get_json()["content"] == "report"
    assert shown.headers["ETag"]


def test_unknown_document():
    assert app.test_client().get("/documents/none").status_code == 404
